# UI-006 — Financial expectations for schedules and settlements

**Proposed acceptance fixtures · synthetic data only.** These are expected outcomes, not observed ledger or native UI behavior. [Issue #21](https://github.com/ayaziz/ezeeflow/issues/21) · [Scoped task and unchanged acceptance](../../../.ai/tasks/UI-006.json) · [Acceptance scenarios](ACCEPTANCE.md) · [State brief](STATE_BRIEFS.md).

| Unchanged task acceptance | Vectors and earlier scenarios | Governing source |
| --- | --- | --- |
| Schedule creates no expense; mark paid selects existing or creates one settlement | F01–F03; [SCH-01/02](ACCEPTANCE.md#s05--schedule-and-notification-recovery), [SET-01–04/CMD-01](ACCEPTANCE.md#s06-and-x05--read-navigate-and-record-settlement) | [Master §§04, 05, 15](../../product/MASTER_BLUEPRINT_TEXT.md), [BR-03/06](../../spec/PRODUCT_FLOWS.md#capture-and-finance), [command protocol and integrity](../../spec/DOMAIN_CONTRACTS.md) |
| Show unpaid/partial/paid/overdue and denied notifications | F01, F04; [PAY-01–03](ACCEPTANCE.md#s06-and-x05--read-navigate-and-record-settlement), [NOT-01/02](ACCEPTANCE.md#s05--schedule-and-notification-recovery) | [S05](../../design/UI_IMPLEMENTATION_CONTRACT.md#s05--payment-draft), [S06](../../design/UI_IMPLEMENTATION_CONTRACT.md#s06--payments), [X05](../../spec/SCREEN_SPECIFICATIONS.md#missing-design-briefs), [BR-19](../../spec/SCREEN_SPECIFICATIONS.md#state-and-interaction-rules) |
| Preview month-end/DST/timezone changes without rewriting settled occurrences | F05–F07; [REC-01–04](ACCEPTANCE.md#d11--preview-and-apply) | [D11](../../spec/APPROVED_DECISIONS.md#d11--recurrence-and-time-zones), BR-03/06/19 |

Reuse the accepted UI-002 [route map](../navigation/ROUTE_MAP.md) and [state patterns](../components/STATE_PATTERNS.md), UI-003 [minor-unit and retry scenarios](../personal-foundation/ACCEPTANCE.md), and [PLAN-003 fixture JSON](../fixtures/presentation-v1.json) and [financial expectations](../fixtures/FINANCIAL_EXPECTATIONS.md). Under [D06](../../spec/APPROVED_DECISIONS.md#d06--visual-acceptance-policy), S05/S06 references and tokens stay unchanged; X05 and missing states remain proposals. No production UI, notification wiring or new action is implied.

## F01 — Schedule, partial payment and the overdue boundary

Fixture scope is `fx.workspace.demo` / `fx.space.personal`. All table amounts are integer **EGP minor units, exponent 2** (`3000` = EGP 30.00); serialized money is e.g. `{"minorUnits":"3000","currency":"EGP","exponent":2}`. `fx.egp.v1` is a fixture convention, not a production money registry. The scenario extends a **copy** of the PLAN-003 opening/expense facts (`10000 − 1250 = 8750` in `fx.account.bank`); assume independent confirmation that `fx.journal.expense` is a qualifying first payment for this synthetic obligation. Amount similarity by itself does not establish that relationship. The Rental fixture is not a candidate. Labels for new fixture IDs are aliases, not an ID-generation scheme.

On `2026-12-10T07:41:00Z` (`09:41+02:00` in `Africa/Cairo`), confirm a reviewed monthly schedule `S`, intended day **31**, local time **09:00**, chosen zone `Africa/Cairo`, due `3000` per occurrence and fixture lead time **60 minutes**. First occurrence `O` (sequence 1) is due `2026-12-31T09:00:00+02:00` = `2026-12-31T07:00:00Z`; its reminder target is `08:00+02:00` = `06:00Z` on the same date, not proof of delivery. “Assign later” is not selection of the bank account. The schedule creates the series and initial occurrences, not a journal, allocation or money movement. The pre-existing bank amount stays `8750`.

| Checkpoint (UTC) | Due | Paid by active allocations | Outstanding | Status | Journal / allocation counts | Bank |
| --- | ---: | ---: | ---: | --- | --- | ---: |
| Schedule saved, `2026-12-10T07:41:00Z` | 3000 | 0 | 3000 | Unpaid | 2 / 0 | 8750 |
| No-allocation branch, `2026-12-31T07:00:01Z` | 3000 | 0 | 3000 | Unpaid · Overdue | 2 / 0 | 8750 |
| Main path: existing payment linked, `2026-12-30T07:00:00Z` | 3000 | 1250 | 1750 | Partially paid | 2 / 1 | 8750 |
| Main path: exactly due, `2026-12-31T07:00:00Z` | 3000 | 1250 | 1750 | Partially paid | 2 / 1 | 8750 |
| Main path: after due, `2026-12-31T07:00:01Z` | 3000 | 1250 | 1750 | Partially paid · Overdue | 2 / 1 | 8750 |
| Main path: new settlement committed, `2027-01-01T08:00:00Z` | 3000 | 3000 | 0 | Paid, not overdue | 3 / 2 | 7000 |

Counts include the two pre-existing journals and only this fixture's allocations. The no-allocation row is a branch, not a step before the main path. Timing compares the controlled clock strictly against the due **instant**, not the device date or the delivery state. The authoritative projection supplies the values to S06/X05; the presenter does not post or reconstruct balances from missing data.

## F02 — Exclusive settlement paths and eligibility

- **Existing (`C-existing`):** after explicit selection and review, link `fx.journal.expense` to `O` by allocation `A1` for `1250`. Journal delta **0**, allocation delta **+1**, ledger balance delta **0**. Review identity, payment already made, recipient/classification as applicable, effective date and allocated amount. Neither path starts selected; an empty eligibility list never switches to New.
- **New (`C-new`):** for the remaining `1750`, review an actual payment already made, effective Cairo date `2027-01-01`, user-selected `fx.account.bank`, explicit expense classification and `1750` allocated to `O`. Commit one journal `J-new` and one allocation `A2` **atomically**. Synthetic balanced legs: reviewed expense `+1750`, bank `−1750`, both EGP; their sum is `0`. Outstanding becomes `3000 − (1250 + 1750) = 0`; bank becomes `8750 − 1750 = 7000`. No new account/classification default is inferred. Paid no longer offers Mark paid.
- **Reject without either write:** submit both or neither path; use a different workspace, space, currency or invalid exponent; select a reversed, unconfirmed, fully allocated or otherwise ineligible transaction; or target a cancelled or already fully covered occurrence. Active allocation must be positive and within **both** the transaction's unallocated eligible amount and the occurrence's outstanding. Before `A1`, `1251` exceeds the available `1250` by one; after `A1`, `1751` exceeds the `1750` outstanding by one even if the transaction can cover it. Recheck current authority, identity, scope, balances, eligibility and expected revision inside the local transaction. A lost candidate or stale revision requires refreshing and renewed review, never substitution. Back/Cancel before submission writes nothing.
- The app **records**, never initiates, a payment. No bank/provider instruction, transfer, charge, external send or customer message. A customer claim, imported statement text alone, or AI draft is not settlement evidence. AI never posts. In a separate read-only reversal variant, if `A2` is recorded as reversed and `A1` remains active, preserve both links but count only `1250`; outstanding returns to `1750`, and the state after due is Partially paid · Overdue. A cancellation remains Cancelled, not Paid; neither case invents a refund or adds an execution route. No bank balance is inferred from reversal of an allocation alone.

## F03 — Replay and atomicity

Apply [CMD-01](ACCEPTANCE.md#s06-and-x05--read-navigate-and-record-settlement) to CreateSchedule, both settlement paths, and the supported edit. Preserve the workspace, reviewed intent, command ID and canonical payload across timeout/restart. While unresolved, report pending or outcome unknown, keep origin and scope, and prevent a second path or fresh submission. Check or retry the **same** command. Before commit, neither the command receipt nor any of that command's effects are visible; after commit, a lost response and identical replay return the original result and IDs (`S`/`O`, `A1`, `J-new`/`A2`, or the edited occurrence ID respectively) with no extra journal, allocation, series, occurrence or edit. Persist the receipt, applicable aggregate revisions and local effects (including outbox bookkeeping if applicable) together. This is not permission for external dispatch. Same workspace/ID with changed canonical payload (e.g. `1750` → `1749`) returns `DUPLICATE_PAYLOAD_MISMATCH` and writes nothing; `CONFLICT` denotes an aggregate revision mismatch. A fresh ID doesn't bypass eligibility or authorize a duplicate settlement. Do not infer success from a reminder, animation or draft.

## F04 — Unknown, unavailable, zero and permission

| Authoritative facts / limitation | Expected display and financial consequence |
| --- | --- |
| Due amount explicitly unknown | Keep the unknown flag and explicit EGP, not `0`. If this schedule case is supported, saving still creates no journal; otherwise keep the draft and explain the missing requirement. Outstanding and overdue are indeterminate. An authoritative paid value may be shown separately; no guessed settlement eligibility or confirm action. |
| Due `3000`, allocation read unavailable | Show known due; paid, outstanding and status unavailable. Do not present an empty allocation list or zero. Keep confirmation unavailable pending supported refresh. Label any last-known facts with freshness, not as current. |
| Authoritative active allocations total `0` on a known due; or outstanding `0` after full allocation | These are known zeros: first row of F01 is Unpaid with outstanding `3000`; last row is Paid with outstanding `0`. A zero metric is not an empty read and is not permission to schedule or allocate a zero amount. |
| S06 30-day read | A confirmed empty list alone supports “No upcoming payments.” In a separate mixed snapshot with one known upcoming EGP `3000` and one unknown due, label `3000` as known-only, not the total. If the read is unavailable, show no guessed total or coverage. |
| Notification denied, still denied after settings return, granted after return, unreadable or missed | Only delivery/permission presentation can change. Keep `S`/`O`, due instant, paid/outstanding/status, journals, allocations and balances unchanged by the permission transition. Keep supported native settings recovery separate from the Reminder editor and X10; do not claim settings access or delivery without evidence. A valid schedule confirmation remains independent of delivery permission. |

## F05 — Cairo month-end and DST vectors

Two independent monthly previews use intended day **31**, wall time **09:00**, `Africa/Cairo`. Preview writes nothing; February clamps while March returns to 31. DST rows are separate wall-time fixtures, not changes to that monthly series.

| Vector | Requested local wall time | Resolved ISO local with offset (`Africa/Cairo`) | UTC |
| --- | --- | --- | --- |
| Common Jan | `2027-01-31T09:00:00` | `2027-01-31T09:00:00+02:00` | `2027-01-31T07:00:00Z` |
| Common Feb | `2027-02-31` intended day 31 at `09:00:00` (not a valid date input) | `2027-02-28T09:00:00+02:00` | `2027-02-28T07:00:00Z` |
| Common Mar | `2027-03-31T09:00:00` | `2027-03-31T09:00:00+02:00` | `2027-03-31T07:00:00Z` |
| Leap Jan | `2028-01-31T09:00:00` | `2028-01-31T09:00:00+02:00` | `2028-01-31T07:00:00Z` |
| Leap Feb | `2028-02-31` intended day 31 at `09:00:00` (not a valid date input) | `2028-02-29T09:00:00+02:00` | `2028-02-29T07:00:00Z` |
| Leap Mar | `2028-03-31T09:00:00` | `2028-03-31T09:00:00+02:00` | `2028-03-31T07:00:00Z` |
| Cairo gap | `2026-04-24T00:30:00` | `2026-04-24T01:00:00+03:00` | `2026-04-23T22:00:00Z` |
| Cairo overlap, chosen | `2026-10-29T23:30:00` | `2026-10-29T23:30:00+03:00` | `2026-10-29T20:30:00Z` |
| Cairo overlap, rejected later alternative | `2026-10-29T23:30:00` | `2026-10-29T23:30:00+02:00` | `2026-10-29T21:30:00Z` |

Gap: immediately before the transition, `2026-04-23T21:59:59Z` is `2026-04-23T23:59:59+02:00`. At the transition, Cairo jumps to `01:00:00+03:00`; first valid instant is **01:00**, not 01:30 (which would add the gap duration). Overlap: emit **one** occurrence at the earlier instant; never emit a second occurrence at the rejected instant. Names, reasons, offsets and local dates must be readable separately from reminder timing, including in RTL.

## F06 — Device travel without edit

For the common February occurrence, switch only the device zone from Cairo to `America/New_York`. Due remains `2027-02-28T09:00:00+02:00` in `Africa/Cairo` and `2027-02-28T07:00:00Z`. As a cross-check that same instant is `2027-02-28T02:00:00-05:00` in New York, **not** 09:00 in New York. Neither this conversion nor travel changes stored zone, due instant, ID, allocation or history.

## F07 — Explicit timezone edit of a selected future unsettled scope

Separate snapshot of a day-31 monthly series `T` at `2026-12-10T07:41:00Z`. In a preview only, propose changing `Africa/Cairo` → `America/New_York`, retaining intended day 31 and wall time 09:00 **for the reviewed selection**. Select only `T-04`, confirmed future, unpaid and without allocations. `T-03` is equally eligible but deliberately unselected; `T-02` has already been paid ahead of its future due date. IDs below remain the same before, on Cancel, after Apply, and on replay.

| ID / scope | Current Cairo local | Current UTC | Local after successful Apply (zone) | UTC after Apply |
| --- | --- | --- | --- | --- |
| T-01 — past, unsettled | `2026-11-30T09:00:00+02:00` | `2026-11-30T07:00:00Z` | `2026-11-30T09:00:00+02:00` (Cairo) | `2026-11-30T07:00:00Z` |
| T-02 — future, settled | `2026-12-31T09:00:00+02:00` | `2026-12-31T07:00:00Z` | `2026-12-31T09:00:00+02:00` (Cairo) | `2026-12-31T07:00:00Z` |
| T-03 — future, unsettled, not selected | `2027-01-31T09:00:00+02:00` | `2027-01-31T07:00:00Z` | `2027-01-31T09:00:00+02:00` (Cairo) | `2027-01-31T07:00:00Z` |
| T-04 — future, unsettled, selected | `2027-02-28T09:00:00+02:00` | `2027-02-28T07:00:00Z` | `2027-02-28T09:00:00-05:00` (New York) | `2027-02-28T14:00:00Z` |

Preview reports **one** selected/affected occurrence, the old/new rules and dates, and no applied changes. Cancel keeps all four rows at their original values. Apply moves only `T-04` by **+7 hours UTC** without replacing its identity; no duplicate occurrences and no changes to money, journal, allocations, settled history or any unselected occurrence. Do not re-key from a displayed date or a device-local timestamp. If `T-04` settles or becomes ineligible after preview, do not apply the stale selection, substitute another item or change history; refresh for review. If the read is unavailable, leave Apply unavailable. This case deliberately does not decide eligibility of partially covered items or the treatment of not-yet-materialized occurrences.

## Evidence and handoff

- Base: `519c498833250d34e89a399fec83a943a77ab079`, `copilot/ui-first-implementation`; source `f07a31409d88cb5d40e181d1140b535e4543ee39`, backlog SHA-256 `64b4a3f965994625722c2e93e4053476bb69524defa1ac007847b98b793e1287`. Input packet `8042112d7a42fdac3c3f4b30800e4a5198f2024086ada8b426e48a9cbd6c4add`. UI-002/UI-003 accepted specifications and released UI-006 state/acceptance artifacts are inputs, not changes.
- Verification is limited to local static integer/calendar checks and artifact checks; no app, transaction/crash, native visual, accessibility or physical-device tests. The current fixtures neither choose a production currency registry/range nor validate platform timezone data or delivery behavior.
- Residual decisions/evidence: eligible explicit-unknown cases and edit behavior outside the selected fixture (including partial coverage and not-yet-materialized occurrences) need contract clarification before wiring; runtime clock/timezone/replay evidence and D06 visual/state approvals (including X05, preview, calendar and reminder recovery) remain separate. D06/D11 themselves are not reopened.
- Financial writer released. Next: orchestrator assembles the exact candidate and obtains independent UX review against unchanged acceptance in a separate context. This file is a proposal, not independent review or owner approval.
