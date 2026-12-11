#!/usr/bin/env python3
"""Validate proposed specification links and complete business-rule traceability."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
rules = json.loads((ROOT/'.ai/rules.json').read_text(encoding='utf-8'))['rules']
specs = list((ROOT/'docs/spec').glob('*.md'))
known = {r['id'] for r in rules}
assert known == {f'BR-{n:02d}' for n in range(1, 20)}, 'Rule coverage changed without registry update'
mentioned = set()
for path in specs:
    mentioned |= set(re.findall(r'BR-\d{2}', path.read_text(encoding='utf-8')))
assert mentioned == known, 'Unknown or missing BR rule references'
checked = 0
for folder in ['docs/spec', 'docs/audit', 'docs/agents', 'docs/plan']:
    for path in (ROOT/folder).glob('*.md'):
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            if target.startswith(('https://', 'http://', '#')):
                continue
            target = target.split('#')[0]
            resolved = (path.parent/target).resolve()
            assert ROOT.resolve() in resolved.parents and resolved.is_file(), f'Broken link: {path}: {target}'
            checked += 1
print(f'OK: 19 traceable rules; {checked} local specification/audit/agent links resolve')
