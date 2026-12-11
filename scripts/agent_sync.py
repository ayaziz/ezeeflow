#!/usr/bin/env python3
"""Generate provider wrappers from canonical role files; check for drift. Python 3.11+."""
import json, pathlib, sys, tomllib
R=pathlib.Path(__file__).resolve().parents[1]
roles=json.loads((R/'.ai/roles.json').read_text())
def outputs():
 for name, meta in roles.items():
  desc=meta['description']; body=(R/f'.ai/roles/{name}.md').read_text().strip()
  instruction=f'Read AGENTS.md and .ai/PROTOCOL.md. Canonical role: .ai/roles/{name}.md. Read its current contents before acting.\n\n'+body+'\n'
  yield f'.github/agents/{name}.agent.md',f'---\nname: {name}\ndescription: {json.dumps(desc)}\n---\n\n'+instruction
  yield f'.claude/agents/{name}.md',f'---\nname: {name}\ndescription: {json.dumps(desc)}\n---\n\n'+instruction
  yield f'.codex/agents/{name}.toml',f'name = {json.dumps(name)}\ndescription = {json.dumps(desc)}\ndeveloper_instructions = {json.dumps(instruction)}\n'
  
def main():
 if len(sys.argv)!=2 or sys.argv[1] not in ('generate','check'): raise SystemExit('Usage: agent_sync.py generate|check')
 check=sys.argv[1]=='check'; bad=[]; expected=set()
 for rel,content in outputs():
  p=R/rel; expected.add(rel)
  if rel.endswith('.toml'): tomllib.loads(content)
  if check:
   if not p.is_file() or p.read_text()!=content: bad.append(rel)
  else: p.parent.mkdir(parents=True,exist_ok=True); p.write_text(content)
 for folder,pattern in [('.github/agents','*.agent.md'),('.claude/agents','*.md'),('.codex/agents','*.toml')]:
  for p in (R/folder).glob(pattern):
   if p.relative_to(R).as_posix() not in expected: bad.append('unregistered: '+p.relative_to(R).as_posix())
 if bad: raise SystemExit('Drift or unregistered agents: '+', '.join(bad))
 print(f'OK: {len(roles)} canonical roles, {len(expected)} provider wrappers')
if __name__=='__main__': main()

