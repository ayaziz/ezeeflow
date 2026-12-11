# Greenfield specification review

Status: proposed supplement, 11 December 2026. This review does not ratify product decisions or authorize an application. Repository name remains ezeeflow; the approved product brand remains ZeeFlow.

Read the preserved [master](../product/MASTER_BLUEPRINT_TEXT.md), [UI contract](../design/UI_IMPLEMENTATION_CONTRACT.md), then these proposed specifications. In an unresolved conflict, block the affected implementation and consult [decisions](DECISIONS.md). These specifications make candidate behavior reviewable; they do not silently override the master DOCX or approved assets.

| Document | Purpose |
|---|---|
| [Product and flows](PRODUCT_FLOWS.md) | Personas, boundaries, lifecycle transitions, exceptions |
| [Domain contracts](DOMAIN_CONTRACTS.md) | Command envelope, schema, transaction boundaries, ledger examples |
| [Screen specifications](SCREEN_SPECIFICATIONS.md) | Routes, missing states, accessible interaction and visual dependencies |
| [Architecture and operations](ARCHITECTURE.md) | Module contracts, security boundaries, recovery and CI design |
| [Delivery and acceptance](DELIVERY.md) | Traceability, dependency order, test vectors and readiness gates |
| [Decisions](DECISIONS.md) | Explicit unresolved owner and feasibility decisions |
| [Audit](../audit/REPORT.md) | Baseline inventory, findings, remediation and limits |

The audit authorization is the user's explicit request to audit, remediate, create a review branch and draft PR. It permits documentation and agent tooling changes in this review only. `.ai/state/project.json` remains implementation_authorized=false. No human approval records are fabricated.

The follow-up adds [D01–D17 recommendations](DECISION_RECOMMENDATIONS.md), an [independent review](../audit/PR1_INDEPENDENT_REVIEW.md) and a [UI-first GitHub plan](../plan/README.md). Native UI work is planned before domain integration, with authorization and visual gates retained.

## Current approved policy overlay

Read [APPROVED_DECISIONS.md](APPROVED_DECISIONS.md) before older proposals. D01–D17 are approved, including the minimum OS and full-access beta amendments. [Approved errata](../governance/APPROVED_ERRATA.md) resolves the source-version/visual-metric conflicts without editing original assets. Approval does not claim all detailed designs or feasibility tests passed. The executing Copilot CLI still needs its own genuine launch authorization.
