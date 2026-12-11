# PLAN-003 — Synthetic presentation ports

**Proposal only · SYNTHETIC FIXTURE / NOT REAL DATA.** Any future fixture preview must visibly disclose that it uses synthetic data. Never load real accounts, guest/contact identifiers, bank messages, balances or receipts into this adapter. No fixture value may stand in for missing production data. This document approves no UI, product behavior or release.

[Issue #15](https://github.com/ayaziz/ezeeflow/issues/15) · [Scoped task](../../../.ai/tasks/PLAN-003.json) · [Closed PLAN-001 evidence](../../../.ai/evidence/PLAN-001/review/QA.md) · [Initial independent findings](../../../.ai/evidence/PLAN-003/review/QA-INITIAL.md). Original work base `d6a4d4ededb23e6252634a4f092f00342f6fca7d`; rework base `dc0003d28c561dbbaa8244f45a145167c07988dd` on `copilot/ui-first-implementation`; publication `f07a31409d88cb5d40e181d1140b535e4543ee39`; rework packet `34774a5dc9cb1598fa7ae5211b8d0fb2c06afa7da32558aa15eef414615d2874`. The scoped G0 launch permits this proposal, not a feasibility or visual pass. Reuse the screen IDs, preserved references and ledger examples rather than the gallery's static amounts as product data.

## Route and group keys

Group keys organize fixtures only, not navigation destinations. The existing navigation remains Home, Activity, Speak, Payments, Insights; Activity includes ledger and Smart Inbox, Speak retains selected context, Spaces opens from Home, and rental and enabled Business stay within Spaces. Preserve modal origin/context and all S01–S13 references, including the approved S01/S13 branding. A preserved reference is not approval of a new state variant. S14–S21 are route contracts and X01–X10 proposed briefs; their visuals are pending. Unsupported destinations are omitted or disabled, never wired to a fake success. No changes to layout, tabs, labels, tokens or visual files.

| Group key | Stable route IDs and sourced roles | Visual source/status |
|---|---|---|
| `home` | **S01** Home (local scoped projection; attention to S04/S06) | Preserved |
| `capture` | **S02** Voice capture → **S03** Review capture; **X04** Manual capture fallback | S preserved; X pending |
| `activity` | **S04** Smart Inbox (uncertainty/duplicates/transfer candidates); **X03** Activity/detail (journal and provenance) | S preserved; X pending |
| `payments` | **S05** Payment draft (schedule, not expense); **S06** Payments (obligations); **X05** Payment detail | S preserved; X pending |
| `spaces` | **S07** Your Spaces (context switch); **X01** Onboarding and **X02** Accounts (local setup/account management, not new tabs) | S preserved; X pending |
| `rental` | **S08** Portfolio → **S09** Property; **S10** Booking draft; **S11** Reservations; **S12** Payment match; **X06** Lease; **X07** Maintenance/capex | S preserved; X pending |
| `insights` | **S13** Ask ZeeFlow (scoped read or typed review); **X08** Insights/returns. Grouping does not define an entry point for S13. | S preserved; X pending |
| `business` | **S14** CRM dashboard; **S15** Prospect review; **S16** Opportunity detail; **S17** Quotation review; **S18** Follow-up queue; **S19** WhatsApp setup | Pending; enabled Business context only |
| `settings` | **S20** Subscription; **S21** Entitlements/settings; **X09** Import/restore; **X10** Privacy/permissions | Pending |

Sources: [Master v1.1](../../product/MASTER_BLUEPRINT_TEXT.md) §§08–11, 15; [UI contract](../../design/UI_IMPLEMENTATION_CONTRACT.md) and [reference gallery](../../design/reference.html); [Screen specifications](../../spec/SCREEN_SPECIFICATIONS.md) route table, missing design briefs and beta overlay (BR-19). D01 targets SwiftUI on iOS 18 and Compose on Android 14 with shared business logic behind ports; OS minimums do not imply capabilities. Under D07/D15, initial beta is free full access across implemented features subject to capability, with no payment/receipt or fixed expiry initially. No live prices, checkout, automatic charge or lifetime promise; later restrictions require advance notice and preserve data/manual finance/read/export. Complimentary and verified-store grants stay separate from beta.

## Snapshot and intent boundary

Conceptual types, not SDKs, persistence schemas or a new command API:

```text
FixtureSetV1 = { schemaVersion: 1, mode: synthetic_fixture, asOf: CairoDateTime,
                 currencyRegistryVersion: string, sources: SourceRef[], views: FixtureSnapshot[] }
FixtureSnapshot = { id: SnapshotId, route: RouteId, scope: { workspaceId: WorkspaceKey,
                    spaceId?: SpaceKey, subjectId?: SubjectKey }, state: ViewState,
                    body?: RouteView, sourceIds: FixtureId[], allowedIntents: IntentKind[] }
RouteView = typed route projection of keyed rows/drafts, per-currency totals or metrics
Money = { minorUnits: signed decimal integer string, currency: ISO code, exponent: integer }
SourceRef = { id: FixtureId, kind: synthetic_input | synthetic_projection, ref: spec section or vector,
              inputIds?: FixtureId[] }
ViewState = ready | loading | empty | offline | error | conflict | unavailable
IntentKind = open | back | cancel | refresh | retry_read | edit_draft | review | confirm_request
Intent = { kind: IntentKind, snapshotId: FixtureId, targetId?: FixtureId }
```

Use the state names verbatim and use stable `fx.*` IDs, not display text, list index, translated text, timestamps or production UUIDs. Use separate snapshot IDs for state variants and keep entity/source IDs stable across them. `RouteView` carries only fields needed by its route; preserve source IDs on displayed facts and derived totals. Date-only values use ISO local dates; the fixture clock is `2026-12-10T09:41:00+02:00` in `Africa/Cairo` (UI contract). Label currency and workspace/space where relevant. Keep sums scoped by currency (no implicit FX); distinguish a computed zero from an absent/unknown value. Presenters format values, not calculate financial truth.

| Identity class | Resolution rule |
|---|---|
| Opaque context keys | `workspaceId`, `spaceId`, `accountId`, `unitId`, and `scenarioId` identify fixture context, not rows. Recognize `fx.workspace.demo`, `fx.space.personal`, `fx.space.rental`, `fx.account.bank` (personal), `fx.unit.one` (rental), and the two scenario keys below. `scope.subjectId` is a focus key, not a promise of a row in loading/error or any other snapshot. Key equality does not prove that an entity is present, settled or available. |
| Snapshot and source references | Explicit snapshot links such as `draftSnapshotId` or `cancelTargetId` resolve to a named `views` entry for review or navigation only. `sourceIds` and a source record's `inputIds` resolve against top-level `sources`; provenance is not financial evidence. |
| Local rows and projection inputs | Actual draft/journal/booking/declaration/obligation/receipt/allocation rows are identified within the selected snapshot by `(snapshotId, rowId)`. A projection's row `inputIds` and an actual allocation's `receiptId` and `obligationId` resolve to appropriate rows in that same snapshot. Include typed local rows when needed; never resolve financial inputs through another variant. |
| Rejection and replay metadata | A candidate key in a rejection identifies the item under review, not a settled row or an allocation input. In the reversed-receipt variant retain `fx.receipt.advance` as `candidateReceiptId`; only a local row explicitly marked settled may support cash or an allocation. `sameAcceptedReplay.resultId` names the expected original result in the replay example, not a row assertion for the timeout or a navigation target. |

Render one snapshot at a time. Variants are separate examples, not a merged history: a shared scenario, subject or row ID never imports statuses, amounts, receipts, allocations or totals from another snapshot. A declared-only or rejected match must not borrow the settled row or outstanding total from the allocated variant.

Fixture intents may select a fixed snapshot or change transient review selection only. `confirm_request` in a fixture is an inert review intent or explicitly scripted transition, never a post, settlement, send, purchase or permission grant. Back/cancel restore origin and draft as appropriate; cancelling voice discards transient audio. In future production an explicit user confirmation can hand typed input to the deterministic application service; it owns scope, expected revision, validation, atomic commit, idempotency and authoritative results. No parser, customer text, AI output or fixture ID enters that execution path as authority. An unknown account requires an explicit scoped unassigned bucket in review; never guess cash or count unresolved money in account liquidity (BR-02). No success from a preview, message, animation or timeout.

Fixture `mutation: "none"` describes only the inert adapter's behavior, including when nested in replay metadata; it never reports that a financial command failed, rolled back or did not commit. For `confirmation_result_unknown`, retain the draft and any displayed last-known projection without asserting a new authoritative balance. Back/cancel returns to the origin context, not to the known-success variant as proof of the outcome, and does not cancel the underlying command. Block a fresh confirmation while unresolved; an authoritative retry may replay only the same command ID and canonical payload in the same workspace (BR-03). The outcome stays unknown until an authoritative result arrives; replay of an already accepted command returns its original result, without a second write.

## State transitions and honest actions (BR-19)

| State key | Entry / display | Allowed recovery or exit |
|---|---|---|
| `ready` | Scoped query returns data; show source and freshness as relevant. A draft is not a posted result. | Use only sourced actions available in context; refresh may return to `loading`. |
| `loading` | Initial read or refresh in flight; no numeric placeholders that look like balances. | Back/cancel when applicable; resolve to the actual query outcome. Disable repeat confirmation while pending. |
| `empty` | Successful scoped read, no matching rows; not an error, zero balance or unsupported capability. | Use an existing supported primary action or go back; omit still-pending actions such as unapproved account setup UI. |
| `offline` | Connectivity absent. Show only available local data/capabilities and mark any permitted cached data with its freshness; no remote success. | Continue supported local/manual actions; retry the remote read only when available. No silent cloud fallback. |
| `error` | Read/storage/validation failure with safe reason, field errors where relevant, and preserved draft. | Retry a retryable read, correct fields, or back/cancel. Future unknown command outcome retries the same command ID and canonical payload, not a fresh submission (BR-03). |
| `conflict` | Revision mismatch or unavailable overlapping stay; retain draft and provide authoritative revision or availability context when known. Neither branch commits or overwrites. | Refresh and review; revise, select another available sourced option, or cancel. Changed payload under the same command ID is a mismatch, not a revision conflict. |
| `unavailable` | Feature, permission, metric inputs or visual route unavailable; show the reason, never a fake value or dead action. | Manual alternative/settings only where supported and appropriate; otherwise back or no action. |

Unhappy-path expectations are specification examples, not test results: a timed-out confirmation preserves the draft and can only resolve from an authoritative result; no fixture click proves a write. No-connectivity or denied speech may offer manual capture where actually available, not implied remote access. Missing occupancy denominator/NOI history or basis yields `unavailable`, not zero or silent annualization. D13 projections distinguish forecast/realized and carry period, freshness, numerator/denominator and basis as applicable, including excluded owner-use/maintenance nights. D11 recurrence carries intended day, local due time, IANA zone and stable occurrence identity (clamp then return to intended day; first valid instant in a gap, earlier instant once in a fold; keep zone during travel; preview edits to selected future unsettled occurrences only).

## Minimum handoff to data and finance writers

In the separately assigned fixture file, include one resolvable snapshot for each state key; no need for a cross-product of every state and route. Use disjoint personal and rental `spaceId`s in one synthetic workspace (`fx.workspace.demo`, `fx.space.personal`, `fx.space.rental`), an explicit clock/zone, source records and scoped per-currency totals. Keep amounts below as inputs for the next writer, not a dataset. EGP uses exponent 2 in these examples (D10); do not infer support for FX or another currency from the grouping shape.

| Acceptance scenario ID | Inputs and stable fixture links | Required presentation outcome |
|---|---|---|
| `fx.scenario.opening-expense` | Personal `fx.account.bank`; `fx.journal.opening` EGP 100.00 (`10000`) and `fx.journal.expense` EGP 12.50 (`1250`) on the fixture date. Provenance `fx.source.opening-expense` → domain ledger vectors. | S01 and pending X03 show EGP 87.50 (`8750`) in the known-result example. A lost response leaves the command outcome unknown, not rejected or rolled back; the timeout example retains the draft and does not borrow the known result. Replay of the same accepted command returns its original result, not a second expense (BR-02/03). |
| `fx.scenario.booking-allocation` | Rental `fx.unit.one`, `fx.booking.five-nights`, `fx.obligation.stay`: Cairo `[2026-12-20, 2026-12-25)`, EGP 3,500/night (`350000`); `fx.declaration.advance` EGP 5,000 (`500000`); separately settled `fx.receipt.advance` EGP 5,000; `fx.allocation.advance` links that receipt and obligation. Provenance `fx.source.booking-allocation` → domain booking fixture. | S10/S11/S12: quote/declaration is not a hold or receipt. Confirmation rechecks availability and creates the EGP 17,500 (`1750000`) obligation without posting cash. Allocate the existing receipt once, leaving EGP 12,500 (`1250000`) outstanding. Claim alone, overlap, reversal/mismatch or attempting EGP 5,000.01 from this receipt cannot yield a successful match; no second receipt on replay (BR-03/08/09; D12). Cash movement and obligations come first; advance rent and refundable security are separate liabilities; earned rent follows completed local nights independently of receipt, with audited corrections (D14). Cash received is not NOI. |

Trace: [Product flows](../../spec/PRODUCT_FLOWS.md) BR-02/03/06–10; [Domain contracts](../../spec/DOMAIN_CONTRACTS.md) shared command protocol and proposed ledger examples; [Approved decisions](../../spec/APPROVED_DECISIONS.md) D01/D06/D07/D10–D14; [PLAN-001 finance trace](../../plan/decisions/FINANCE.md). Registry/overflow, Cairo DST and replay, booking race and cancellation, metric inputs and recognition schedules remain proof/configuration work, not new policy decisions. Pending visuals, native/accessibility/device evidence and independent review remain separate.

**Writer handoff:** Only this proposal path is assigned here. Next: `data-architect` aligns `../fixtures/presentation-v1.json` with the identity, local-row, rejection and timeout rules above; `financial-engineer` follows within the assigned expectations scope. The orchestrator revalidates the governing packet as applicable and sends the exact assembled result to a separate `qa-engineer` context. This slice does not change the dataset or verify financial/runtime acceptance.
