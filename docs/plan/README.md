# UI-first feature and task plan

**Current execution:** follow [Current delivery scope](CURRENT_DELIVERY.md). The owner parked CRM and its connector for a separate iteration after feasibility assessment. The published backlog below is the historical baseline; it does not reactivate parked work.

This plan puts complete UI design and native presentation delivery before domain integration and optional services. It is a backlog proposal, not approval to build an application. Current authorization covers PR review, documentation/agent-tooling fixes, recommendations and GitHub publication. All application tasks remain blocked and unassigned while `.ai/state/project.json` says implementation_authorized=false. Publishing an issue does not authorize or start it.

The canonical plan is [BACKLOG.json](BACKLOG.json); every task has its own [orchestrator prompt](tasks/PLAN-001.md) and acceptance criteria. [D01–D17 policies](../spec/APPROVED_DECISIONS.md) are owner-approved; remaining proof/configuration is separate from approval. [Copilot execution guidance](COPILOT_EXECUTION.md) separates issue upload from supported delegation. [Published GitHub links](PUBLISHED.md) identify the tracking issue, features and tasks after publication.

## Delivery order

| Stage | Features | Exit and dependencies |
|---|---|---|
| M0 | F00 Readiness and decisions | Decision/evidence package, provider handover plan and synthetic UI contracts |
| M1 | F01–F03 Visual foundations, personal and rental designs | Missing onboarding/manual/account/detail paths and all S01–S13 states; Arabic/RTL included |
| M2 | F04–F05 Extended UI and visual review | S14–S21, privacy/import and bilingual accessibility storyboards; owner-ready visual CR package |
| M3 | F06 Native UI first, future only | Requires explicit application/visual authorization; SwiftUI/Compose views use approved synthetic presentation adapters |
| M4 | F07 Local domain integration, future only | After UI delivery: encrypted ledger/storage, rental/schedule invariants and local capture proofs |
| M5 | F08 CRM and optional services, future only | Manual CRM before remote ingestion/sync and verified billing; separate eligibility/spend gates |
| M6 | F09 Release gates, future only | Actual native/device/privacy/store evidence for chosen scope, independent review and owner launch decision |

Design documents may use static fixtures to define presentation behavior. They do not imply tested financial persistence or a working app. At M3, any synthetic presentation implementation must be visibly identified as a test fixture and must not ship as real financial behavior. The task paths for future modules are proposed ownership boundaries, to be confirmed by D01; they are not scaffolding created by this plan.

There are no calendar commitments. Each task has a planning range of one to three focused work sessions; split a task before dispatch if its approved slice exceeds that range. Native paired-platform work should be delegated sequentially to distinct paths, then independently reviewed. One parent and one active writer at a time is the default. No unapproved parallel writing, paid activation or customer messaging follows from this plan.

## Routing and completion

The selected session agent is orchestrator. It loads the task, verifies dependencies and authority, passes explicit subtask context to named specialists and asks a different reviewer to inspect the exact result revision. Each issue states paths, dependencies, D decisions, rules, observable acceptance and stop conditions. The parent collects evidence but cannot approve owner decisions or mark gates closed. Specification tasks need their own scoped authorization; implementation tasks additionally need the project gate and approved visuals. Resolve the review branch to an immutable commit before dispatch, record it in a fresh task JSON and generate/verify a schema-2 packet. Historical AUDIT-001 remains pinned to its original revision.

## Approved policy and execution activation

D01–D17 are approved. Minimum OS: iOS 18 / Android 14. Beta: free full access across implemented features, no payment or fixed expiry initially; later notice/restriction rules and independent complimentary grants apply. Task dependencies on D IDs now mean trace the approved policy and outstanding evidence, not re-request the same decision. The owner's request for a Copilot CLI implementation starting prompt is served by [the launch artifact](../agents/COPILOT_START_PROMPT.md). Backlog flags remain planning metadata; the executing CLI must record a genuine explicit launch authorization separately, retain visual/evidence/spend/release gates, and keep an accurate per-task state.
