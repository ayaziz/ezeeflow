#!/usr/bin/env python3
"""Check unified package structure and immutable reference assets."""
import hashlib,json,pathlib,subprocess,sys
r=pathlib.Path(__file__).resolve().parents[1]
m=json.loads((r/'MANIFEST.json').read_text(encoding='utf-8'))
assert [p.relative_to(r).as_posix() for p in r.rglob('*') if p.is_file() and p.name.lower()=='agents.md']==['AGENTS.md'], 'Duplicate AGENTS.md'
assert not list(r.rglob('*.zip')), 'Nested ZIP found'
for name,digest in m['baseline_sha256'].items():
 p=r/name
 assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==digest, f'Baseline mismatch: {name}'
for name in ['docs/design/UI_IMPLEMENTATION_CONTRACT.md','docs/brand/BRAND_CONTRACT.md','docs/product/MASTER_BLUEPRINT_TEXT.md','CLAUDE.md','.github/copilot-instructions.md','.codex/config.toml','.ai/PROTOCOL.md']:
 assert (r/name).is_file(), name
assert len(list((r/'.agents/skills').glob('*/SKILL.md')))==m['shared_skills']
assert len(list((r/'docs/design/screens').glob('S*.png')))==13
subprocess.run([sys.executable,str(r/'scripts/agent_sync.py'),'check'],check=True)
subprocess.run([sys.executable,str(r/'scripts/orchestrate.py'),'validate'],check=True)
subprocess.run([sys.executable,str(r/'scripts/spec_check.py')],check=True)
subprocess.run([sys.executable,str(r/'scripts/plan_check.py')],check=True)
assert len(json.loads((r/'.ai/roles.json').read_text(encoding='utf-8')))==m['roles']
assert m['provider_profiles']==m['roles']*3
print('OK: one AGENTS.md; no nested ZIPs; 13 reference screens; 6 skills; baseline hashes verified')
