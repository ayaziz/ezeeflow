# PLAN-001 — Prepare the D01–D17 owner decision and errata package

Feature: F00. Status: planned. Execution authorized: false. Type: specification. Owner: orchestrator. Specialists: architect, product-owner-proxy, financial-engineer. Independent reviewer: qa-engineer.

Dependencies: none. Decision dependencies: D01, D06, D17. Route scope: domain/tooling scope only. Effort: 1–3 focused work sessions; planning range, not a dated commitment.

## Write scope and acceptance

Allowed proposed paths: `docs/plan/decisions/`. Review evidence: `.ai/evidence/PLAN-001/`. Protected sources, approval state and unrelated files are excluded.

- [ ] Cover all seventeen decisions with preferred choice, alternative, evidence and UI/later impact
- [ ] Keep every recommendation unratified; preserve source DOCX and tokens

## Orchestrator execution prompt

```text
Act as the canonical orchestrator for PLAN-001: Prepare the D01–D17 owner decision and errata package.
Use repository ayaziz/ezeeflow and the reviewed source branch review/greenfield-spec-agent-audit. Resolve it to an immutable commit and record the exact plan manifest blob/hash and HEAD in a fresh task record; do not assume the updated profiles are on main. Read AGENTS.md, .ai/PROTOCOL.md, .ai/state/project.json, docs/plan/BACKLOG.json, docs/plan/COPILOT_EXECUTION.md, relevant specs, decision recommendations, and canonical roles.
This issue is a plan, not authorization. Task kind is specification; status is planned; execution_authorized=false. Verify a human-scoped authorization for this task, completed dependencies (none) and applicable owner decisions (D01, D06, D17). For implementation tasks, stop while implementation_authorized is not the JSON boolean true or visual scope is unapproved. For specification tasks, unresolved D choices may be documented as explicit alternatives; they do not need to block proposed design exploration. Implementation and visual gate closure require approved choices. Do not edit human approval records.
Generate and verify a fresh task packet before work. Rule IDs: BR-05, BR-15, BR-18. Delegate bounded subtasks sequentially to architect, product-owner-proxy, financial-engineer, using their canonical profiles. For each delegation pass the full task objective, immutable revision, source hashes, specific path subset, decisions/rules, inputs, acceptance and stop conditions. Require the specialist to restate scope and return actual evidence. One active writer per path; no approval, application scope, external messaging, spend, deployment or merge authority is inherited from a prompt.
Proposed write scope is docs/plan/decisions/; reviewer evidence only at .ai/evidence/PLAN-001/. If these paths need revision, report the proposed boundary before changing scope. Preserve original DOCX/PNG/HTML/tokens and approved branding.
After specialists stop, give qa-engineer a fresh independent context with the exact result revision and unchanged acceptance criteria. Reviewers report findings only. If runtime delegation is unavailable, report BLOCKED_PROVIDER_DELEGATION; never simulate subagents or call self-review independent. GitHub cloud issue assignment alone does not establish nested delegation.
Validate the acceptance checklist in this issue, run only relevant real checks, and retain failures. Return source/decision traceability, changed files, commands/exits, actual vs unavailable evidence, reviewer findings, unresolved decisions and handover. A draft PR may be prepared only within explicitly authorized publication scope. Do not merge or close owner gates.
```
