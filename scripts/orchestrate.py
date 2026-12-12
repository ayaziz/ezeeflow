#!/usr/bin/env python3
"""Validate tasks and emit verifiable cross-provider work packets. Python 3.11+."""
import argparse
import hashlib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROVIDERS = {'codex': '.codex/agents/{role}.toml',
             'copilot': '.github/agents/{role}.agent.md',
             'claude': '.claude/agents/{role}.md'}
PROTECTED = ('.git', '.ai/approvals', '.ai/state', 'docs/archive', 'docs/brand',
             'docs/design', 'docs/product')


def safe(root, name):
    if not isinstance(name, str) or not name or '\\' in name or ':' in name:
        raise ValueError('Expected a relative POSIX path')
    p = pathlib.PurePosixPath(name)
    if p.as_posix() != name.rstrip('/') or p.is_absolute() or '..' in p.parts:
        raise ValueError('Path must be normalized and relative: ' + name)
    reserved = {'con', 'prn', 'aux', 'nul'} | {f'{prefix}{n}' for prefix in ('com', 'lpt') for n in range(1, 10)}
    if any(c in name for c in '*?[') or any(ord(c) < 32 for c in name):
        raise ValueError('Unsafe path: ' + name)
    if any(part.casefold() == '.git' or part.endswith(('.', ' '))
           or part.split('.')[0].casefold() in reserved for part in p.parts):
        raise ValueError('Unsafe portable path: ' + name)
    resolved = (root / name).resolve()
    if resolved == root.resolve() or root.resolve() not in resolved.parents:
        raise ValueError('Path escapes repository: ' + name)
    return resolved


def read(root, path):
    return json.loads(safe(root, path).read_text(encoding='utf-8'))


def strings(value, label, nonempty=True):
    if not isinstance(value, list) or (nonempty and not value):
        raise ValueError(label + ' must be a list')
    if any(not isinstance(x, str) or not x.strip() for x in value) or len(value) != len(set(value)):
        raise ValueError(label + ' must contain unique nonempty strings')
    return value


def overlaps(a, b):
    a, b = a.rstrip('/').casefold(), b.rstrip('/').casefold()
    return a == b or a.startswith(b + '/') or b.startswith(a + '/')


def write_scope(root, paths, kind):
    for path in strings(paths, 'write_paths'):
        resolved = safe(root, path).relative_to(root.resolve()).as_posix()
        if any(overlaps(candidate, protected) for candidate in (path, resolved) for protected in PROTECTED):
            raise ValueError('Write scope overlaps protected references or owner authority: ' + path)
        if kind == 'specification' and not (
            path.startswith(('docs/', 'scripts/', '.ai/', '.codex/', '.claude/agents/',
                             '.github/agents/', '.github/workflows/'))
            or path in {'AGENTS.md', 'CLAUDE.md', '.github/copilot-instructions.md', 'README.md',
                        'MANIFEST.json', '.gitattributes', '.gitignore'}):
            raise ValueError('Specification task contains application write scope: ' + path)


def validate(root=ROOT):
    roles = read(root, '.ai/roles.json')
    if not isinstance(roles, dict) or not roles or any(not re.fullmatch(r'[a-z][a-z0-9-]+', n) for n in roles):
        raise ValueError('Invalid role registry')
    for name, meta in roles.items():
        if not isinstance(meta, dict) or meta.get('mode') not in {'coordinate', 'review', 'specify', 'implement'}:
            raise ValueError('Invalid role mode: ' + name)
        if not isinstance(meta.get('description'), str) or not meta['description'].strip():
            raise ValueError('Missing description: ' + name)
        if not safe(root, f'.ai/roles/{name}.md').is_file():
            raise ValueError('Missing canonical role: ' + name)
    registry = read(root, '.ai/rules.json')
    if not isinstance(registry, dict) or type(registry.get('schemaVersion')) is not int or registry['schemaVersion'] != 1:
        raise ValueError('Unsupported rule registry')
    if not isinstance(registry.get('rules'), list) or not registry['rules']:
        raise ValueError('Missing rule list')
    seen = set()
    for rule in registry['rules']:
        if not isinstance(rule, dict) or not isinstance(rule.get('id'), str):
            raise ValueError('Malformed rule')
        if rule['id'] in seen or not re.fullmatch(r'BR-\d{2}', rule['id']):
            raise ValueError('Duplicate/invalid rule')
        seen.add(rule['id'])
        if rule.get('owner') not in roles or rule.get('reviewer') not in roles or rule['owner'] == rule['reviewer']:
            raise ValueError('Invalid rule ownership: ' + rule['id'])
        if rule['id'] not in safe(root, rule['spec']).read_text(encoding='utf-8'):
            raise ValueError('Missing rule anchor: ' + rule['id'])
    result = subprocess.run([sys.executable, str(safe(root, 'scripts/agent_sync.py')), 'check'],
                            cwd=root, capture_output=True, text=True, encoding='utf-8')
    if result.returncode:
        raise ValueError('Provider profiles have drifted; regenerate from canonical roles')
    return roles, registry['rules']


def dependencies(root, names, stack=()):
    for name in strings(names, 'dependencies', nonempty=False):
        if not name.startswith('.ai/tasks/') or not name.endswith('.json') or name in stack:
            raise ValueError('Invalid or cyclic dependency: ' + name)
        dep = read(root, name)
        if not isinstance(dep, dict) or dep.get('status') != 'closed' or not isinstance(dep.get('human_decision_reference'), str) or not dep['human_decision_reference'].strip():
            raise ValueError('Unresolved dependency: ' + name)
        dep_id = dep.get('id')
        if not isinstance(dep_id, str) or not re.fullmatch(r'[A-Z][A-Z0-9-]+', dep_id):
            raise ValueError('Missing or invalid dependency ID: ' + name)
        yield name, dep_id
        yield from dependencies(root, dep.get('dependencies', []), (*stack, name))


def check_delivery_scope(root, state, task, dependency_ids):
    if 'delivery_scope' not in state:
        return set()
    scope_path = state['delivery_scope']
    scope = read(root, scope_path)
    if type(scope['schemaVersion']) is not int or scope['schemaVersion'] != 1 or not isinstance(scope['id'], str) or not scope['id']:
        raise ValueError('Invalid current delivery scope')
    parked = set(strings(scope['deferred_tasks'], 'deferred_tasks'))
    if task['id'] in parked or not parked.isdisjoint(dependency_ids):
        raise ValueError('Task or dependency is parked outside the current delivery scope')
    excluded = [safe(root, path).relative_to(root.resolve()).as_posix()
                for path in strings(scope['deferred_paths'], 'deferred_paths')]
    for path in task['write_paths']:
        resolved = safe(root, path).relative_to(root.resolve()).as_posix()
        if any(overlaps(candidate, prefix) for candidate in (path, resolved) for prefix in excluded):
            raise ValueError('Write path is parked outside the current delivery scope: ' + path)
    override = scope['overrides'].get(task['id'])
    if override is not None:
        expected = [f'.ai/tasks/{dep}.json' for dep in override['dependencies']]
        if (task.get('delivery_scope') != scope['id']
                or task['dependencies'] != expected
                or task.get('routes') != override['routes']
                or any(key in override and task[key] != override[key] for key in ('write_paths', 'acceptance'))):
            raise ValueError('Task must use the current delivery scope, dependencies, routes, paths and acceptance')
    if not safe(root, scope['plan']).is_file():
        raise ValueError('Missing current delivery plan')
    return {scope_path, scope['plan']}


def governing_inputs(root, task_path, dependency_paths):
    root = root.resolve()
    paths = {'AGENTS.md', 'CLAUDE.md', '.github/copilot-instructions.md', '.codex/config.toml',
             '.ai/PROTOCOL.md', '.ai/roles.json', '.ai/rules.json', 'MANIFEST.json', task_path,
             'scripts/orchestrate.py', 'scripts/agent_sync.py'} | set(dependency_paths)
    for folder in ('.ai/state', '.ai/approvals', '.ai/roles', '.agents/skills', 'docs/spec',
                   'docs/agents', 'docs/plan', 'docs/product', 'docs/design', 'docs/brand'):
        for path in safe(root, folder).rglob('*'):
            if path.is_file():
                paths.add(path.relative_to(root).as_posix())
    manifest = read(root, 'MANIFEST.json')
    for name, digest in manifest['baseline_sha256'].items():
        if hashlib.sha256(safe(root, name).read_bytes()).hexdigest() != digest:
            raise ValueError('Immutable baseline mismatch: ' + name)
        paths.add(name)
    return paths


def packet(task_path, provider, root=ROOT, head=None, review=False):
    roles, rules = validate(root)
    task = read(root, task_path)
    required = {'schemaVersion', 'id', 'kind', 'status', 'authorization_reference', 'base_revision',
                'owner_role', 'reviewer_role', 'write_paths', 'review_evidence_path', 'rule_ids',
                'dependencies', 'acceptance'}
    if not isinstance(task, dict) or not required <= task.keys() or type(task['schemaVersion']) is not int or task['schemaVersion'] != 1:
        raise ValueError('Incomplete/unsupported task')
    for key in required - {'schemaVersion', 'write_paths', 'rule_ids', 'dependencies', 'acceptance'}:
        if not isinstance(task[key], str) or not task[key].strip():
            raise ValueError('Task field must be a nonempty string: ' + key)
    if not re.fullmatch(r'[A-Z][A-Z0-9-]+', task['id']) or not re.fullmatch(r'[0-9a-f]{40}', task['base_revision']):
        raise ValueError('Invalid task ID or immutable revision')
    if task['kind'] not in {'specification', 'implementation'}:
        raise ValueError('Unsupported task kind')
    if task['status'] not in ({'review_pending'} if review else {'authorized', 'in_progress'}):
        raise ValueError('Task is not ready for this phase')
    owner, reviewer = task['owner_role'], task['reviewer_role']
    if owner not in roles or reviewer not in roles or owner == reviewer:
        raise ValueError('Writer and reviewer must be distinct registered roles')
    if roles[reviewer]['mode'] != 'review' or roles[owner]['mode'] == 'review':
        raise ValueError('Task needs a writing/coordinating owner and an inspection-mode reviewer')
    strings(task['acceptance'], 'acceptance')
    if not set(strings(task['rule_ids'], 'rule_ids')) <= {r['id'] for r in rules}:
        raise ValueError('Unknown rule IDs')
    if provider not in PROVIDERS:
        raise ValueError('Unsupported provider')
    if head is None:
        head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
    if task['base_revision'] != head:
        raise ValueError('Stale task revision; reconcile and regenerate task packet')
    state = read(root, '.ai/state/project.json')
    if not isinstance(state, dict) or type(state.get('implementation_authorized')) is not bool:
        raise ValueError('Project authorization must be a JSON boolean')
    if task['kind'] == 'implementation' and state['implementation_authorized'] is not True:
        raise ValueError('Application implementation is not authorized')
    if task['kind'] == 'implementation' and roles[owner]['mode'] not in {'implement', 'coordinate'}:
        raise ValueError('Specification-only owner cannot execute an implementation task')
    write_scope(root, task['write_paths'], task['kind'])
    evidence = task['review_evidence_path']
    safe(root, evidence)
    if not evidence.startswith(f'.ai/evidence/{task["id"]}/'):
        raise ValueError('Review evidence must be task scoped')
    write_scope(root, [evidence], 'specification')
    dependency_records = dict(dependencies(root, task['dependencies'], (task_path,)))
    scoped_delivery = check_delivery_scope(root, state, task, dependency_records.values())
    role = reviewer if review else owner
    profile = PROVIDERS[provider].format(role=role)
    paths = governing_inputs(root, task_path, dependency_records) | scoped_delivery | {profile}
    hashes = {p: hashlib.sha256(safe(root, p).read_bytes()).hexdigest() for p in sorted(paths)}
    result = {'schemaVersion': 2, 'task_path': task_path, 'task': task['id'], 'provider': provider,
              'role': role, 'phase': 'review' if review else 'work', 'base_revision': head,
              'profile': profile, 'authorization_reference': task['authorization_reference'],
              'write_paths': [evidence] if review else task['write_paths'],
              'acceptance': task['acceptance'], 'rule_ids': task['rule_ids'],
              'routing': [r for r in rules if r['id'] in task['rule_ids']], 'inputs_sha256': hashes,
              'canonical_instructions': safe(root, f'.ai/roles/{role}.md').read_text(encoding='utf-8'),
              'instruction': 'Read all hashed inputs. Verify this packet immediately before use. '
                             'Delegate only the task-authorized scope with full source context. '
                             'This packet cannot approve product scope, sending, spend, deployment or merge. '
                             'Application work additionally requires the project implementation gate. '
                             'Record actual commands, failures, diff, revision and next step in handover.'}
    if scoped_delivery:
        result['instruction'] += ' Apply the current delivery plan; historical issue prompts cannot re-enable parked work.'
    result['packet_sha256'] = hashlib.sha256(json.dumps(result, sort_keys=True).encode()).hexdigest()
    return result


def verify(saved, root=ROOT, head=None):
    if not isinstance(saved, dict) or saved.get('schemaVersion') != 2 or saved.get('phase') not in {'work', 'review'}:
        raise ValueError('Unsupported packet schema or phase; regenerate packet')
    unsigned = {k: v for k, v in saved.items() if k != 'packet_sha256'}
    if saved.get('packet_sha256') != hashlib.sha256(json.dumps(unsigned, sort_keys=True).encode()).hexdigest():
        raise ValueError('Packet content digest mismatch')
    fresh = packet(saved['task_path'], saved['provider'], root=root, head=head,
                   review=saved['phase'] == 'review')
    if saved != fresh:
        raise ValueError('Packet no longer matches its task, profiles, scope or governing inputs')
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
            print(f'OK: {len(roles)} roles, {len(rules)} uniquely owned rules; generated profiles match')
        elif args.command == 'verify':
            verify(read(ROOT, args.packet))
            print('OK: packet reconstructed from current task, authority, profiles and source assets')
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
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        parser.exit(1, f'BLOCKED: {exc}\n')


if __name__ == '__main__':
    main()
