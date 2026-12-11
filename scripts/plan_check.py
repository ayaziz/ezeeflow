#!/usr/bin/env python3
"""Check UI-first backlog dependencies, prompt contracts and execution gates."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]


def check(root=ROOT):
    plan = json.loads((root/'docs/plan/BACKLOG.json').read_text(encoding='utf-8'))
    roles = json.loads((root/'.ai/roles.json').read_text(encoding='utf-8'))
    known_rules = {r['id'] for r in json.loads((root/'.ai/rules.json').read_text(encoding='utf-8'))['rules']}
    features = {f['id']: f for f in plan['features']}
    tasks = {t['id']: t for t in plan['tasks']}
    if plan.get('approved_decision_source'):
        approval=json.loads((root/plan['approved_decision_source']).read_text(encoding='utf-8'))
        ids={d['id'] for d in approval['decisions']}
        if ids != {f'D{n:02d}' for n in range(1,18)} or any(d['status']!='owner_approved_policy' or not d['approval_source']['user_quote'] for d in approval['decisions']):
            raise ValueError('Incomplete sourced owner decision record')
        if approval['scope']['implementation_execution_authorized_by_this_record'] is not False:
            raise ValueError('Policy approval cannot grant execution')
        if plan.get('minimum_os') != {'ios':'18','android':'14'} or plan.get('beta_policy')!='free_full_access_no_initial_fixed_expiry_no_payment':
            raise ValueError('Owner minimum OS or beta amendment is missing')
    if len(features) != len(plan['features']) or len(tasks) != len(plan['tasks']):
        raise ValueError('Duplicate feature/task ID')
    done, active = set(), set()
    def visit(ident):
        if ident in active:
            raise ValueError('Cyclic plan dependency: '+ident)
        if ident in done:
            return
        if ident not in tasks:
            raise ValueError('Missing dependency: '+ident)
        active.add(ident)
        for dep in tasks[ident]['dependencies']:
            visit(dep)
        active.remove(ident)
        done.add(ident)
    for ident, task in tasks.items():
        visit(ident)
        if task['feature'] not in features or task['owner'] != 'orchestrator':
            raise ValueError('Missing feature/orchestrator: '+ident)
        if task['execution_authorized'] is not False:
            raise ValueError('Published backlog must not grant execution authority')
        if not task['workers'] or any(w not in roles for w in task['workers']):
            raise ValueError('Missing specialist: '+ident)
        if roles[task['reviewer']]['mode'] != 'review' or task['reviewer'] in task['workers']:
            raise ValueError('Reviewer is not independent: '+ident)
        if not set(task['rule_ids']) <= known_rules or not task['acceptance'] or not task['write_paths']:
            raise ValueError('Missing task scope/acceptance/rules: '+ident)
        if task['kind'] == 'implementation' and task['status'] != 'blocked_implementation':
            raise ValueError('Application task must remain blocked: '+ident)
        for d in task['decision_dependencies']:
            if not re.fullmatch(r'D(?:0[1-9]|1[0-7])', d):
                raise ValueError('Unknown decision: '+d)
        body = (root/f'docs/plan/tasks/{ident}.md').read_text(encoding='utf-8')
        for token in [ident, 'Orchestrator execution prompt', 'execution_authorized=false',
                      'BLOCKED_PROVIDER_DELEGATION', task['reviewer'], *task['workers'],
                      *task['dependencies'], *task['write_paths']]:
            if token not in body:
                raise ValueError('Task prompt missing '+token+' in '+ident)
    # Domain integration must follow the whole planned native presentation stage.
    def ancestors(ident):
        result = set()
        for dep in tasks[ident]['dependencies']:
            result.add(dep)
            result |= ancestors(dep)
        return result
    if not {t['id'] for t in tasks.values() if t['feature']=='F06'} <= ancestors('INT-001'):
        raise ValueError('Domain integration precedes native UI delivery')
    recs = (root/'docs/spec/DECISION_RECOMMENDATIONS.md').read_text(encoding='utf-8')
    if any(f'| D{n:02d} |' not in recs for n in range(1,18)):
        raise ValueError('Missing decision recommendation')
    print(f'OK: {len(features)} features, {len(tasks)} prompted tasks, acyclic UI-first dependencies; no execution grants')
    return plan


if __name__ == '__main__':
    check()
