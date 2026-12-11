# PLAN-003 — Define synthetic UI fixtures and presentation port contracts

Feature: F00. Planned status: planned. Backlog execution_authorized=false; an explicit launch authorization is recorded separately, never inferred from an issue. Type: specification. Owner: orchestrator. Specialists: business-analyst, data-architect, financial-engineer. Independent reviewer: qa-engineer.

Dependencies: PLAN-001. Approved policy dependencies: D10, D11, D12, D13, D14. Read APPROVED_DECISIONS.md; these IDs are not unapproved policy questions. Remaining evidence/design/configuration is listed separately in DECISIONS.md. Route scope: S01–S21, X01–X10. Effort: 1–3 focused work sessions; planning range, not a dated commitment.

## Write scope and acceptance

Candidate paths: `docs/ui-proposals/fixtures/`, `docs/ui-proposals/presentation/`. Formal reviewer evidence: `.ai/evidence/PLAN-003/`. Protected references and human approval/authority files are excluded from ordinary task writes.

- [ ] Stable synthetic IDs, Cairo dates, per-currency totals and source provenance
- [ ] Include loading/empty/offline/error/conflict/unavailable states with no product claims
- [ ] Opening 100 minus 12.50 equals 87.50; five-night booking totals 17500 and allocated receipt leaves 12500

## Orchestrator execution prompt

```text
Act as the canonical orchestrator for PLAN-003: Define synthetic UI fixtures and presentation port contracts.
Use ayaziz/ezeeflow and source branch review/greenfield-spec-agent-audit. Resolve the selected source to an immutable revision, record plan/source hashes and actual HEAD in a fresh task record. Read AGENTS.md, .ai/PROTOCOL.md, project state, docs/spec/APPROVED_DECISIONS.md, the sourced owner decision record, docs/plan/BACKLOG.json, COPILOT_EXECUTION.md and relevant canonical roles.
D01–D17 policies are approved; do not repeatedly ask the owner to approve them. Preserve iOS 18 / Android 14 minimums, reviewed financial drafts, and free full-access beta across implemented levels with no initial fixed expiry/payment. Policy approval is not feasibility proof, individual new-screen approval, paid spending or release authority.
This backlog retains execution_authorized=false. Verify a separate current owner launch/task authorization; a pasted owner starting prompt may explicitly delegate routine execution/closure, but cannot waive retained owner-only gates. Complete dependencies (PLAN-001); use approved policies (D10, D11, D12, D13, D14) and check remaining evidence. Implementation requires the actual project gate to be the JSON boolean true. Do not edit owner records under an ordinary task. Do not turn missing hardware, credentials or unsupported delegation into a fake pass.
Generate and verify a current packet. Rules: BR-02, BR-03, BR-08, BR-09, BR-19. Delegate sequential bounded subtasks to business-analyst, data-architect, financial-engineer using named canonical profiles, each with full objective, source hashes, immutable revision, precise assigned path subset, applicable approved policy, acceptance and stop conditions. Require actual returned evidence; one active writer per path.
Candidate write scope: docs/ui-proposals/fixtures/, docs/ui-proposals/presentation/. If a proposed module path needs adjustment to match approved architecture, resolve the boundary before work and record the authorized scope. Preserve original assets and approval state. After writers stop, give qa-engineer an independent context at the exact result revision. Never simulate specialists or independent review: report BLOCKED_PROVIDER_DELEGATION if unavailable.
Verify the acceptance checklist with relevant actual checks. Return files, commands/exits, observed versus unavailable evidence, reviewer findings and handover. Advance routine work only under the launch's delegated authority; never self-approve visual/product/spend/release gates. No customer sending, paid provisioning, merge or deployment without separate explicit authority.
```
