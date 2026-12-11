# PLAN-003 — Define synthetic UI fixtures and presentation port contracts

Feature: F00. Status: planned. Execution authorized: false. Type: specification. Owner: orchestrator. Specialists: business-analyst, data-architect, financial-engineer. Independent reviewer: qa-engineer.

Dependencies: PLAN-001. Decision dependencies: D10, D11, D12, D13, D14. Route scope: S01–S21, X01–X10. Effort: 1–3 focused work sessions; planning range, not a dated commitment.

## Write scope and acceptance

Allowed proposed paths: `docs/ui-proposals/fixtures/`, `docs/ui-proposals/presentation/`. Review evidence: `.ai/evidence/PLAN-003/`. Protected sources, approval state and unrelated files are excluded.

- [ ] Stable synthetic IDs, Cairo dates, per-currency totals and source provenance
- [ ] Include loading/empty/offline/error/conflict/unavailable states with no product claims
- [ ] Opening 100 minus 12.50 equals 87.50; five-night booking totals 17500 and allocated receipt leaves 12500

## Orchestrator execution prompt

```text
Act as the canonical orchestrator for PLAN-003: Define synthetic UI fixtures and presentation port contracts.
Use repository ayaziz/ezeeflow and the reviewed source branch review/greenfield-spec-agent-audit. Resolve it to an immutable commit and record the exact plan manifest blob/hash and HEAD in a fresh task record; do not assume the updated profiles are on main. Read AGENTS.md, .ai/PROTOCOL.md, .ai/state/project.json, docs/plan/BACKLOG.json, docs/plan/COPILOT_EXECUTION.md, relevant specs, decision recommendations, and canonical roles.
This issue is a plan, not authorization. Task kind is specification; status is planned; execution_authorized=false. Verify a human-scoped authorization for this task, completed dependencies (PLAN-001) and applicable owner decisions (D10, D11, D12, D13, D14). For implementation tasks, stop while implementation_authorized is not the JSON boolean true or visual scope is unapproved. For specification tasks, unresolved D choices may be documented as explicit alternatives; they do not need to block proposed design exploration. Implementation and visual gate closure require approved choices. Do not edit human approval records.
Generate and verify a fresh task packet before work. Rule IDs: BR-02, BR-03, BR-08, BR-09, BR-19. Delegate bounded subtasks sequentially to business-analyst, data-architect, financial-engineer, using their canonical profiles. For each delegation pass the full task objective, immutable revision, source hashes, specific path subset, decisions/rules, inputs, acceptance and stop conditions. Require the specialist to restate scope and return actual evidence. One active writer per path; no approval, application scope, external messaging, spend, deployment or merge authority is inherited from a prompt.
Proposed write scope is docs/ui-proposals/fixtures/, docs/ui-proposals/presentation/; reviewer evidence only at .ai/evidence/PLAN-003/. If these paths need revision, report the proposed boundary before changing scope. Preserve original DOCX/PNG/HTML/tokens and approved branding.
After specialists stop, give qa-engineer a fresh independent context with the exact result revision and unchanged acceptance criteria. Reviewers report findings only. If runtime delegation is unavailable, report BLOCKED_PROVIDER_DELEGATION; never simulate subagents or call self-review independent. GitHub cloud issue assignment alone does not establish nested delegation.
Validate the acceptance checklist in this issue, run only relevant real checks, and retain failures. Return source/decision traceability, changed files, commands/exits, actual vs unavailable evidence, reviewer findings, unresolved decisions and handover. A draft PR may be prepared only within explicitly authorized publication scope. Do not merge or close owner gates.
```
