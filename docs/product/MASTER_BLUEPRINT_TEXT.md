# Master blueprint v1.1 — text companion

Extracted paragraphs and table cells for agent context. The original DOCX remains authoritative; consult embedded figures and screen references separately. Resolve older paths using docs/README.md.

## Master product & implementation blueprint

Native-first  •  Local-first  •  Voice-first

Version 1.1 | Branding update — owner ratification of architecture pending | 11 December 2026

### Executive decision

Build a private, local-first financial and asset intelligence companion with optional rental CRM. SwiftUI and Jetpack Compose provide native interfaces; Kotlin Multiplatform (KMP) owns shared business rules. Core use is offline; automated WhatsApp ingestion and shared cloud services require connectivity.

### Product scope

Personal finance: accounts, expenses, income, transfers, scheduled payments, reminders and financial insights. Rental management: properties and units, reservations, leases, rent collection, operating costs, capital costs and investment performance. Both use one financial ledger and a common capture/review workflow. Optional Business module: prospect capture, contacts, opportunities, quotations, follow-ups and conversion to reservations. Sections 12–19 extend and clarify the earlier v0.2 contract.

### Design constraints

Core financial and rental workflows must work offline. No required account for single-device use. No cloud AI by default. Support Arabic/English, Egyptian Arabic speech, EGP and multiple currencies. Minimize typing and avoid silent financial misclassification.

### Document status

This is a proposed target architecture, not an audit of the existing sarfa-app repository. Technology selections and targets require proof-of-concept validation before implementation or migration approval. Sections 12–19 govern new scope, corrected commercial assumptions and any explicitly stated overrides; otherwise sections 01–11 remain binding after ratification.

## 01 / System architecture

Native applications own platform lifecycle, UI and permissions. The shared core owns authoritative financial rules. Infrastructure adapters implement interfaces; domain code never depends directly on operating system or cloud SDKs.

Layer | Responsibilities / technology
Presentation | SwiftUI / Jetpack Compose; voice capture, inbox, spaces, payments, rental calendar.
Platform adapters | Speech, OCR, SMS/Shortcuts, biometrics, notification scheduling, file access.
Shared application | KMP use cases, intent routing, drafts, review, reconciliation, query services.
Shared domain | Money, ledger, accounts, payment schedules, reservations, leases, financial metrics.
Persistence | Room KMP / SQLite; encrypted storage subject to driver validation; local outbox.
Optional remote | Authenticated sync, encrypted backup, booking connectors and opt-in AI.

### Dependency and data flow

Voice / SMS / receipt → native adapter → normalized capture envelope → parser or local model → validated draft → review or approved auto-record → atomic ledger transaction → local projections and reminders.

The assistant proposes typed commands; only deterministic application services may commit them. UI reads observable projections. Capture events have stable IDs and provenance. No model writes SQL or directly schedules external actions.

### Architecture alternatives

Pure Swift + Kotlin maximizes independence but duplicates domain logic. Flutter and MAUI accelerate shared UI but require native bridges for capture and emerging AI APIs. KMP with native UI is the preferred compromise; reuse proven existing C# components or fixtures where migration economics justify it.

## 02 / Native platform integration

Capability | iOS | Android
UI | SwiftUI | Jetpack Compose
Speech | Speech / SpeechAnalyzer when available | SpeechRecognizer on-device when available
Local LLM | Foundation Models on eligible devices | Gemini Nano / AICore on eligible devices
OCR | Vision | ML Kit; Arabic fallback to validate
SMS | User-configured Shortcuts + App Intents | Restricted SMS permission; Play approval
Reminders | UserNotifications | AlarmManager / WorkManager
Security | Keychain / LocalAuthentication | Keystore / BiometricPrompt
Widgets | WidgetKit / App Intents | Glance / app shortcuts

### Compatibility policy

Detect capabilities at runtime; do not assume OS version guarantees model availability, language coverage, or offline speech. Define minimum OS versions after device benchmarking. Unsupported devices retain keyboard, paste/share import and deterministic parsing. Never silently switch to cloud processing.

### SMS ingestion gates

iOS cannot read the general SMS inbox. Prototype user-created message automations passing selected content to an App Intent, including locked-device execution, failure recovery and setup UX. Android financial SMS access requires applicable permission and Play policy approval; offer share/paste or supported notification imports if unavailable. Do not request broad access merely for convenience.

Exclude OTPs and unrelated messages. Only process opted-in financial senders; sender identity is not proof of payment. Keep raw message retention short or disabled by default.

## 03 / On-device intelligence

### Capture and extraction pipeline

1. Capture audio only after explicit user activation. 2. Transcribe with a verified local speech engine; optionally download multilingual Whisper.cpp Base/Small. 3. Normalize Arabic digits, currencies, dates, number words and code-switching. 4. Parse known patterns and user aliases. 5. Escalate complex utterances to an available local LLM using a constrained schema. 6. Validate amounts, currencies, dates, ownership and ambiguity before recording.

### Typed intent contract

Intent | Required fields / rules
Record expense / income | Amount in minor units, currency, date; account or unresolved allocation, category, optional property.
Transfer | Source and destination accounts; explicit FX details if currencies differ.
Create booking | Unit, arrival and departure, rate or total, guest alias; availability check.
Schedule payment | Amount or unknown flag, currency, due date, recurrence, reminder offsets.
Allocate payment | Transaction ID, booking/lease obligation ID, amount; prevent over-allocation.

### Confidence and review

Use deterministic validation plus calibrated parser/model evidence, not self-reported LLM confidence alone. Auto-record only opted-in, validated low-risk templates. Ask a focused question for uncertain amounts, accounts, dates, or unit identity. Corrections update drafts; committed entries use auditable revisions or reversals.

### Bank parser registry

Versioned sender/template adapters normalize purchases, credits, refunds, withdrawals, transfers, fees and balance notifications. Fingerprint stable references where present; otherwise use account, amount, currency, date and merchant with bounded matching. Never merge ambiguous duplicates automatically.

## 04 / Financial and rental domain

Entity | Key invariants
FinancialSpace / Account | Separate personal and rental scope; currency and ownership explicit.
Journal / Posting | Balanced per currency or explicit FX clearing; atomic commit; immutable IDs.
CaptureEvent / Draft | Provenance, parser version, review state, idempotency key.
Property / Unit | Cost basis, optional valuation, aliases, availability and ownership.
Booking / Lease | Non-overlapping confirmed stays; date intervals [arrival, departure); status lifecycle.
Obligation / Allocation | Expected due amount separate from actual money movement; partial payments supported.
Maintenance / Capex | Operating cost vs capital improvement distinguished.
Reminder | Local due time, time zone, recurrence, platform notification ID.

### Accounting rules

Store money in integer minor units with currency metadata. Transfers do not create income or expenses. Refundable security deposits are liabilities, not rental revenue. Booking advances are tracked separately from earned revenue where accrual reporting is offered. Keep cash receipts and earned revenue distinct. Acquisition, principal repayment and capex are not ordinary operating expenses.

### Rental metrics

NOI = earned rental revenue minus operating expenses, excluding financing and capex. Net yield = annual NOI / acquisition and setup cost (or clearly labeled valuation basis). Occupancy = booked eligible nights / available rentable nights; define blocked and owner-use nights explicitly. ADR = room revenue / sold nights; RevPAR = room revenue / available nights. Cash flow deducts debt service and applicable capital outflows. Missing basis or denominator returns unavailable, not zero.

## 05 / Data, privacy and synchronization

### Local storage and resilience

Use SQLite transactions, foreign keys, indexes and versioned migrations. Keep attachments in protected local files with integrity hashes. Evaluate SQLCipher-compatible KMP drivers before selection. Store keys in platform secure storage; use OS data protection and avoid plaintext diagnostic dumps. Provide encrypted export/import with recovery instructions and test restore on a fresh device.

### Optional cloud

Reuse existing Auth0 only if cloud sign-in is required. A small .NET sync API on Azure Functions with storage and encrypted backups is a candidate, not a commitment. Use versioned change sets, durable outbox, idempotency and optimistic concurrency. Conflicting ledger edits and overlapping bookings require explicit resolution; never silently last-write-wins financial facts. Design deletion propagation and tombstones.

### Threat model and controls

Risk | Control
Lost device | Device protection, biometric app lock, secure keys, encrypted backup.
Sensitive capture | Opt-in sources; no OTP collection; redact logs; bounded audio/SMS retention.
AI hallucination | Schema validation, no direct writes, confirmation for ambiguous commands.
Tampered import | Treat content as untrusted data; validate source and fields; no embedded instruction execution.
Sync leakage | TLS, least privilege, tenant isolation, encryption; document key recovery and access model.
Duplicate or lost events | Atomic writes, replay-safe IDs, reconciliation and recoverable outbox.

Local notifications should hide amounts and guest names on lock screens by default. Define export, deletion, consent and retention policies before public release.

## 06 / Delivery plan and quality gates

Increment | Deliverables and exit criteria
0 — Feasibility | Benchmark Egyptian Arabic and mixed speech on real devices; prove iOS message flow; assess Android SMS policy; validate encrypted database driver.
1 — Foundation | Native shells, local database, accounts/spaces, ledger, migrations, encrypted export/restore; offline tests pass.
2 — Capture | Voice and SMS parsers, review inbox, corrections, deduplication, reminders; fixture accuracy and idempotency gates pass.
3 — Rentals | Properties, bookings, leases, deposits, allocations, calendar, returns; overlap and accounting tests pass.
4 — Optional cloud | Sync, recovery and opt-in connectors; conflict, isolation and backup tests pass.

### Proposed measurable acceptance criteria

Core workflows function in airplane mode after setup. Target ≥90% keyboard-free routine entries in a representative usability study. Target median ≤5 seconds for common voice entry on benchmark devices, measured separately from model download. Target ≥99% exact amount/currency extraction on a held-out supported SMS template corpus; any ambiguous record is reviewable. Zero known duplicate postings in replay tests and zero overlapping confirmed reservations in concurrency tests.

### Testing and release

Kotlin Test for domain and property-based money tests; shared golden fixtures for parsing; XCTest/XCUITest and Compose UI tests; physical device tests for background notifications, locked-device automations, reboot, permissions and Arabic RTL. GitHub Actions for shared and Android builds; macOS/Xcode runner for iOS signing and testing. No sensitive data in CI fixtures.

## 07 / Decisions, costs and references

### Architecture decision register

Decision | Status
Native UI + KMP shared core | Proposed; repository reuse assessment required.
Local-first storage, optional sync | Proposed baseline.
Rule-first extraction, local AI fallback | Proposed; language and device benchmarks required.
No mandatory cloud identity or inference | Proposed baseline.
Rental module shares ledger | Proposed; validate accounting model.
SMS and encryption implementation | Open pending policy / platform proof of concept.

### Cost and operations

Single-device core has no required ZeeFlow server or inference charges. Store memberships, development hardware, CI, support and optional downloads still incur costs. The existing beta ceiling of USD 100/month is a planning constraint, not a cost estimate. Set budgets and alerts before enabling cloud sync or inference; measure storage, requests, tokens and active users before publishing forecasts.

### Primary documentation for implementation validation

Kotlin Multiplatform: https://kotlinlang.org/docs/multiplatform.html

Room KMP: https://developer.android.com/kotlin/multiplatform/room

Apple Speech: https://developer.apple.com/documentation/speech

Apple App Intents: https://developer.apple.com/documentation/appintents

Apple Foundation Models: https://developer.apple.com/documentation/foundationmodels

Android speech: https://developer.android.com/reference/android/speech/SpeechRecognizer

Google Play SMS policy: https://support.google.com/googleplay/android-developer/answer/10208820

Whisper.cpp: https://github.com/ggml-org/whisper.cpp

Reference links are implementation starting points; current API eligibility, exact OS requirements and store approval must be verified during increment 0.

08 / Implementation control contract

Status: PROPOSED — owner approval required. The following requirements are mandatory after approval. They supersede conflicting informal UI suggestions; no implementation or rewrite is authorized by this document alone.

### Agent execution rules

Before editing: read architecture, this contract, tokens.json and relevant reference screen. Map each requirement to files and tests. Inspect existing repository and propose reuse; never replace working code blindly.

Implement only approved scope. No invented navigation, design tokens, gradients, icons, cards, labels, sample data, default accounts, business logic, cloud services or dependencies. No creative reinterpretation. Platform-required changes must have a documented exception and owner approval. Never silently use placeholder functionality in production.

All changes to tokens, layout, component order, copy, navigation or financial semantics require a change request containing reason, before/after images, accessibility and risk, affected tests, and explicit owner decision. Keep prior baseline immutable. Agent cannot approve its own change or update golden images to make failures disappear.

Use native SwiftUI and Compose; shared KMP logic. Local-first, no mandatory login or cloud AI. Runtime capabilities and permissions must be detected. Do not claim unsupported SMS/speech features. Never fabricate transactions, bookings or metrics.

At each increment produce traceability matrix (requirement → implementation → test → evidence), screenshot pairs, visual diff, accessibility results, physical-device evidence when relevant, known defects, and independent review. Stop at gate until owner approval. No commits/push/deploy unless separately authorized.

### Visual and interaction invariants

390×844 logical reference viewport, 20 side inset, 12 vertical component gap, 16 card inset/radius (reference compact rows use 12 vertical / 14 horizontal), 24 hero radius, 48 minimum actionable hit area, 52 primary action height, 76 navigation including reference bottom inset. Adapt safe areas to OS; keep relative order and spacing. All colors from tokens.json. No extra shadows except reference microphone halo; no uncontrolled gradients except listening orb.

Production fonts Manrope and IBM Plex Sans Arabic; reference uses Inter/Noto Sans Arabic fallback because target font files were not installed. Before freezing goldens install properly licensed target fonts and obtain owner approval of resulting glyph/layout differences. Do not ship font substitutions silently. Type scale 12/14/18/24/32 (amount reference 30 on compact screens); tabular numerals, no truncation of money. Use native accessible icon equivalents; reference Unicode symbols are placeholders, not production icon assets. Freeze exact native icon mapping before gate.

Navigation: Home, Activity, Speak, Payments, Insights. Speak central global action; space switch in Home header. Activity includes ledger and Smart inbox; rental via Spaces, not permanent extra tab. Modal flows retain context, support cancel/back, and return to origin. Voice first, keyboard optional. No forced form on capture success.

Layouts below are default light English fixtures; Arabic RTL mirrors reading order and directional controls, preserves amount direction, supports mixed text. Dark mode (beyond listening) requires separate approved references before release; do not auto-invert. Native safe-area/status differences are masked for screenshot comparison, not content. Scroll content when needed; bottom nav fixed. Primary action must remain reachable; accessible text scaling up to 200% without loss.

States: loading (no fake balances), empty (clear action), permission denied (settings or manual alternative), offline (local capabilities only), error (retry, preserve draft), conflict (show choice), success (receipt and undo when allowed), destructive action (confirm). Do not invent empty-state features. All unsupported routes disabled or omitted until approved.

### Visual acceptance

Capture native screenshots at 390×844 logical points, 360×800 and 430×932, both platforms, English and Arabic, light mode; verify dark listening. Freeze clock 9:41, fixture locale/time zone Africa/Cairo, date 2026-12-10, stable fixture IDs. Compare same device/OS/version; use canonical PNGs as target, then owner-approved platform goldens. Mask only OS status bar and explicitly approved dynamic regions. Geometry tolerances: ±2 logical px for fixed components, ±4 for text baselines after font approval; token values exact. Target ≥98% pixels within RGB channel delta 12 against platform golden, excluding approved masks; any semantic mismatch, missing action, clipping, overflow, wrong amount or hierarchy fails regardless of score. No blanket masks. Independent human review of screenshot pairs required; automated similarity does not replace visual judgment.

Require 100% approved P0 routes/state tests pass; zero critical/high defects; no unapproved diffs. Verify VoiceOver/TalkBack, focus order, 48dp targets, AA contrast, 200% text size, keyboard fallback, RTL, offline, cancellation, retry, idempotency and no duplicate financial entries. Record device models, OS, build hash, test commands and results. UI gate remains blocked without approved reference and native evidence.

09 / Locked visual baseline

Reference: 390 × 844 logical pixels. The companion package contains the canonical HTML, PNG screenshots and machine-readable tokens. Reference screens are original static mockups, not screenshots from a working app. English reference uses fallback fonts; exact production fonts and native icon assets must be approved before golden freeze.

### Design tokens

Token | Value
background | #F7F8F4
forest | #102B25
mint | #BCE9CF
ink | #17201C
muted | #52705E
subtle | #728078
surface | #FFFFFF
soft | #DCEFE1
warning | #F8EDD9
warningText | #805D2B
line | #E4EAE3
error | #BA5555

Spacing: 4/8/12/16/20/24/32/40/48; screen inset 20; card radius 16; hero 24; action radius 12; minimum actionable area 48; primary button height 52; nav 76. All dimensions are logical units.

## 10 / Screen reference library

S01 / Home; ; Default landing. Balance hero, prominent voice orb, attention, recent activity, fixed navigation. Space switcher in header; all money in selected space. Tap voice opens S02; attention opens S04 or S06. No extra cards above voice. | S02 / Voice capture; ; Full-screen dark surface. Explicit microphone permission; show listening, interrupted, processing, no speech, denied, offline unavailable and cancel states. Stop → typed draft S03. Cancel discards audio. No background microphone.

## Screen reference library / continued

S03 / Review capture; ; Select/deselect each draft; account choice for unspecified items only. Assign later uses explicit unassigned account, not invented cash. Confirm atomic and idempotent; verbal correction changes draft only. Failed commit preserves draft. No duplicate writes. | S04 / Smart inbox; ; Review only uncertainty; auto-recorded separate. Transfer choice must resolve both accounts or create unresolved transfer. Merge preserves provenance and only one ledger effect. Never auto-match amount alone. Empty/error/permission states mandatory.

## Screen reference library / continued

S05 / Payment draft; ; Parse due date, recurrence, amount and lead time; missing fields prompt focused clarification. Confirm creates schedule, not expense. Notification permission denial shows persistent settings action. No external payment execution. | S06 / Payments; ; Chronological upcoming obligations. Tap item opens payment detail. Mark paid must link or create exactly one transaction. Overdue is labeled, not color-only. Schedule via global voice. Calendar available as secondary view.

## Screen reference library / continued

S07 / Your spaces; ; Space switcher available from home header. Personal default; rental opens S08. Business is illustrative extension, not MVP; hide unless enabled. Consolidation excludes internal transfers; currency conversions require explicit rates. | S08 / Rental portfolio; ; Rental space dashboard. NOI and cash flow distinguished. Yield basis and occupancy denominator shown on metric detail. Tap property opens S09. All counts use fixture data until live domain connected; never render fabricated numbers.

## Screen reference library / continued

S09 / Property detail; ; Property image is a placeholder; use actual owner image or neutral illustration, never stock identity. Preserve KPI grid and six actions. Bookings opens S11; return values calculated deterministically; capex and security deposits separate. | S10 / Booking draft; ; Validate dates, overlap, currency and guest. Deposit is declared until matched/confirmed; no double booking; 5 nights × 3,500 = 17,500; remaining 12,500. Confirm atomically creates booking and collection obligation, not a duplicate cash entry.

## Screen reference library / continued

S11 / Reservations; ; Timeline horizontally scrolls with sticky unit labels. Check-out exclusive; availability conflict tested on same-day turnover. Text labels supplement color. Month navigation, list accessibility alternative, no platform sync claim unless validated. | S12 / Payment match; ; Match existing imported credit to booking allocation; ambiguous matches never auto-commit. Deposit already declared on S10 must reconcile not add another receipt. Confirm requires amount/currency/account consistency; undo audited.

## Screen reference library / continued

S13 / Ask ZeeFlow; ; Read-only by default. Financial facts from deterministic queries with scope/time/basis. Unsupported offline questions show honest fallback. Commands that mutate route to typed confirmation. No fabricated analysis. | 

11 / Approval and evidence gates

Activity ledger, insights, accounts, settings, onboarding, notification permission setup, receipt scanning, manual entry, payment detail, lease detail, maintenance and returns require individual approved references before implementation. Do not infer their final UI from adjacent screens. Core domain and technical proof-of-concept may proceed only when separately approved. P1/P2 features stay out of P0 unless owner changes scope.

### Mandatory evidence checklist

Owner approves baseline and scope

Existing repo audit and migration/reuse decision

Target fonts and native icons approved

Egyptian Arabic speech benchmark; iOS message automation physical test; Android SMS policy/permissions decision

Native screenshots and visual diffs for each screen/state

Domain invariants, offline, accessibility, privacy and regression tests pass

Independent reviewer signs gate; owner approves deviations/release

Unresolved: repository audit, target font licensing and exact icon mapping, remaining route/state references, native screenshot benchmarks, SMS store approval, and physical device testing. No claim of completed implementation or passed product tests.

## 12 / Product strategy & scope

Positioning: Your money. Your assets. One intelligent companion. Egypt-first, bilingual, native-first, local-first and voice-first. Primary commercial wedge: individual rental owners managing 1–20 units and direct WhatsApp inquiries. Personal finance is a useful standalone product, not a prerequisite for customer acquisition.

ID / module | Required capabilities | Explicit exclusions at launch
PERS / Personal | Accounts, ledger, income/expenses/transfers, speech and SMS capture, reminders, review inbox, basic insights. | Bank payment initiation, investment advice, mandatory cloud AI.
PROP / Property | Properties/units, bookings/leases, rent collection, maintenance, capex, NOI/yield, availability. | Channel manager, public booking marketplace, dynamic pricing.
CRM / Business | Contacts, inquiries, opportunity pipeline, quotations, follow-ups, booking conversion, authorized WhatsApp ingestion. | Autonomous negotiation, bulk marketing, personal WhatsApp scraping.
CORE / Shared | Capture provenance, typed commands, validation, deduplication, notifications, privacy, entitlement policies. | Separate ledgers per module; cloud-only core.

### End-to-end product workflow

WhatsApp inquiry → extracted prospect → owner-qualified opportunity → availability check → approved quotation → reservation → deposit/balance collection → reconciled bank SMS → completed stay → property-level return. A single contact, booking and financial event must be reused rather than re-entered.

### Success measures

Pilot with founder’s own units using synthetic data first, then consented real use. Recruit 10–20 owners; measure activation, weekly use, keyboard-free capture, correction rate, inquiry-to-booking conversion, paid conversion and retention. No market fit or revenue claim before evidence. Interview at least 10 owners before pricing freeze.

### Scope authority

Owner approves each increment, scope and UI baseline. Future freelancer, fleet and commerce verticals are out of scope. Do not implement an extension simply because the data model could support it.

## 13 / CRM & WhatsApp integration

Requirement | Normative behavior
CRM-01 Capture | Share selected WhatsApp text into ZeeFlow first; paste fallback. Create draft, preserve source and time; never read personal chat database.
CRM-02 Identity | Normalize phone and channel identifiers; match within authorized workspace only. Ambiguous matches require review.
CRM-03 Pipeline | New → Qualified → Quoted → Awaiting deposit → Won/booking; Lost and Cancelled are explicit terminal states with reason.
CRM-04 Quotation | Deterministic rate × nights + fees; show currency, dates, expiry and deposit. Validate availability before approval; no automatic send.
CRM-05 Conversion | Atomic opportunity-to-booking command; enforce unit/date overlap checks; one accepted opportunity cannot create duplicate bookings.
CRM-06 Collection | Link actual ledger transaction through payment allocation; incoming message or customer claim is not proof of settlement.
CRM-07 Follow-up | Local reminder; open WhatsApp or share approved reply; no unsolicited sending.
CRM-08 Automation | Official Meta Cloud API / eligible coexistence only after onboarding and policy verification; opt-in per business number.

### Cloud boundary and delivery

Meta webhook → HTTPS Azure Function → signature verification and tenant routing → durable encrypted message store/queue → authenticated device pull → local parser → review/commit → acknowledgement. Deduplicate provider message IDs; retry idempotently; dead-letter failed deliveries. APNs/FCM signal availability, not guaranteed execution. No full chat history guarantee. For media, fetch only authorized relevant items under bounded retention.

Validate Egyptian number eligibility, coexistence, app review, access tokens, template rules, pricing and customer consent before activation. Use least-privilege access, secret rotation, tenant isolation, deletion and retention controls. Default proposal: pending messages expire after seven days with explicit delivery-failure visibility; confirm retention and legal basis before pilot. Official reference: https://developers.facebook.com/docs/whatsapp/cloud-api/

## 14 / Domain integrity & privacy

Aggregate | Invariant / contract
Contact / Conversation / Message | Contact has many conversations and opportunities; message identity unique by workspace + channel + external ID. Customer text is untrusted data, never an agent instruction.
Lead / Opportunity / Quote | Requirements carry provenance and missing fields; quote versions immutable after sending. Currency and dates must be explicit; no inferred year without confirmation.
Property / Unit / Booking / Lease | Bookings use local check-in/out dates and half-open intervals; active holds expire; no overlapping confirmed reservations. Lease schedules and stay revenue remain distinct.
Ledger / PaymentAllocation | Balanced, append-only postings per currency; reversals rather than destructive edits; atomic idempotency keys. Sum allocations cannot exceed settled amount; partial payments and refunds supported.
Reminder / FollowUp | Stable schedule identifiers; timezone and recurrence stored explicitly; reschedule on edits, cancellation and relevant device changes.
Entitlement / Workspace | Scope all reads/writes by workspace; enforce capability and quotas at command gateway, not just UI. Expiry never deletes customer data.

### Financial correctness

AI produces typed drafts, not database writes. Use deterministic money arithmetic, verified exchange rate with timestamp where needed, and separate cash receipts, earned revenue, refundable deposits, operating expenses, financing and capital costs. Avoid double-counting matched voice/SMS/CRM events. NOI and yield definitions in section 04 remain authoritative. Safe-to-spend is an estimate based on recorded funds and obligations; show freshness and scope.

### Threat model expansion

Guard against prompt injection in messages, spoofed senders, replayed webhooks, cross-tenant access, lost device, insecure backups and exposed guest information. No real financial or guest data in AI coding prompts or CI fixtures. Encrypt storage and transport; minimize permissions; redact logs; provide deletion/export and restore testing. Require owner-approved privacy and legal review before public launch; no claim of regulatory compliance yet.

## 15 / UI extension & anti-drift controls

Existing S01–S13 layouts and tokens remain unchanged; S01 and S13 receive the approved branding-only update. Proposed new screens below are route contracts only, not frozen visual designs. Do not implement production UI until owner-approved screen mockups and state variants exist. This explicitly extends section 11; no unapproved redesign of existing routes.

ID | Screen and fixed content order | Required actions / states
S14 | CRM dashboard: header, pipeline value, stage counts, attention list. | Open prospect; empty/offline/error.
S15 | Prospect review: source, contact, dates, guests, budget, missing fields. | Confirm/edit/dismiss; duplicate and uncertain year.
S16 | Opportunity detail: contact, stage, requirements, quote history, follow-up. | Advance/lost; owner approval.
S17 | Quotation review: unit, availability, rates, fees, total, deposit, reply draft. | Approve/share; unavailable, expired, conflict.
S18 | Follow-up queue: due/overdue, contact, context, action. | Complete/snooze/open conversation.
S19 | WhatsApp setup: consent, account eligibility, connection status, test. | Connect/disconnect; denied, retry, expired token.
S20 | Subscription: plan cards, limits, price, trial terms, restore. | Purchase/cancel/restore; pending/expired.
S21 | Entitlement and settings: modules, storage, export, privacy. | Manage plans; read/export after expiry.

### Navigation and visual gate

Keep Home, Activity, Speak, Payments, Insights. CRM appears inside enabled Business space; no extra global tab. Global Speak dispatches typed intents within selected context. Tokens: #102B25, #BCE9CF, #F7F8F4; Manrope and IBM Plex Sans Arabic; 20 inset, 16 card radius, 24 hero radius, 48 hit target, 52 primary action. Separate approved iOS/Android goldens after font/icon validation. Target ≥98% similarity on comparable masked reference captures; define metric (SSIM ≥0.98) and mask only OS chrome. ±2 logical units at reference viewport; accessibility/reflow overrides require documented approval. No baseline edits to hide failures.

## 16 / Commercial model & entitlements

Proposed Egypt launch prices, subject to interviews and store price-point validation. Annual discount hypothesis: pay eight monthly fees for twelve months; 14-day trial subject to platform eligibility. All prices EGP; no live pricing claims.

Capability | Free | Personal Plus | Property Pro | Business
Monthly / annual | 0 / 0 | 149 / 1,192 | 399 / 3,192 | 799 / 6,392
Manual ledger / export | Yes | Yes | Yes | Yes
Voice captures | 30/mo | Unlimited local | Unlimited local | Unlimited local
Accounts / reminders | 2 / 5 | Unlimited | Unlimited | Unlimited
SMS, multicurrency, OCR | No | Yes* | Yes* | Yes*
Cloud backup | No | Optional | Optional | Optional
Rental units | 0 | 0 | 5 | 20
Bookings, returns, leases | No | No | Yes | Yes
Basic CRM / share import | No | No | Yes | Yes
Official WhatsApp automation | No | No | No | Yes*
Pipeline / quotations | No | No | Basic records | Full
Team / cross-device sync | No | No | No | 3 seats*

*Capability dependent, not a promise before feasibility. Free one-unit trial is an experiment, not approved scope. Additional unit EGP 49, seat 99, number 149 per month are hypotheses; external messaging and cloud AI must have explicit allowances or usage pricing. Do not offer unlimited paid external services.

### Billing architecture

StoreKit 2 and Google Play Billing; server verifies purchases and renewals, maps store SKU to signed entitlement; local cache supports offline operation with proposed 30-day verification window and 7-day grace, subject to policy review. Restore purchases, refunds, expiry and quota changes tested. Existing records remain readable/exportable; no deletion or forced downgrade of data. Gate new premium commands only. Never rely on UI-only paywalls. Team synchronization requires authenticated tenant isolation and conflict resolution; defer until tested.

## 17 / Founder economics & scenarios

Founder builds with AI, owns Mac/iPhone/Android, and has available time. Existing Claude subscription stated as $400; monthly cadence assumed for model only. One Copilot subscription; $10/month assumed, not confirmed. No hardware purchase, employees or external funding assumed. Founder labor is not free economically.

Initial incremental cash allowance | USD
Apple developer membership (annual) | 99
Google Play registration | 25
Development cloud allowance | 30
Security review allowance | 200
Legal/privacy allowance | 150
Contingency | 150
Total | 654

Planning estimates, not quotes or accounting capitalization decisions. Annual memberships and cloud allowance are counted here as initial cash; exclude duplicates when calculating total cash spend. External review allowances may prove insufficient.

Monthly operating model | Development | Beta | Commercial
Incremental recurring costs, incl. annualized membership | $10 | $40 | $210
AI allocation: illustrative 85% × $410 | $348.50 | $348.50 | $348.50
Total allocated cost | $358.50 | $388.50 | $558.50

85% is a scenario assumption, not a confirmed founder allocation. Commercial $210 includes $100 marketing; no salaries, taxes, payment commissions or usage-dependent WhatsApp charges. Existing AI subscriptions are excluded from incremental cash but allocated for economic evaluation. Beta infrastructure ceiling remains $100/month excluding existing AI tools.

Commercial scenario (monthly plans) | Gross MRR | Surplus after 15% fee and $558.50
100 Personal / 50 Property / 20 Business | EGP 50,830 / $1,016.60 | $305.61
300 Personal / 150 Property / 50 Business | EGP 144,500 / $2,890 | $1,898.00
Break-even, single segment | 221 Personal / 83 Property / 42 Business | Approximate threshold

FX assumption 50 EGP/USD, not live rate. Monthly surplus excludes taxes, churn, variable services and founder time. 15% store fee is illustrative. Annual discounts reduce recognized MRR. No revenue forecast without acquisition/retention evidence. Example founder opportunity cost: 600 hours × $40 = $24,000. Set budget alerts and review actual costs monthly.

## 18 / Delivery authorization & feasibility gates

Founder-led AI-assisted plan: 20-week aggressive target at 30–40 hours/week (600–800 hours), safer allowance 6–8 months. Actual weekly availability not specified. External approvals and remediation may extend duration. No implementation or repository rewrite authorized by this document.

Gate / target | Scope | Required evidence
G0 / weeks 1–2 | Repo audit and feasibility | Reuse decision; 500 representative Arabic/mixed commands; 100 synthetic iOS SMS events; Android permission pathway; WhatsApp eligibility; native UI prototype.
G1 / weeks 3–5 | Shared platform | Balanced ledger invariants, encryption/restore, migrations, offline and dedup fixtures; approved native goldens.
G2 / weeks 6–9 | Personal MVP | Voice/SMS/fallback, reminders, S01–S06, device evidence and accessibility.
G3 / weeks 10–13 | Property MVP | Booking overlap, rent allocations, ROI fixtures, S07–S12; founder pilot.
G4 / weeks 14–17 | CRM MVP | Share import before webhooks; S14–S19 approvals; quote and booking conversion; consent and retry tests.
G5 / weeks 18–20 | Commercial readiness | S20–S21, store entitlement sandbox, privacy/security review, backup/restore, support, launch authorization.

### Acceptance criteria / overrides

Amount/currency exact match ≥99% on held-out supported SMS/voice corpus; report coverage and abstentions separately; structured fields ≥95%; voice p95 post-speech ≤3 seconds on reference devices, median end-to-end target ≤5 seconds. 100% controlled dedup/ledger/overlap tests; zero critical/high defects; core finance/rentals work in airplane mode after setup. CRM manual capture works offline; remote ingestion, teams, billing verification and sync do not. No unqualified zero-typing or automatic SMS promises.

If local speech fails, use optional offline model or keyboard/share fallback; if platform permissions fail, defer unattended capture. If WhatsApp approval fails, ship manual capture only and revise advertised tier. Never silently substitute cloud AI or weaken financial gates.

## 19 / Agent governance & decision register

This consolidated version is proposed, not ratified. Owner is sole change authority. AI orchestrator assigns small increments to architecture, KMP, iOS, Android, NLP, backend, QA and security roles. Separate reviewing context/tool from implementer. Human owner verifies evidence; AI review alone is insufficient.

Decision | Status / evidence required
D01 Native KMP + SwiftUI/Compose | Proposed; repo audit and migration/reuse assessment.
D02 Local DB encryption | Proposed; SQLCipher driver compatibility and restore proof.
D03 Native speech / Whisper fallback | Benchmark Egyptian Arabic, code-switching, low-end devices.
D04 SMS capture | iOS locked-device automation and Android approval unresolved.
D05 WhatsApp transport | Official business eligibility, pricing and privacy pending.
D06 UI baseline | S01–S13 preserved; fonts/icons and native goldens pending; S14–S21 and missing states unapproved.
D07 Commercial tiers | Price/limits/trial/entitlement grace hypotheses; market and store validation.
D08 Cloud sync and team | Optional and gated; conflicts, isolation and recovery proof.
D09 Budget | Owner approves cap, allocation and actual recurring cost; no paid resource creation without authorization.

### Mandatory agent handoff

Before coding: read master, AGENTS.md, tokens, relevant reference and approved ADRs; produce requirement-to-file/test mapping, reuse plan and blockers. During coding: implement only approved scope; no unrelated edits; fixtures synthetic. After coding: actual commands, results, screenshots, diff, accessibility and device evidence, risks, independent review and owner sign-off. Never alter expected results to hide defects. No commits, pushes, deployments, purchases or production data use without separate authorization.

Companion package contains the preserved v1 design gallery and 13 PNGs, legacy v0.2 contract for traceability, master document, updated agent overlay and manifest. In conflicts, master v1.0 explicit overrides prevail; otherwise existing visual contract remains in force. All artifacts remain proposed pending owner ratification.

