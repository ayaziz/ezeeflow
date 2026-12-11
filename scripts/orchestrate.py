#!/usr/bin/env python3
"""Validate canonical orchestration and emit provider-neutral work packets. Python 3.11+."""
import argparse
import hashlib
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROVIDERS = {'codex': '.codex/agents/{role}.toml',
             'copilot': '.github/agents/{role}.agent.md',
             'claude': '.claude/agents/{role}.md'}


def read(root, path):
    return json.loads(safe(root, path).read_text(encoding='utf-8'))


def safe(root, name):
    if not isinstance(name, str) or not name or '\\' in name or ':' in name:
        raise ValueError('Expected a relative POSIX path')
    p = pathlib.PurePosixPath(name)
    if p.as_posix() != name.rstrip('/'):
        raise ValueError('Path must be normalized: ' + name)
    if p.is_absolute() or '..' in p.parts or '.git' in p.parts or any(c in name for c in '*?['):
        raise ValueError('Unsafe path: ' + name)
    resolved = (root / name).resolve()
    if resolved == root.resolve() or root.resolve() not in resolved.parents:
        raise ValueError('Path escapes repository: ' + name)
    return resolved


def validate(root=ROOT):
    roles = read(root, '.ai/roles.json')
    if not roles or any(not re.fullmatch(r'[a-z][a-z0-9-]+', n) for n in roles):
        raise ValueError('Invalid role registry')
    for name, meta in roles.items():
        if meta.get('mode') not in {'coordinate', 'review', 'specify', 'implement'}:
            raise ValueError('Invalid role mode: ' + name)
        if not meta.get('description') or not safe(root, f'.ai/roles/{name}.md').is_file():
            raise ValueError('Missing canonical role: ' + name)
    registry = read(root, '.ai/rules.json')
    if registry.get('schemaVersion') != 1:
        raise ValueError('Unsupported rule registry')
    seen = set()
    for rule in registry['rules']:
        if rule['id'] in seen or not re.fullmatch(r'BR-\d{2}', rule['id']):
            raise ValueError('Duplicate/invalid rule')
        seen.add(rule['id'])
        if rule['owner'] not in roles or rule['reviewer'] not in roles or rule['owner'] == rule['reviewer']:
            raise ValueError('Invalid rule ownership: ' + rule['id'])
        if rule['id'] not in safe(root, rule['spec']).read_text(encoding='utf-8'):
            raise ValueError('Missing rule anchor: ' + rule['id'])
    return roles, registry['rules']


def packet(task_path, provider, root=ROOT, head=None, review=False):
    roles, rules = validate(root)
    task = read(root, task_path)
    required = {'schemaVersion', 'id', 'kind', 'status', 'authorization_reference', 'base_revision',
                'owner_role', 'reviewer_role', 'write_paths', 'review_evidence_path', 'rule_ids',
                'dependencies', 'acceptance'}
    if not required <= task.keys() or task['schemaVersion'] != 1:
        raise ValueError('Incomplete/unsupported task')
    if not re.fullmatch(r'[A-Z][A-Z0-9-]+', task['id']):
        raise ValueError('Invalid task ID')
    if task['kind'] not in {'specification', 'implementation'}:
        raise ValueError('Unsupported task kind')
    if task['status'] not in ({'review_pending'} if review else {'authorized', 'in_progress'}):
        raise ValueError('Task is not ready for this phase')
    if not isinstance(task['authorization_reference'], str) or not task['authorization_reference'].strip():
        raise ValueError('Missing scope authorization')
    owner, reviewer = task['owner_role'], task['reviewer_role']
    if owner not in roles or reviewer not in roles or owner == reviewer:
        raise ValueError('Writer and reviewer must be distinct registered roles')
    if not task['acceptance'] or not all(isinstance(x, str) and x.strip() for x in task['acceptance']):
        raise ValueError('Missing acceptance criteria')
    if not isinstance(task['rule_ids'], list) or not task['rule_ids'] or not set(task['rule_ids']) <= {r['id'] for r in rules}:
        raise ValueError('Unknown/missing rule IDs')
    if provider not in PROVIDERS:
        raise ValueError('Unsupported provider')
    if head is None:
        head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
    if task['base_revision'] != head:
        raise ValueError('Stale task revision; reconcile and regenerate task packet')
    state = read(root, '.ai/state/project.json')
    if task['kind'] == 'implementation' and not state.get('implementation_authorized'):
        raise ValueError('Application implementation is not authorized')
    paths = task['write_paths']
    if not isinstance(paths, list) or not paths:
        raise ValueError('Empty write scope')
    for path in paths:
        safe(root, path)
        if path.rstrip('/') == '.ai' or path.startswith('.ai/approvals') or path == '.ai/state/project.json':
            raise ValueError('Task cannot write owner approvals or project authorization')
        if task['kind'] == 'specification' and not (
            path.startswith(('docs/', 'scripts/', '.ai/', '.codex/', '.claude/agents/', '.github/agents/', '.github/workflows/'))
            or path in {'AGENTS.md', 'README.md', 'MANIFEST.json', '.gitattributes', '.gitignore'}):
            raise ValueError('Specification task contains application write scope')
        protected = ('docs/archive', 'docs/brand', 'docs/design', 'docs/product')
        if path.rstrip('/') == 'docs' or any(path.rstrip('/') == p or path.startswith(p + '/') for p in protected):
            raise ValueError('Immutable reference scope requires a separate baseline change process')
    evidence_path = task['review_evidence_path']
    safe(root, evidence_path)
    if not evidence_path.startswith(f'.ai/evidence/{task["id"]}/'):
        raise ValueError('Review evidence must be task scoped')
    for dep in task['dependencies']:
        dependency = read(root, dep)
        if dependency.get('status') != 'closed' or not dependency.get('human_decision_reference'):
            raise ValueError('Unresolved dependency: ' + dep)
    role = reviewer if review else owner
    context_paths = ['AGENTS.md', '.ai/PROTOCOL.md', '.ai/state/project.json', '.ai/roles.json',
                     '.ai/rules.json', f'.ai/roles/{role}.md', task_path,
                     'docs/spec/README.md', 'docs/spec/DECISIONS.md',
                     'docs/product/MASTER_BLUEPRINT_TEXT.md', 'docs/design/UI_IMPLEMENTATION_CONTRACT.md',
                     'docs/design/tokens.json', 'docs/brand/BRAND_CONTRACT.md', 'MANIFEST.json']
    context_paths += sorted({r['spec'] for r in rules if r['id'] in task['rule_ids']})
    context_paths += task['dependencies']
    hashes = {p: hashlib.sha256(safe(root, p).read_bytes()).hexdigest() for p in context_paths}
    profile = PROVIDERS[provider].format(role=role)
    if not safe(root, profile).is_file():
        raise ValueError('Missing provider profile: ' + profile)
    hashes[profile] = hashlib.sha256(safe(root, profile).read_bytes()).hexdigest()
    result = {'schemaVersion': 1, 'task': task['id'], 'provider': provider, 'role': role,
              'phase': 'review' if review else 'work', 'base_revision': head,
              'profile': profile, 'authorization_reference': task['authorization_reference'],
              'write_paths': [evidence_path] if review else paths,
              'acceptance': task['acceptance'], 'rule_ids': task['rule_ids'],
              'routing': [r for r in rules if r['id'] in task['rule_ids']], 'inputs_sha256': hashes,
              'canonical_instructions': safe(root, f'.ai/roles/{role}.md').read_text(encoding='utf-8'),
              'instruction': 'Read all hashed inputs. Verify hashes before execution. Stay in declared scope. '
                             'No application implementation, approval, sending, spend, deploy or merge is granted by this packet. '
                             'Record actual commands, failures, diff, revision and next step in handover.'}
    result['packet_sha256'] = hashlib.sha256(json.dumps(result, sort_keys=True).encode()).hexdigest()
    return result


def verify(saved, root=ROOT, head=None):
    digest = saved.get('packet_sha256')
    unsigned = {k: v for k, v in saved.items() if k != 'packet_sha256'}
    if digest != hashlib.sha256(json.dumps(unsigned, sort_keys=True).encode()).hexdigest():
        raise ValueError('Packet content digest mismatch')
    if head is None:
        head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
    if saved['base_revision'] != head:
        raise ValueError('Packet revision is stale')
    for path, expected in saved['inputs_sha256'].items():
        if hashlib.sha256(safe(root, path).read_bytes()).hexdigest() != expected:
            raise ValueError('Packet input changed: ' + path)
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('validate')
    v = commands.add_parser('verify')
    v.add_argument('packet')
    p = commands.add_parser('packet')
    p.add_argument('task')
    p.add_argument('--provider', choices=PROVIDERS, required=True)
    p.add_argument('--review', action='store_true')
    p.add_argument('--output')
    args = parser.parse_args()
    try:
        if args.command == 'validate':
            roles, rules = validate()
            print(f'OK: {len(roles)} roles, {len(rules)} uniquely owned rules')
        elif args.command == 'verify':
            verify(read(ROOT, args.packet))
            print('OK: packet digest, revision and input hashes verified')
        else:
            result = json.dumps(packet(args.task, args.provider, review=args.review), indent=2)
            if args.output:
                output = safe(ROOT, args.output)
                if not args.output.startswith('work/'):
                    raise ValueError('Generated packets must be written under work/')
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text(result + '\n', encoding='utf-8', newline='\n')
                print('Wrote ' + args.output)
            else:
                print(result)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f'BLOCKED: {exc}\n')


if __name__ == '__main__':
    main()
