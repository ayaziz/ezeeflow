# PLAN-001 — Apply approved D01–D17 policies and maintain evidence/errata traceability

Feature: F00. Planned status: planned. Backlog execution_authorized=false; an explicit launch authorization is recorded separately, never inferred from an issue. Type: specification. Owner: orchestrator. Specialists: architect, product-owner-proxy, financial-engineer. Independent reviewer: qa-engineer.

Dependencies: none. Approved policy dependencies: D01, D06, D17. Read APPROVED_DECISIONS.md; these IDs are not unapproved policy questions. Remaining evidence/design/configuration is listed separately in DECISIONS.md. Route scope: domain/tooling scope. Effort: 1–3 focused work sessions; planning range, not a dated commitment.

## Write scope and acceptance

Candidate paths: `docs/plan/decisions/`. Formal reviewer evidence: `.ai/evidence/PLAN-001/`. Protected references and human approval/authority files are excluded from ordinary task writes.

- [ ] Trace all seventeen approved policies to actual owner messages and amendments
- [ ] Retain iOS 18 / Android 14 and free full-access beta; distinguish completed policy decisions from remaining proof
- [ ] Preserve original DOCX/PNG/HTML/tokens; never claim policy approval is execution or visual acceptance

## Orchestrator execution prompt

```text
Act as the canonical orchestrator for PLAN-001: Apply approved D01–D17 policies and maintain evidence/errata traceability.
Use ayaziz/ezeeflow and source branch review/greenfield-spec-agent-audit. Resolve the selected source to an immutable revision, record plan/source hashes and actual HEAD in a fresh task record. Read AGENTS.md, .ai/PROTOCOL.md, project state, docs/spec/APPROVED_DECISIONS.md, the sourced owner decision record, docs/plan/BACKLOG.json, COPILOT_EXECUTION.md and relevant canonical roles.
D01–D17 policies are approved; do not repeatedly ask the owner to approve them. Preserve iOS 18 / Android 14 minimums, reviewed financial drafts, and free full-access beta across implemented levels with no initial fixed expiry/payment. Policy approval is not feasibility proof, individual new-screen approval, paid spending or release authority.
This backlog retains execution_authorized=false. Verify a separate current owner launch/task authorization; a pasted owner starting prompt may explicitly delegate routine execution/closure, but cannot waive retained owner-only gates. Complete dependencies (none); use approved policies (D01, D06, D17) and check remaining evidence. Implementation requires the actual project gate to be the JSON boolean true. Do not edit owner records under an ordinary task. Do not turn missing hardware, credentials or unsupported delegation into a fake pass.
Generate and verify a current packet. Rules: BR-05, BR-15, BR-18. Delegate sequential bounded subtasks to architect, product-owner-proxy, financial-engineer using named canonical profiles, each with full objective, source hashes, immutable revision, precise assigned path subset, applicable approved policy, acceptance and stop conditions. Require actual returned evidence; one active writer per path.
Candidate write scope: docs/plan/decisions/. If a proposed module path needs adjustment to match approved architecture, resolve the boundary before work and record the authorized scope. Preserve original assets and approval state. After writers stop, give qa-engineer an independent context at the exact result revision. Never simulate specialists or independent review: report BLOCKED_PROVIDER_DELEGATION if unavailable.
Verify the acceptance checklist with relevant actual checks. Return files, commands/exits, observed versus unavailable evidence, reviewer findings and handover. Advance routine work only under the launch's delegated authority; never self-approve visual/product/spend/release gates. No customer sending, paid provisioning, merge or deployment without separate explicit authority.
```
