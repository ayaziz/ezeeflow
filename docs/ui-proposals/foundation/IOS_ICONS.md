# UI-001 — iOS 18 native icon proposal

**Proposed, not approved or device-verified.** iOS **18** remains the minimum (D01). This is the iOS slice of [UI-001 / #16](https://github.com/ayaziz/ezeeflow/issues/16), following closed [PLAN-001](../../../.ai/tasks/PLAN-001.json). Base: `copilot/ui-first-implementation` at `7e23e9cb63c158e2a7428de3ea4d16b56bd6a1c1`. Work-packet digest: `29227e99afdf03834744c85a7330d0a56105280d75b6c9ae8d71b78f27d57f01`.

Use the keys, classes and occurrences in [Visual Policy → Shared icon semantics](VISUAL_POLICY.md#shared-icon-semantics-for-platform-proposals), read at SHA-256 `31663821c04bae900625ed05d470a4269f14e32beaeba06f4af6a0ce0f33824f`. Reuse the [S01–S13 gallery](../../design/reference.html), [PNG references](../../design/screens/) and [existing tokens](../../design/tokens.json). Authority: [UI contract](../../design/UI_IMPLEMENTATION_CONTRACT.md), [BR-19](../../spec/SCREEN_SPECIFICATIONS.md#state-and-interaction-rules), [D06/D17 and approved errata](../../governance/APPROVED_ERRATA.md). That companion proposal owns the [font/license candidates](VISUAL_POLICY.md#candidate-production-fonts--links-only) and [capture, masks and visual acceptance](VISUAL_POLICY.md#capture-manifest-coordinates-and-acceptance); this slice does not replace them.

## What is documented vs. what still needs proof

- **Apple documentation:** [SwiftUI system images](https://developer.apple.com/documentation/swiftui/image/init(systemname:)) specifies lookup by name and directs developers to the [SF Symbols catalog](https://developer.apple.com/sf-symbols/). The [SF Symbols HIG](https://developer.apple.com/design/human-interface-guidelines/sf-symbols) states that symbol and feature availability vary by OS; initializer availability is not glyph availability. Apple's [TabView examples](https://developer.apple.com/documentation/swiftui/tabview) explicitly use `list.bullet`, `clock` and `tray.and.arrow.down.fill`. The [Picker docs](https://developer.apple.com/documentation/swiftui/picker) establish mutually exclusive selection, not the appearance of the inline account choices. Apple's [RTL guidance](https://developer.apple.com/design/human-interface-guidelines/right-to-left) calls for mirroring ordered navigation, not numerals or artwork. Its [accessibility label](https://developer.apple.com/documentation/swiftui/view/accessibilitylabel(_:)-1d7jv) and [accessibility hiding](https://developer.apple.com/documentation/swiftui/view/accessibilityhidden(_:)) APIs support the proposed separation of action names and decorative glyphs.
- **Name-only corroboration:** All 30 unique candidate names below occur in the versioned symbol lists at [SFSafeSymbols `e2e28f4`](https://github.com/SFSafeSymbols/SFSafeSymbols/tree/e2e28f4e56e1769c2ec3c61c9355fc64eb7a535a/Sources/SFSafeSymbols/Symbols) (lists `1.0` and `2.0`). This is a third-party cross-check, not an Apple availability declaration, runtime test, dependency or source to bundle. No candidate has been loaded on iOS 18 here.
- **Proposal, not observation:** Direction in the table is the intended *on-screen* outcome. Verify the actual SwiftUI host in English and Arabic. In particular, do not apply a second transform if a semantic directional symbol or the native control already mirrors. Fixed pictograms may move with layout but must not change meaning or visually reflect. No default VoiceOver wording, symbol variant, automatic direction or rendering result is assumed.

## Exact candidates and accessibility

Strings are exact system symbol names, not Unicode replacements. Use the same candidate name across states unless this table says otherwise; do not assume an automatic `.fill` variant. Use existing token roles for color and a monochrome symbol treatment; no additional effects, brand asset or asset package. Preserve the underlying native control semantics, layout and 48 pt action targets. English names below describe the intended accessible name or state, not new visible copy; localize approved wording in Arabic as well. A visible text label normally supplies the name. Hide redundant glyphs from accessibility, not their parent. A cue without a separate action contributes meaning through the existing text or state and never creates a focus target.

| Source key | iOS 18 candidate | Accessible meaning and intended direction |
|---|---|---|
| `nav.home` | `house` | Home destination, route selection on the parent. Fixed; neither the logo nor a property action. |
| `nav.activity` | `list.bullet` | Activity destination, including Smart inbox where specified; route selection on the parent. Fixed. |
| `nav.speak` | `mic` | Speak, the central global action in current context, not music or a selected destination. Fixed. |
| `nav.payments` | `calendar` | Payments destination; no second calendar action. Fixed. |
| `nav.insights` | `chart.pie` | Insights destination; no chart controls from this glyph. Fixed. |
| `voice.start` | `mic` | “Start voice capture” on the S01 orb control. Fixed. |
| `voice.cancel` | `xmark` | “Cancel voice capture”; discard transient audio and return to origin, not finish/save. Fixed. |
| `voice.finish` | `stop.fill` | “Finish listening” on the S02 finish control. Stops capture for draft review, never posts. Fixed. |
| `space.switch.expand` | `chevron.down` | One parent control: “Switch space”, with the current space as its value. Opens S07; the caret stays down. |
| `row.disclosure` | `chevron.forward` | Decorative on the supported parent row, named by its destination/task. Logical end: right in LTR, left in RTL. See gated Business occurrence below. |
| `reservation.month.previous` | `chevron.backward` | “Previous month”; earlier month in either locale. Logical start: left in LTR, right in RTL. |
| `reservation.month.next` | `chevron.forward` | “Next month”; later month in either locale. Logical end: right in LTR, left in RTL. |
| `capture.draft.selected` | `checkmark` (selected only) | Existing draft row exposes item and selected/unselected state. No mark when unselected; no separate check focus and no posted/success state. Fixed. |
| `capture.account.choice` | SwiftUI `Picker` single-selection semantics; no SF Symbol | Keep the three reference choices in the same context and expose the group label, options and current selection once. Style/inline presentation needs review; no menu, sheet, or extra route implied. “Assign later” is explicit unassigned, not cash. |
| `capture.review.summary` | `sparkles` | Noninteractive summary cue. Announce found draft count from text, not “success” or “posted.” Fixed. |
| `inbox.sms` | `envelope` | Captured bank SMS review row; the parent text is the name, not “Send” or “Compose.” No SMS inbox capability implied. Fixed. |
| `payment.due` | `clock` | Present due timing/date in the existing attention row or payment field; no clock control. Fixed. |
| `ledger.entry` | `doc.text` | Entry text, provenance and signed amount carry meaning, not “document” or an icon action. Fixed. |
| `ledger.income` | `tray.and.arrow.down.fill` | Incoming funds cue; salary and signed amount are read from the row, not “download.” Vertical direction, not logical navigation. |
| `inbox.transfer` | `arrow.left.arrow.right` | Potential own-account transfer; the existing choices supply their action names. Bidirectional cue, no intentional flip or inferred account order. |
| `inbox.duplicate` | `doc.on.doc` | Possible duplicate; no independent action or indication that the merge already happened. Fixed. |
| `inbox.recorded` | `checkmark` | Recorded state only where the existing fixture says so; announce row/section state, not the check or draft selection. Fixed. |
| `payment.draft.kind` | `calendar` | Proposed schedule cue; existing header provides obligation and draft context, not payment execution. Fixed. |
| `payment.recurrence` | `arrow.clockwise` | Recurrence field value is read from the text. Keep rotation sense; never label “Refresh” or “Retry.” |
| `payment.account` | `list.bullet.rectangle` | Account assignment cue. Use the field label and value; do not imply a particular account type. Fixed. |
| `payment.reminder` | `bell` | Lead time on the existing Reminder row, not a notification toggle or a second tap target. Fixed. |
| `payment.settled` | `checkmark` | Read paid/linked status from the existing text; not a mark-paid action. Fixed. |
| `space.personal` | `person.crop.circle` | Personal finance space; row retains its own name, not profile settings. Fixed. |
| `space.rental` | `building.2` | Rental portfolio identity in the route row or match field; no independent focus. Fixed. |
| `property.entry` | `building` | Property name and existing details carry the meaning. S08 row behavior stays with the parent; S10 identity cue adds no action. Fixed. |
| `booking.date.range` | `arrow.forward` | Non-action chronological connector: right in LTR, left in RTL. VoiceOver reads check-in then check-out with their dates, not the arrow. Dates and digits retain their meaning. |
| `booking.nights` | `clock` | Stay duration, read the number and unit, not “time” or a separate clock action. Fixed. |
| `booking.nightly.rate` | `tag` | Price per night, retain amount, currency and rate unit. Fixed. |
| `booking.deposit.declared` | `doc.text` | Deposit claim in a draft, not proof of receipt or settlement (D12/D14). Avoid a paid checkmark. The reference says “Deposit received”; reconcile visible and spoken state with the owner before freezing the mapping, not via a silent copy change. Fixed. |
| `reservation.checkout` | `arrow.up.right` | Guest departure from the existing event text; fixed diagonal cue, distinct from arrival and the income cue. |
| `reservation.cleaning` | `sparkles` | Cleaning service from the existing event text, not AI or an action. Fixed. |
| `reservation.checkin` | `arrow.down.right` | Guest arrival from the existing event text; fixed diagonal cue, distinct from departure. |
| `reservation.collection` | `doc.text` | Existing event denotes remaining collection due, not funds received. Fixed. |
| `match.candidate` | `magnifyingglass` | Possible booking match, not a search button and not a confirmed match. Fixed. |
| `match.property` | `house` | Property identity from the field label and value, not Home navigation or branding. Fixed. |
| `match.booking` | `calendar` | Booking identification and dates from the field text, not a calendar control. Fixed. |
| `match.payment.type` | `tag` | Read the existing payment-type classification, not a payment action. Fixed. |
| `match.balance.remaining` | `doc.text` | Outstanding amount and currency carry meaning; not a negative sign, check-in or confirmation. Fixed. |
| `ask.suggested.prompt` | `text.bubble` | Existing prompt text is the row name; no standalone icon action, outbound link or trend. This choice does not resolve whether the rows are interactive. Fixed. |

For the repeated bottom bar, keep logical order and real selection, with one accessible element per supported item. Resolve the reference's always-Home styling against actual route selection before golden approval. Keep Speak central and preserve the return context; a platform tab controller is not an excuse to convert it into a persistent selected tab. No additional actions are approved by this map.

## Deferred and non-glyph keys

| Source key | Disposition |
|---|---|
| `deferred.home.header.trailing` | No candidate. S01's unlabeled mark has no approved action; do not add a bell, permission shortcut or VoiceOver node. |
| `deferred.header.more` | No candidate. Header punctuation does not define a menu or an action. |
| `deferred.space.business` | Defer both identity glyph and this occurrence of row disclosure. The illustrative Side business path needs separate enablement and visual approval. |
| `text.inline.ornament` | No separate symbol or accessibility item. The existing text and any separately supported action remain; a prefix mark does not create an action. |
| `nonicon.visual` | No SF Symbol substitution. Preserve the [exact brand asset](../../brand/BRAND_CONTRACT.md), waveform/illustration/charts/timeline, dates and labeled tiles as their existing classes, with meaningful textual equivalents where needed. |
| `os.chrome` | No app glyph. Use real iOS chrome in future captures; follow the companion mask policy, not mock status marks. |
| `deferred.route.visuals` | No mappings inferred for S14–S21, X01–X10 or missing states. Reuse an existing shared key only where the approved design actually uses it. No speculative Back, Settings or overflow affordance. |

## Evidence required before freezing

1. On authorized macOS tooling, record Xcode/SDK, SF Symbols catalog version and per-name availability. Resolve every name on the minimum iOS 18 runtime (including the intended configurations and any native variants) and on the supported physical iPhone test profile. Record lookup outcome, OS build, locale, symbol appearance and final mapping by key. Missing/incorrect symbols are blockers, not permission to fall forward to a newer OS, silently substitute or bundle assets.
2. Verify S01/S05/S07 disclosure, S11 month direction and S10 date chronology in actual `en-EG` and `ar-EG` layout. Check for double mirroring, fixed status cues, unchanged amount/sign/currency order and the actual date read order. Verify with VoiceOver on iPhone: exactly one focus stop per control, localized action labels, true tab/row selection and picker value, no duplicate glyph announcement, correct modal/cancel focus return and announced state changes. Check brief vs. long Arabic text, 200% reflow, touch targets and contrast using the contract. Confirm deposit, recorded, paid and match states do not sound interchangeable.
3. Use the companion capture and comparison plan for native screenshots/diffs at its specified profiles, including dark listening. Attach per-key observations, unresolved design/copy decisions, measured mask evidence, and separate iOS golden approvals. Accessibility/semantic failures are not forgiven by the visual score. Independent UX review of the exact result and applicable owner visual approvals are still required.

This Windows slice supplies only source and public documentation evidence. No Xcode build, symbol runtime lookup, rendering, screenshot, visual diff, VoiceOver session or physical-device validation was performed. No fonts, assets, tokens, goldens, tests, authority records, code or other proposals were edited. The next writer can use the unchanged shared policy; the orchestrator owns the result packet and independent review handoff.
