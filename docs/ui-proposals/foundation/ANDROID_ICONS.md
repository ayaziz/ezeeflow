# UI-001 — Android 14 icon proposal

**Proposed; catalog identities verified, not approved or device-tested.** Android **14 (API 34)** remains the minimum under D01. This is the Android slice of [UI-001 / #16](https://github.com/ayaziz/ezeeflow/issues/16), following closed [PLAN-001](../../../.ai/tasks/PLAN-001.json). G0 specification only, on `copilot/ui-first-implementation` at `7e23e9cb63c158e2a7428de3ea4d16b56bd6a1c1`. Work-packet digest: `29227e99afdf03834744c85a7330d0a56105280d75b6c9ae8d71b78f27d57f01`.

## Traceability and boundaries

| Requirement | Source, reuse and remaining check |
|---|---|
| Stable keys and unchanged scope | [Shared icon semantics](VISUAL_POLICY.md#shared-icon-semantics-for-platform-proposals), SHA-256 `31663821c04bae900625ed05d470a4269f14e32beaeba06f4af6a0ce0f33824f`; [iOS sibling](IOS_ICONS.md), SHA-256 `1dd5c0875e38d7516e4202da482608875b522d6b39aeddce59f8d4b6d53b3500`. Same keys and dispositions; glyph shapes need not match across platforms. Occurrences come from the [gallery](../../design/reference.html) and [S01–S13 PNGs](../../design/screens/). Reuse those slots, the [tokens](../../design/tokens.json) and the [exact approved logo](../../brand/BRAND_CONTRACT.md); do not turn placeholders into new actions. |
| Native behavior and approval | [UI contract](../../design/UI_IMPLEMENTATION_CONTRACT.md), [BR-19](../../spec/SCREEN_SPECIFICATIONS.md#state-and-interaction-rules), [D06/D17 errata](../../governance/APPROVED_ERRATA.md) and [master §15](../../product/MASTER_BLUEPRINT_TEXT.md). No tracked native app/build to reuse or test. Catalog matching cannot approve a design or establish Android compatibility. S14–S21, X01–X10 and missing states remain gated. |
| Fonts and comparison | Reuse the companion [Manrope/Plex file and OFL mappings](VISUAL_POLICY.md#candidate-production-fonts--links-only) and [capture, masks and visual acceptance](VISUAL_POLICY.md#capture-manifest-coordinates-and-acceptance). No fonts or icons are bundled here. Compare only exact same-platform pairs: ≥98% of unmasked pixels within per-channel delta 12; SSIM diagnostic only. Semantic/accessibility failures override the score. |

## Catalog provenance, not a Compose API selection

The identifiers below are exact Google **Material Symbols Outlined** catalog names, observed in the [Outlined codepoint index](https://github.com/google/material-design-icons/blob/10ecc14790612ca8fd164e3f4ffe9c16fc50d5b7/variablefont/MaterialSymbolsOutlined%5BFILL%2CGRAD%2Copsz%2Cwght%5D.codepoints) at `10ecc14790612ca8fd164e3f4ffe9c16fc50d5b7`. Google’s [Material Symbols guide](https://developers.google.com/fonts/docs/material_symbols#licensing) and the [pinned repository license](https://github.com/google/material-design-icons/blob/10ecc14790612ca8fd164e3f4ffe9c16fc50d5b7/LICENSE) identify **Apache License 2.0**. Before any authorized bundling, record exact selected artifacts and hashes; preserve applicable copyright and attribution notices, supply the license, and track any modifications under its terms.

These are design identifiers, not `android.R.drawable` IDs, preinstalled Android fonts, or `Icons.*` members. [Android’s Compose icon guidance](https://developer.android.com/develop/ui/compose/graphics/images/material) distinguishes current Material Symbols from the older Compose `material-icons` artifact and describes an Android XML asset route. This proposal selects neither a rendering format nor a dependency; it adds no drawable, font, network/CDN fetch or fallback. Propose the Outlined family with no automatic selection fill, using existing token roles; `stop` is the proposed filled square treatment within that family. Final variants, glyph sizes, rendering and distribution need their own evidence and approval. No 24-unit catalog sample or optical size implies a change to the reference layout or the 48 dp minimum touch target.

## Candidate map

“Fixed” means the drawing is not reflected in RTL; its slot still follows the logical layout. The explicit LTR/RTL pairs below describe **screen outcomes**, not automatic behavior of the catalog or Compose. Use exactly one mirroring mechanism for each directional control or connector (choose the correct asset or mirror a single asset, never both). Do not mirror fixed icons, amounts, dates or numerals.

Names in the right column describe intended semantics, not new visible copy. An icon-only control needs a localized action name on its accessible control; where an existing visible label names the control, use that label once. For decorative child glyphs, the Compose proposal is `contentDescription = null`, not hiding the parent or its state ([Android accessibility defaults](https://developer.android.com/develop/ui/compose/accessibility/api-defaults)). Cues and adornments have no separate focus stop, tap action or announcement. TalkBack behavior remains unverified.

| Source key | Android 14 candidate | Semantic and directional intent |
|---|---|---|
| `nav.home` | `home` | Home destination; selection on parent. Fixed; neither the logo nor a property action. |
| `nav.activity` | `list_alt` | Activity destination, including Smart inbox where specified; selection on parent. Fixed. |
| `nav.speak` | `mic` | Speak; central global action in current context, not music or a selected destination. Fixed. |
| `nav.payments` | `calendar_month` | Payments destination; no second calendar action. Fixed. |
| `nav.insights` | `pie_chart` | Insights destination; no chart controls from this glyph. Fixed. |
| `voice.start` | `mic` | “Start voice capture” on the S01 orb control. Fixed. |
| `voice.cancel` | `close` | “Cancel voice capture”; discard transient audio and return to origin, not finish/save. Fixed. |
| `voice.finish` | `stop` | Finish listening and open draft review, never post. Use the existing “Tap to finish” control and communicate what finishes; no independent square action. Fixed. |
| `space.switch.expand` | `keyboard_arrow_down` | “Switch space”, with current space exposed once; opens S07. One parent control; caret stays down. |
| `row.disclosure` | `chevron_right` (LTR), `chevron_left` (RTL) | Points to logical end. The supported row is named by its task/destination; the gated Side business occurrence is excluded. |
| `reservation.month.previous` | `chevron_left` (LTR), `chevron_right` (RTL) | “Previous month”; logical start and earlier month in both locales. |
| `reservation.month.next` | `chevron_right` (LTR), `chevron_left` (RTL) | “Next month”; logical end and later month in both locales. |
| `capture.draft.selected` | `check` (selected only) | Existing draft row exposes selectable state; no glyph when unselected and no separate check focus. Never means posted. Fixed. |
| `capture.account.choice` | Compose Material 3 `RadioButton`; no catalog glyph | One [single-selection group](https://developer.android.com/develop/ui/compose/components/radio-button) with three inline options. The parent row owns the selection semantics/action; the indicator is not independently clickable. Keep the existing group label, options and selected value. Assign later is unassigned, not cash. |
| `capture.review.summary` | `auto_awesome` | Found draft count comes from the summary text; no success or posting implication. Fixed. |
| `inbox.sms` | `mail` | Captured bank SMS review row, not Send or Compose. Does not imply SMS permissions or access. Fixed. |
| `payment.due` | `schedule` | Due timing/date in the existing attention row or payment field; no clock control. Fixed. |
| `ledger.entry` | `receipt_long` | Entry text, provenance and signed amount carry meaning; not a receipt action. Fixed. |
| `ledger.income` | `move_to_inbox` | Incoming funds cue; salary and signed amount are read from the row, not “Move to inbox.” Vertical, not logical navigation. |
| `inbox.transfer` | `swap_horiz` | Possible own-account transfer; bidirectional without inferred account order or independent action. Fixed. |
| `inbox.duplicate` | `content_copy` | Existing text says possible duplicate; not a Copy action or evidence of a merge. Fixed. |
| `inbox.recorded` | `check` | Existing recorded fixture status only; not S03 selection or new authority to auto-post. Announce state from the row/section. Fixed. |
| `payment.draft.kind` | `event` | Proposed schedule cue; existing header provides obligation and draft context, not a duplicate or executed payment. Fixed. |
| `payment.recurrence` | `event_repeat` | Existing Frequency text/value expresses recurrence; not Refresh or Retry. Fixed. |
| `payment.account` | `account_balance_wallet` | Account assignment label and value; does not imply a wallet or a specific account type. Fixed. |
| `payment.reminder` | `notifications` | Existing Reminder row and lead time; not a toggle, permission prompt, or separate action. Fixed. |
| `payment.settled` | `check` | Read paid/linked state from the text; not a mark-paid action. Fixed. |
| `space.personal` | `person` | Personal finance space; not profile settings. Fixed. |
| `space.rental` | `apartment` | Rental portfolio identity in S07/S12; parent text names the space. Fixed. |
| `property.entry` | `domain` | S08 property row or S10 property cue; name/details carry meaning, no separate icon action. Fixed. |
| `booking.date.range` | `arrow_forward` (LTR), `arrow_back` (RTL) | Connector from check-in to check-out in logical order; not a back/forward action. Read the dates in chronological role order and preserve their digits. |
| `booking.nights` | `schedule` | Read stay duration, number and units, not a clock action. Fixed. |
| `booking.nightly.rate` | `sell` | Price per night: keep amount, currency and rate unit; not a sales action. Fixed. |
| `booking.deposit.declared` | `description` | Declaration, not proof of receipt or settlement (D12/D14). Avoid a paid checkmark. Reconcile S10’s “Deposit received” wording before freezing visible/spoken state; do not silently change the reference or accept misleading narration. Fixed. |
| `reservation.checkout` | `logout` | Guest departure from the event text; glyph is not an account sign-out action. Fixed; distinct from arrival and income. |
| `reservation.cleaning` | `cleaning_services` | Existing cleaning event, no generic AI or scheduling action. Fixed. |
| `reservation.checkin` | `login` | Guest arrival from the event text; glyph is not an account sign-in action. Fixed; distinct from departure. |
| `reservation.collection` | `request_quote` | Existing collection-due event; not received funds, a request to send, or a quote action. Fixed. |
| `match.candidate` | `manage_search` | Unconfirmed booking match; no search action, confirmation or posting. Fixed. |
| `match.property` | `home` | Property identity from the field label and value, not Home navigation or branding. Fixed. |
| `match.booking` | `event` | Booking identity and dates from field text, not a calendar control. Fixed. |
| `match.payment.type` | `sell` | Existing booking deposit classification, not a payment action. Fixed. |
| `match.balance.remaining` | `description` | Outstanding amount and currency carry meaning; not a sign, check-in or confirmation. Fixed. |
| `ask.suggested.prompt` | `chat_bubble` | Existing query text names the row if interactive; no separate icon action, outbound link or trend. This does not resolve row interaction. Fixed. |

Preserve actual route selection and logical order on the repeated bottom bar. Resolve the fixture’s always-Home styling against route selection before golden approval; Speak remains central and returns to origin rather than becoming a selected tab. Review potentially ambiguous candidates in context (particularly `login`/`logout`, `request_quote` and `manage_search`); text and state, not glyphs, must carry the domain meaning.

## Deferred and non-glyph keys

| Source key | Disposition |
|---|---|
| `deferred.home.header.trailing` | No candidate for S01’s unlabeled placeholder. The S05 reminder does not authorize a new Home notification or permissions action. |
| `deferred.header.more` | No glyph or focus stop assigned. Header punctuation is not a menu contract. |
| `deferred.space.business` | Defer both identity and this occurrence of disclosure; illustrative Side business needs separate enablement and visual approval. |
| `text.inline.ornament` | No separate symbol or accessibility item. Keep the existing text and any separately supported action; prefix marks grant no new behavior. |
| `nonicon.visual` | No symbol substitution for the exact ZeeFlow logo, waveform/timer, property illustration, chart/timeline, numeric dates or text tiles. Keep applicable visual scoring and text/list equivalents. |
| `os.chrome` | No app glyph. Future captures use actual OS chrome; mock marks are not mask coordinates. |
| `deferred.route.visuals` | No inferred mappings or placement for S14–S21, X01–X10 or missing states. Reuse shared keys only where approved designs use them. The S10 date connector is not a new Back affordance. |

## Evidence required before freezing

1. In a separately authorized build, record Compose/SDK versions, artifact IDs/hashes and license location. Render each approved candidate and variant offline on API 34, including on a supported physical Android 14 device. Record the device/OS build, asset and actual result per key; absent, ambiguous, or substituted glyphs must be resolved rather than falling forward to a newer OS.
2. Verify `en-EG` and `ar-EG` on device: S01/S05/S07 disclosure, S11 month control order, S10 chronological read order, unchanged fixed cues, and no double mirroring or reordered money. With TalkBack verify one focus stop per action, localized names/roles, true selection, no redundant glyphs, meaningful draft/recorded/paid/declared/match states, field errors and status announcements, and focus return on cancel. Verify 48 dp touch targets, AA contrast, 200% reflow, no clipped amounts, list alternatives, and manual/denied/offline paths under BR-19. An icon does not establish a speech, Play SMS or notification capability.
3. Use the companion policy’s portrait full-window **360×800, 390×844, 430×932 dp** profiles in both locales, including dark listening. Use the proposed empty mask `rects: []` until exact OS-chrome rectangles are measured and approved in screenshot pixels; no app-content masks. Unavailable exact profile pairs are not comparable. Capture native screenshots and diffs against separately approved Android goldens, with accessibility and semantic overrides. Independent `ux-reviewer` review of the exact result and applicable owner visual approvals remain required.

No build, render, screenshot, visual diff, TalkBack session or physical-device outcome is asserted here. No source artwork, route, token, golden, code or dependency is changed. The Android writer releases this proposal to the orchestrator for exact-result review; unresolved visual/behavior decisions and evidence remain open.
