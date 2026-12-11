# Screen and interaction specifications

Status: proposed behavioral supplement. Existing S01–S13 PNGs, HTML, tokens and logos are preserved. No approved new visual design is claimed. Missing route/state designs block the affected production UI, including first-run/manual fallback routes. Source: UI contract plus master sections 08–11 and 15.

## State and interaction rules

BR-19: every screen identifies workspace/space and currency where relevant. Back/cancel restores origin and draft without posting. Confirm disables while pending and reuses the same command ID after timeout. Show field-specific errors near fields and in an accessible summary. Screen readers announce state changes; logical focus returns to triggering control after modal close. RTL mirrors directional navigation and order while isolating numbers/currencies; 200% text reflows without truncating money. Charts and calendar have text/list alternatives. Never infer success from a notification, animation or model response.

Loading shows no fabricated balances. Empty provides the already supported primary action. Offline distinguishes available local actions from unavailable remote ones. Denied permissions provide manual fallback and settings action. Validation preserves inputs; storage retry preserves draft; conflict shows authoritative revision and options to refresh/review. Success shows reference, scope and reversal availability. Destructive confirmation names affected records and leaves history intact. All state variants require native baseline approval before production.

| Route | Entry and primary behavior | Required exceptional states / exit |
|---|---|---|
| S01 Home | Local workspace; switch S07; voice S02; inbox S04; due S06 | No accounts, stale projection, local loading; create-account route pending |
| S02 Capture | Explicit microphone; stop to draft S03 | Denied/unavailable, interruption, no speech, parsing error; cancel erases transient audio |
| S03 Review | Select batch; focused missing fields; explicit unassigned bucket | Currency/account conflict, partial validation; atomic confirmation receipt then origin |
| S04 Inbox | Resolve unknowns, duplicate candidates and transfer pairs | Two posted duplicates require reversal review; dismiss preserves provenance |
| S05 Schedule | Amount/date/recurrence/lead-time review | Unknown amount, invalid recurrence, notification denial; no expense on confirm |
| S06 Payments | Due/partial/overdue; open detail | Paid replay, cancelled schedule, missed notification; mark paid links one settlement |
| S07 Spaces | Switch context only; enabled modules | No currency consolidation without rates; disabled Business shown only after approved design |
| S08 Portfolio | Calculated scoped metrics; property S09 | No properties, missing basis/denominator; unavailable metrics labeled |
| S09 Property | Six preserved actions; booking S11 | Documents/guests/maintenance/returns destinations need own designs; no dead buttons |
| S10 Booking draft | Validate unit, guest, dates, price and deposit declaration | Availability race, uncertain year, quote expiry; confirm obligations only |
| S11 Reservations | Half-open stays; sticky units; accessible list | Holds/blocks/empty/error; adjacent turnover allowed subject D12 |
| S12 Match | Existing receipt → obligation allocation | Ambiguous identity, over-allocation, reversed receipt; never second receipt |
| S13 Ask | Deterministic scoped/time-based queries | Unknown basis/data freshness; mutation opens typed review, never direct execution |
| S14 CRM dashboard | Enabled Business space → pipeline/list | Empty, offline remote stale, entitlement disabled; no extra global tab |
| S15 Prospect | Shared text → source/contact/requirements review | Duplicate phone, missing country/year, malicious text; confirm one reviewed draft |
| S16 Opportunity | Contact/stage/requirements/quotes/follow-up | Invalid transition, lost reason, stale version; preserve linked booking |
| S17 Quote | Unit/availability/rates/fees/total/deposit/reply | Expired/conflicting quote, unavailable unit; approve then explicit owner share |
| S18 Follow-up | Due queue, context, complete/snooze/open | Permission denied, removed contact, duplicate completion; no autonomous send |
| S19 WhatsApp setup | Explicit consent/eligibility/test/status | Unavailable eligibility, token expiry, disconnect, deletion; manual share remains |
| S20 Subscription | Store-sourced price/terms/restore | Pending/cancelled/revoked/offline; no unverified purchase grant |
| S21 Settings | Modules, privacy, storage, export/entitlements | Expiry preserves read/export; key-loss recovery and deletion confirmation |

## Missing design briefs

| Proposed route ID | Fixed information order and actions | Approval dependency |
|---|---|---|
| X01 Onboarding | Language, local/privacy explanation, workspace, account, opening balance; skip optional permissions | Copy, RTL and no-account states |
| X02 Accounts | Space/currency, accounts/balances, create/archive, reconcile unassigned | No guessed cash; archive balance guard |
| X03 Activity/detail | Filters, journal list, provenance, postings, correction/reversal action | Currency separation and immutable history |
| X04 Manual capture | Type, amount/currency, account, date, category, property, review | Keyboard locale, Arabic numerals, missing account |
| X05 Payment detail | Obligation, due/paid/outstanding, allocations, mark-paid existing/new | No duplicate settlement; cancellation/reversal |
| X06 Lease | Unit/contact, term, rent/recurrence, dues, renew/end | Partial rent and future-only edits |
| X07 Maintenance/capex | Property/unit, classification, amount/date, receipt, review | Classification and metric consequences |
| X08 Insights/returns | Scope/period/basis, source totals, metric detail, missing data | Approved D13/D14 definitions |
| X09 Import/restore | File/source, consent, validation summary, duplicate/conflict review, confirm | Wrong key/schema/corruption; staged atomic restore |
| X10 Privacy/permissions | Source consent, retention, lock screen, revoke/delete/export | D16 and platform permission proof |

These are wireframe-level content/behavior briefs, not replacements for approved screen images. No new tokens, fonts, icon map or visual assets are generated. Approved D06 resolves the metric: >=98% unmasked pixels within RGB channel delta 12; SSIM diagnostic only. Individual fonts/icons/masks/state designs/platform goldens are still separately approvable. An approved visual CR must include before/after images, accessibility impact and native goldens. Native screenshots/device evidence remain unavailable because no application is built.

## Approved beta presentation overlay

For S20/S21 and all module navigation, show the free full-access beta across implemented features, no payment requirement and no fixed expiry initially. Respect device capabilities honestly. Price/plan cards are future paid-plan research, not an active beta paywall. Include beta notice, later restriction, complimentary grant, expired paid purchase, restore and offline states without conflating grant sources. Preserve data and manual finance/read/export. Minimum presentation targets are iOS 18 and Android 14. D01–D17 policies are approved; missing individual route/state/native golden evidence is not.
