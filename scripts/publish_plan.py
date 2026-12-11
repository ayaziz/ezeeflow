#!/usr/bin/env python3
"""Render or explicitly publish the UI-first GitHub issue backlog with idempotent markers."""
import argparse
import hashlib
import json
import pathlib
import re
import subprocess
from plan_check import check

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO = 'ayaziz/ezeeflow'


def api(path, payload=None, method=None):
    args = ['gh', 'api', path]
    if payload is not None:
        args += ['--method', method or 'POST', '--input', '-']
    proc = subprocess.run(args, input=json.dumps(payload) if payload is not None else None,
                          cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    if proc.returncode:
        raise RuntimeError(proc.stderr.strip())
    return json.loads(proc.stdout)


def publication_sources(plan, revision):
    names=['docs/plan/BACKLOG.json','docs/plan/README.md','docs/plan/COPILOT_EXECUTION.md',
           'docs/spec/DECISION_RECOMMENDATIONS.md']
    names += [f'docs/plan/tasks/{t["id"]}.md' for t in plan['tasks']]
    if plan.get('approved_decision_source'):
        names += [plan['approved_decision_source'], 'docs/spec/APPROVED_DECISIONS.md',
                  'docs/spec/DECISIONS.md', 'docs/governance/APPROVED_ERRATA.md',
                  'docs/agents/COPILOT_START_PROMPT.md']
    frozen={}
    for name in names:
        data=subprocess.check_output(['git','show',revision+':'+name],cwd=ROOT)
        if data != (ROOT/name).read_bytes():
            raise ValueError('Publication source differs from selected commit: '+name)
        frozen[name]=data.decode('utf-8')
    return frozen


def records(plan, revision, urls=None, frozen=None):
    urls = urls or {}
    manifest = frozen['docs/plan/BACKLOG.json'].encode('utf-8') if frozen is not None else (ROOT/'docs/plan/BACKLOG.json').read_bytes()
    digest = hashlib.sha256(manifest).hexdigest()
    source = f'https://github.com/{REPO}/blob/{revision}/'
    def link(key, label):
        return f'[{label}]({urls[key]})' if key in urls else label
    policy = ('D01–D17 policies are owner-approved; remaining proof, detailed visual acceptance and execution activation are separate. '
              if plan.get('approved_decision_source') else 'Recommendations remain open; ')
    common = (f'Plan source: [{revision[:12]}]({source}docs/plan/README.md). '
              f'BACKLOG.json SHA-256: `{digest}`. Source branch: `{plan["source_branch"]}`.\n\n'
              'Planning only: no execution, approval, Copilot assignment, merge or application implementation is granted. '
              +policy+'Use the orchestrator workflow and verify the actual runtime supports subagents.\n\n')
    tracker = common+'## Features in UI-first order\n\n'
    for f in plan['features']:
        tracker += f'- [ ] {link(f["id"], f["id"]+" — "+f["title"])} ({f["milestone"]})\n'
    decision_doc='APPROVED_DECISIONS.md' if plan.get('approved_decision_source') else 'DECISION_RECOMMENDATIONS.md'
    tracker += f'\n[Decision policies]({source}docs/spec/{decision_doc}) · [Copilot execution]({source}docs/plan/COPILOT_EXECUTION.md)'
    yield 'ROOT', '[UI-FIRST-01] UI-first delivery plan and Copilot backlog', tracker, ['ui-first','plan']
    for f in plan['features']:
        body = common+f'Parent: {link("ROOT", "UI-FIRST-01 tracking issue")}.\n\n## Tasks\n\n'
        for t in plan['tasks']:
            if t['feature']==f['id']:
                body += f'- [ ] {link(t["id"], t["id"]+" — "+t["title"])} — {t["status"]}\n'
        yield f['id'], f'[{f["id"]}] {f["title"]}', body, ['ui-first','feature']
    for t in plan['tasks']:
        body = common+f'Feature: {link(t["feature"], t["feature"])}.\n\n'
        if t['dependencies']:
            body += 'Depends on: '+', '.join(link(d,d) for d in t['dependencies'])+'.\n\n'
        name=f'docs/plan/tasks/{t["id"]}.md'
        body += frozen[name] if frozen is not None else (ROOT/name).read_text(encoding='utf-8')
        labels=['ui-first','agent-task','documentation' if t['kind']=='specification' else 'blocked-implementation']
        yield t['id'], f'[{t["id"]}] {t["title"]}', body, labels


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=['render','publish'])
    parser.add_argument('--revision',required=True,help='Immutable commit containing this exact plan')
    args=parser.parse_args()
    if not re.fullmatch(r'[0-9a-f]{40}',args.revision):
        raise ValueError('Publication requires a full immutable commit SHA')
    plan=check()
    # Require a real committed source; do not publish URLs to nonexistent files.
    frozen=publication_sources(plan,args.revision)
    out=ROOT/'work/github-plan';out.mkdir(parents=True,exist_ok=True)
    rendered=list(records(plan,args.revision,frozen=frozen))
    for key,title,body,labels in rendered:
        (out/f'{key}.json').write_text(json.dumps({'title':title,'body':body,'labels':labels},indent=2),encoding='utf-8')
    if args.command=='render':
        print(f'Rendered {len(rendered)} issues without external writes');return
    labels={'ui-first':'0E8A16','plan':'5319E7','feature':'1D76DB','agent-task':'0052CC','blocked-implementation':'B60205'}
    existing_labels={x['name'] for x in api(f'repos/{REPO}/labels?per_page=100')}
    for name,color in labels.items():
        if name not in existing_labels:api(f'repos/{REPO}/labels',{'name':name,'color':color,'description':'UI-FIRST-01 backlog tracking'})
    milestones={x['title']:x['number'] for x in api(f'repos/{REPO}/milestones?state=all&per_page=100')}
    for title in dict.fromkeys(f['milestone'] for f in plan['features']):
        if title not in milestones:
            milestones[title]=api(f'repos/{REPO}/milestones',{'title':title,'description':'UI-FIRST-01 proposed stage; no dates or execution authorization.'})['number']
    feature_stage={f['id']:milestones[f['milestone']] for f in plan['features']}
    item_stage={**feature_stage,**{t['id']:feature_stage[t['feature']] for t in plan['tasks']}}
    existing=[];page=1
    while True:
        items=api(f'repos/{REPO}/issues?state=all&per_page=100&page={page}')
        existing.extend(x for x in items if 'pull_request' not in x)
        if len(items)<100:break
        page+=1
    found={};urls={}
    for key,title,body,labels in rendered:
        marker=f'<!-- ezeeflow-plan:{plan["id"]}:{key} -->'
        matches=[x for x in existing if marker in (x.get('body') or '')]
        if len(matches)>1:raise ValueError('Duplicate publication marker: '+key)
        payload={'title':title,'body':marker+'\n\n'+body,'labels':labels}
        if key in item_stage:payload['milestone']=item_stage[key]
        issue=matches[0] if matches else api(f'repos/{REPO}/issues',payload)
        found[key]={'number':issue['number'],'id':issue['id'],'url':issue['html_url']};urls[key]=issue['html_url']
        print(f'{key}: {issue["html_url"]}',flush=True)
        (out/'publication-progress.json').write_text(json.dumps(found,indent=2),encoding='utf-8')
    # Complete dependency/parent links after all real issue numbers exist. Preserve unrelated fields.
    expected={}
    for key,title,body,labels in records(plan,args.revision,urls,frozen=frozen):
        marker=f'<!-- ezeeflow-plan:{plan["id"]}:{key} -->'
        payload={'title':title,'body':marker+'\n\n'+body}
        expected[key]=payload.copy()
        if key in item_stage:payload['milestone']=item_stage[key]
        api(f'repos/{REPO}/issues/{found[key]["number"]}',payload,method='PATCH')
    for key,item in found.items():
        remote=api(f'repos/{REPO}/issues/{item["number"]}')
        if remote.get('assignees') or remote.get('title')!=expected[key]['title'] or remote.get('body')!=expected[key]['body']:
            raise ValueError('Unexpected assignment or published content mismatch: '+key)
    previous_path=ROOT/'docs/plan/PUBLISHED.json'
    publication=json.loads(previous_path.read_text(encoding='utf-8')) if previous_path.exists() else {}
    publication.update(plan=plan['id'],source_revision=args.revision,issues=found,assigned_to_copilot=False)
    (ROOT/'docs/plan/PUBLISHED.json').write_text(json.dumps(publication,indent=2)+'\n',encoding='utf-8',newline='\n')
    lines=['# Published GitHub plan','',f'Tracking issue: {urls["ROOT"]}. All tasks are unassigned; application tasks remain blocked.','',
           f'Published source revision: `{args.revision}`. Issue publication does not authorize execution.','', '| ID | GitHub issue |','|---|---|']
    if publication.get('project'):
        lines[2:2]=['GitHub Project: '+publication['project']['url'], '']
    lines += [f'| {k} | [{v["number"]}]({v["url"]}) |' for k,v in found.items()]
    (ROOT/'docs/plan/PUBLISHED.md').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
    print(f'Published and read back {len(found)} unassigned issues',flush=True)


if __name__=='__main__':
    main()
