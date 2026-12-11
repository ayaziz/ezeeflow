# Approved decisions D01 through D17

Status: owner-approved policies, recorded 11 December 2026. This overlay transcribes the decision exchange and the final instruction to approve all remaining recommendations and maintain the docs. [Machine-readable source](../../.ai/approvals/D01-D17-2026-12-11.json) retains the actual approval quotes and amendments. This is policy approval, not proof of feasibility, automatic visual approval, paid spending or application execution.

The owner subsequently requested a starting prompt to delegate implementation to Copilot CLI. That request is handled by [the copy-ready launch prompt](../agents/COPILOT_START_PROMPT.md); this documentation pass does not launch a CLI session or silently activate its execution gate.

## D01 — Native architecture and minimum OS

SwiftUI for iOS, Jetpack Compose for Android and KMP shared business logic. Minimum iOS 18 and Android 14. Platform/storage capabilities stay behind interfaces.

Remaining evidence or configuration:

- Exact compatible toolchain/dependency pins and real Android/macOS builds

## D02 — Encrypted local storage and recovery

Evaluate Room KMP with a proven encrypted SQLite driver first. Keep storage behind interfaces, device keys in native secure storage, and encrypted backup recovery under a user-held key without mandatory cloud login.

Remaining evidence or configuration:

- Select and prove the exact driver on both platforms
- Migration, wrong-key and fresh-device restore evidence

## D03 — Voice and intelligence

Use verified on-device speech and deterministic parsing. Initially every financial capture is a draft requiring user confirmation; AI cannot post directly. Keyboard/share/paste remain available; an offline-model download needs validation and opt-in. Never silently fall back to cloud.

Remaining evidence or configuration:

- Frozen representative 500-command Arabic/English/mixed corpus on named devices
- Report exact extraction accuracy, coverage, abstentions and latency separately; >=99% amount/currency target is not an achieved result

## D04 — SMS baseline and enhancements

Selected share/paste is the baseline. Evaluate user-configured iOS Shortcuts/App Intents and eligible Android SMS access as optional enhancements. Exclude OTPs/unrelated messages and retain manual fallback.

Remaining evidence or configuration:

- Physical-device locked/reboot/missed-event/dedup tests
- Distribution-policy and permission eligibility

## D05 — WhatsApp baseline and transport

Manual selected share/paste produces reviewed inquiries/contacts reused through quote and booking. Official business transport is optional later, subject to eligibility/consent/pricing. No personal chat scraping, history guarantee or autonomous sending. A deposit claim is not settlement proof.

Remaining evidence or configuration:

- Account-specific eligibility/coexistence, consent, pricing and delivery proof

## D06 — Visual acceptance policy

Preserve S01-S13, tokens and approved branding. Use Manrope and IBM Plex Sans Arabic subject to license/file checks; map native icons explicitly. Approve missing route/state designs and separate platform goldens. Normative visual check: >=98% unmasked pixels within per-channel RGB delta 12; SSIM diagnostic only. Semantic, clipping, wrong-amount and accessibility failures override scores.

Remaining evidence or configuration:

- Font files/licenses and native icon mapping
- Individual new route/state designs, masks and iOS/Android screenshot baselines remain separately approvable

## D07 — Full-access free beta

Provide a free full-access beta for all implemented tiers/features subject to capabilities, no fixed expiry initially and no payment required. Owner may later introduce paid tiers, extend beta or retain selected users on explicit complimentary grants. Give advance notice before restricting access; never automatically charge. Preserve data and basic manual finance/read/export. Permanent complimentary access is a separate explicit grant, not a lifetime promise from beta.

Remaining evidence or configuration:

- Notice lead time and grant/revocation delivery details
- Future paid prices/quotas/discounts/trial/SKUs remain hypotheses and require interview/store validation

## D08 — Single-device authority before optional sync

Start with one authoritative device per workspace. Encrypted backup is not sync. Future shared bookings require online authoritative availability/revision checks; offline changes stay tentative. Never silently last-write-wins financial records or reservations.

Remaining evidence or configuration:

- Prove the later sync/reservation protocol, isolation and conflict resolution

## D09 — Budget control

Use existing devices, subscriptions and allowances. New paid subscriptions/resources/capacity require explicit owner approval. Budget register separates existing costs, incremental spending and founder time; agree cap, alerts and monitoring responsibility before paid activation.

Remaining evidence or configuration:

- Specific spending caps, allocations and approvals for new paid services

## D10 — Currencies and FX

Deliver EGP and same-currency transfers first, with currency-aware integer minor units from a versioned registry. Never sum raw currencies. Future FX records both amounts, rate/source/time, rounds decimal half-even once at final minor-unit conversion and accounts explicitly for residuals. No silent rate fetching.

Remaining evidence or configuration:

- Verified registry/version, overflow/FX/rounding fixtures
- Realized/unrealized FX reporting policy remains a separate decision

## D11 — Recurrence and time zones

Retain intended calendar day: clamp invalid month-end dates then return to the intended day next month. Store recurrence, local due time, IANA zone and stable occurrence IDs. DST gaps move to first valid instant; repeated times use earlier occurrence once. Keep chosen schedule zone during device travel. Preview changes and apply only to selected future unsettled occurrences; never rewrite settled history.

Remaining evidence or configuration:

- Cairo DST/leap/month-end/timezone edit and replay fixtures

## D12 — Booking and rental policies

Whole-unit bookings, check-in inclusive/checkout exclusive, adjacent turnover allowed unless explicitly blocked. Quotes do not hold inventory. Later explicit holds need visible approved expiry. Recheck availability at confirmation; declaration is not receipt. Cancellation releases inventory/updates obligations without automatic sending or unverified refund; fees/refund terms must be explicit.

Remaining evidence or configuration:

- Specific configurable capacity, hold durations and fee/refund settings
- Race/cancellation/actual-settlement evidence

## D13 — Metrics

Display booked eligible nights / available rentable nights and excluded owner-use/maintenance nights. Separate forecast and realized. Prefer trailing-twelve-month NOI / acquisition-and-setup basis; incomplete history/basis yields unavailable, not silent annualization.

Remaining evidence or configuration:

- Approved-policy calculation fixtures and visible numerator/denominator/period/basis/freshness

## D14 — Cash and earned-revenue reporting

Primary first views are cash movement and outstanding obligations. Advance rent and refundable security deposits are separate liabilities. Recognize earned rent per completed local rental night independent of receipts, with audited corrections. Cash received is not NOI.

Remaining evidence or configuration:

- Booking/lease recognition schedules and cancellation/refund adjustment fixtures
- Lease contractual terms and actual reporting evidence

## D15 — Beta grants and later paid entitlements

Honor the owner-approved D07 beta/complimentary grant independently of purchases: beta needs no receipt or payment. For later paid access, use verified purchases and signed cached entitlements bounded by verified expiry and an explicitly approved revalidation interval. No blanket 30-plus-7-day extension; extra grace needs verified evidence. Pending/unverified purchases grant no paid capability. Read/export and existing data survive expiry/outage.

Remaining evidence or configuration:

- Later store sandbox restore/refund/revoke/pending/outage tests
- Signed expiry/revalidation/revocation details; beta notice/grant configuration

## D16 — Privacy and retention defaults

No raw audio after extraction/cancel, raw SMS retention off, no OTP collection or private data in agent prompts/logs. Optional delivered raw transport payload deletes after acknowledgement; undelivered queue capped at seven days with visible failure.

Remaining evidence or configuration:

- Normalized history/provenance retention, deletion exceptions, recovery disclosures and notices
- Owner/legal review before real-data pilot/public launch; no compliance certification

## D17 — Master authority and errata

Master v1.1 is current; its explicit sections 12-19 overrides prevail, with remaining content applying subject to them. The closing v1.0 reference is an approved editorial erratum documented separately. Preserve original DOCX/text/PNG/HTML/tokens.

Remaining evidence or configuration:

- Implement the authority overlay in future work; do not rewrite source assets

## Scope and authority

These approved policies supersede conflicting earlier proposed text for the stated decisions. They do not ratify every paragraph of the historical master or approve future screen designs. Original reference assets remain immutable. Implementation tasks need execution authorization and evidence; no gate is marked passed merely because its policy is approved. Routine implementation can be delegated through an explicit launch instruction; owner-only visual/policy/spend/release decisions remain distinct.
