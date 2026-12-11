# Greenfield delivery plan

The starting point is the proposed v1.1 master blueprint, the v1.2 repository overlay and the approved brand assets. This baseline has no application source. Use the master DOCX as the proposed product specification and its Markdown companion for navigation. The companion's closing reference to v1.0 is an authority ambiguity to resolve before relying on it for a disputed requirement. The UI contract governs how to use the supplied design references. S14–S21 still require approved visual references.

## Work order

| Work | Scope | Evidence |
| --- | --- | --- |
| G0-001 | Establish a reproducible greenfield toolchain and confirm module boundaries | Candidate version matrix, ADR proposal, build inputs and one agent handover |
| Remaining G0 | Address the blueprint's storage, native UI, speech, SMS and WhatsApp feasibility questions | Spike results with failures and unavailable hardware recorded |
| G1 | Establish shared domain rules, local persistence and native shells | JVM ledger tests, SQLite transaction and migration evidence, encrypted restore evidence and native baseline checks |
| First G2 slice | Create a personal account, record a categorized expense and show the ledger-derived balance after restart | Android offline smoke test, persistent journal checks and iOS build evidence tracked separately |
| Later increments | Voice, SMS, reminders, rental workflows, CRM and optional services | Blueprint acceptance checks for each approved increment |

The first G2 slice is a proposed delivery sequence inside the blueprint. It provides an early working path for validating the ledger and presentation. Any change to gate scope or exit criteria requires an owner decision.

## Proposed application layout

| Path | Responsibility |
| --- | --- |
| `shared/` | Kotlin Multiplatform domain, application use cases, persistence interfaces and shared tests |
| `androidApp/` | Jetpack Compose UI, Android lifecycle and platform adapters |
| `iosApp/` | SwiftUI UI, iOS lifecycle and platform adapters |
| `docs/architecture/` | Decision records for boundaries, toolchain and persistence |
| `.ai/tasks/` | Task scope, acceptance checks, owner status and handover references |

The blueprint proposes Room KMP / SQLite. Compare candidates against Android and iOS support, transactions, migration and encrypted restore before choosing a production driver. Use integer minor units with explicit currency, per-currency balanced postings, durable command IDs and atomic writes. Keep native adapters and optional AI outside the ledger's write authority.

## First finance slice acceptance

- Open a synthetic EGP account with EGP 100.00 and post a categorized EGP 12.50 expense. The displayed balance is EGP 87.50 after restart in airplane mode.
- Replay the same command ID. The balance and journal count stay the same. Reusing that ID with a different payload produces a conflict.
- Reject a currency mismatch or malformed amount before persistence. An injected write failure leaves no partial journal or balance change.
- Record the revision, toolchain, commands, exits, device or emulator and observed outcomes. Link independent review evidence to the task.

## Agent ownership

Start with the orchestrator and architect for G0-001. Use the KMP engineer as the sole writer for a shared domain task and the Android or iOS engineer for an assigned native task. The financial engineer reviews ledger decisions. QA independently reruns the assigned checks. The owner records gate decisions. Provider wrappers derive from `.ai/roles/` and must pass `python3 scripts/agent_sync.py check` after a role change. Test provider discovery and a handover in the installed clients.
