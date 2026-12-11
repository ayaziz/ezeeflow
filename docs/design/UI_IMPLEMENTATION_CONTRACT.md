# ZeeFlow — normative implementation contract v1.0 (proposed, approval required)

MUST / MUST NOT are mandatory after owner approval. This contract supersedes conflicting UI suggestions in architecture v0.1. Reference HTML, PNGs, tokens and screen contracts form one baseline. If they disagree, stop and raise a discrepancy; never silently choose. No implementation, rewrite, production release or spend is authorized by this proposal.

## Agent execution rules
- Before editing: read architecture, this contract, tokens.json and relevant reference screen. Map each requirement to files and tests. Inspect existing repository and propose reuse; never replace working code blindly.
- Implement only approved scope. No invented navigation, design tokens, gradients, icons, cards, labels, sample data, default accounts, business logic, cloud services or dependencies. No creative reinterpretation. Platform-required changes must have a documented exception and owner approval. Never silently use placeholder functionality in production.
- All changes to tokens, layout, component order, copy, navigation or financial semantics require a change request containing reason, before/after images, accessibility and risk, affected tests, and explicit owner decision. Keep prior baseline immutable. Agent cannot approve its own change or update golden images to make failures disappear.
- Use native SwiftUI and Compose; shared KMP logic. Local-first, no mandatory login or cloud AI. Runtime capabilities and permissions must be detected. Do not claim unsupported SMS/speech features. Never fabricate transactions, bookings or metrics.
- At each increment produce traceability matrix (requirement → implementation → test → evidence), screenshot pairs, visual diff, accessibility results, physical-device evidence when relevant, known defects, and independent review. Stop at gate until owner approval. No commits/push/deploy unless separately authorized.

## Visual and interaction invariants
- 390×844 logical reference viewport, 20 side inset, 12 vertical component gap, 16 card inset/radius (reference compact rows use 12 vertical / 14 horizontal), 24 hero radius, 48 minimum actionable hit area, 52 primary action height, 76 navigation including reference bottom inset. Adapt safe areas to OS; keep relative order and spacing. All colors from tokens.json. No extra shadows except reference microphone halo; no uncontrolled gradients except listening orb.
- Production fonts Manrope and IBM Plex Sans Arabic; reference uses Inter/Noto Sans Arabic fallback because target font files were not installed. Before freezing goldens install properly licensed target fonts and obtain owner approval of resulting glyph/layout differences. Do not ship font substitutions silently. Type scale 12/14/18/24/32 (amount reference 30 on compact screens); tabular numerals, no truncation of money. Use native accessible icon equivalents; reference Unicode symbols are placeholders, not production icon assets. Freeze exact native icon mapping before gate.
- Navigation: Home, Activity, Speak, Payments, Insights. Speak central global action; space switch in Home header. Activity includes ledger and Smart inbox; rental via Spaces, not permanent extra tab. Modal flows retain context, support cancel/back, and return to origin. Voice first, keyboard optional. No forced form on capture success.
- Layouts below are default light English fixtures; Arabic RTL mirrors reading order and directional controls, preserves amount direction, supports mixed text. Dark mode (beyond listening) requires separate approved references before release; do not auto-invert. Native safe-area/status differences are masked for screenshot comparison, not content. Scroll content when needed; bottom nav fixed. Primary action must remain reachable; accessible text scaling up to 200% without loss.
- States: loading (no fake balances), empty (clear action), permission denied (settings or manual alternative), offline (local capabilities only), error (retry, preserve draft), conflict (show choice), success (receipt and undo when allowed), destructive action (confirm). Do not invent empty-state features. All unsupported routes disabled or omitted until approved.

## Visual acceptance
- Capture native screenshots at 390×844 logical points, 360×800 and 430×932, both platforms, English and Arabic, light mode; verify dark listening. Freeze clock 9:41, fixture locale/time zone Africa/Cairo, date 2026-12-10, stable fixture IDs. Compare same device/OS/version; use canonical PNGs as target, then owner-approved platform goldens. Mask only OS status bar and explicitly approved dynamic regions. Geometry tolerances: ±2 logical px for fixed components, ±4 for text baselines after font approval; token values exact. Target ≥98% pixels within RGB channel delta 12 against platform golden, excluding approved masks; any semantic mismatch, missing action, clipping, overflow, wrong amount or hierarchy fails regardless of score. No blanket masks. Independent human review of screenshot pairs required; automated similarity does not replace visual judgment.
- Require 100% approved P0 routes/state tests pass; zero critical/high defects; no unapproved diffs. Verify VoiceOver/TalkBack, focus order, 48dp targets, AA contrast, 200% text size, keyboard fallback, RTL, offline, cancellation, retry, idempotency and no duplicate financial entries. Record device models, OS, build hash, test commands and results. UI gate remains blocked without approved reference and native evidence.

## Screen contracts

### S01 — Home
Default landing. Balance hero, prominent voice orb, attention, recent activity, fixed navigation. Space switcher in header; all money in selected space. Tap voice opens S02; attention opens S04 or S06. No extra cards above voice.
Reference: screens/S01.png; HTML element #S01.

### S02 — Voice capture
Full-screen dark surface. Explicit microphone permission; show listening, interrupted, processing, no speech, denied, offline unavailable and cancel states. Stop → typed draft S03. Cancel discards audio. No background microphone.
Reference: screens/S02.png; HTML element #S02.

### S03 — Review capture
Select/deselect each draft; account choice for unspecified items only. Assign later uses explicit unassigned account, not invented cash. Confirm atomic and idempotent; verbal correction changes draft only. Failed commit preserves draft. No duplicate writes.
Reference: screens/S03.png; HTML element #S03.

### S04 — Smart inbox
Review only uncertainty; auto-recorded separate. Transfer choice must resolve both accounts or create unresolved transfer. Merge preserves provenance and only one ledger effect. Never auto-match amount alone. Empty/error/permission states mandatory.
Reference: screens/S04.png; HTML element #S04.

### S05 — Payment draft
Parse due date, recurrence, amount and lead time; missing fields prompt focused clarification. Confirm creates schedule, not expense. Notification permission denial shows persistent settings action. No external payment execution.
Reference: screens/S05.png; HTML element #S05.

### S06 — Payments
Chronological upcoming obligations. Tap item opens payment detail. Mark paid must link or create exactly one transaction. Overdue is labeled, not color-only. Schedule via global voice. Calendar available as secondary view.
Reference: screens/S06.png; HTML element #S06.

### S07 — Your spaces
Space switcher available from home header. Personal default; rental opens S08. Business is illustrative extension, not MVP; hide unless enabled. Consolidation excludes internal transfers; currency conversions require explicit rates.
Reference: screens/S07.png; HTML element #S07.

### S08 — Rental portfolio
Rental space dashboard. NOI and cash flow distinguished. Yield basis and occupancy denominator shown on metric detail. Tap property opens S09. All counts use fixture data until live domain connected; never render fabricated numbers.
Reference: screens/S08.png; HTML element #S08.

### S09 — Property detail
Property image is a placeholder; use actual owner image or neutral illustration, never stock identity. Preserve KPI grid and six actions. Bookings opens S11; return values calculated deterministically; capex and security deposits separate.
Reference: screens/S09.png; HTML element #S09.

### S10 — Booking draft
Validate dates, overlap, currency and guest. Deposit is declared until matched/confirmed; no double booking; 5 nights × 3,500 = 17,500; remaining 12,500. Confirm atomically creates booking and collection obligation, not a duplicate cash entry.
Reference: screens/S10.png; HTML element #S10.

### S11 — Reservations
Timeline horizontally scrolls with sticky unit labels. Check-out exclusive; availability conflict tested on same-day turnover. Text labels supplement color. Month navigation, list accessibility alternative, no platform sync claim unless validated.
Reference: screens/S11.png; HTML element #S11.

### S12 — Payment match
Match existing imported credit to booking allocation; ambiguous matches never auto-commit. Deposit already declared on S10 must reconcile not add another receipt. Confirm requires amount/currency/account consistency; undo audited.
Reference: screens/S12.png; HTML element #S12.

### S13 — Ask ZeeFlow
Read-only by default. Financial facts from deterministic queries with scope/time/basis. Unsupported offline questions show honest fallback. Commands that mutate route to typed confirmation. No fabricated analysis.
Reference: screens/S13.png; HTML element #S13.

## Additional scope gates
Activity ledger, insights, accounts, settings, onboarding, notification permission setup, receipt scanning, manual entry, payment detail, lease detail, maintenance and returns require individual approved references before implementation. Do not infer their final UI from adjacent screens. Core domain and technical proof-of-concept may proceed only when separately approved. P1/P2 features stay out of P0 unless owner changes scope.

## Mandatory evidence checklist
- [ ] Owner approves baseline and scope
- [ ] Existing repo audit and migration/reuse decision
- [ ] Target fonts and native icons approved
- [ ] Egyptian Arabic speech benchmark; iOS message automation physical test; Android SMS policy/permissions decision
- [ ] Native screenshots and visual diffs for each screen/state
- [ ] Domain invariants, offline, accessibility, privacy and regression tests pass
- [ ] Independent reviewer signs gate; owner approves deviations/release


Brand revision 1.1 (11 December 2026): ZeeFlow name and exact owner-approved logo in docs/brand/ZeeFlow_Approved_Logo.png. Existing app design tokens remain unchanged; logo colors are asset-specific. S01 and S13 branding-only reference changes supersede prior branding. No implementation, repository rename or new visual routes authorized.
