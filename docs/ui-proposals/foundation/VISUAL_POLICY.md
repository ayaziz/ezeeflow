# UI-001 — Visual foundation policy proposal

**Status: proposed; upstream file identities checked by Git blob ID, native evidence not available.** Applies to [UI-001 / #16](https://github.com/ayaziz/ezeeflow/issues/16), specification only at G0 on `copilot/ui-first-implementation`, source HEAD `7e23e9cb63c158e2a7428de3ea4d16b56bd6a1c1`. The [task](../../../.ai/tasks/UI-001.json) depends on closed [PLAN-001](../../../.ai/tasks/PLAN-001.json). Publication: `f07a31409d88cb5d40e181d1140b535e4543ee39`; backlog SHA-256 `64b4a3f965994625722c2e93e4053476bb69524defa1ac007847b98b793e1287`; reconstructed work-packet digest `29227e99afdf03834744c85a7330d0a56105280d75b6c9ae8d71b78f27d57f01`.

| Requirement | Source and evidence boundary |
|---|---|
| Approved policy and route scope | [D01/D06/D17](../../spec/APPROVED_DECISIONS.md), [owner record](../../../.ai/approvals/D01-D17-2026-12-11.json), [errata](../../governance/APPROVED_ERRATA.md), [master v1.1 §15](../../product/MASTER_BLUEPRINT_TEXT.md), [UI contract](../../design/UI_IMPLEMENTATION_CONTRACT.md). D17 gives explicit master overrides precedence; the D06/D17 errata resolves the conflicting SSIM target. |
| Reuse, icons, layout | [Gallery](../../design/reference.html) IDs `#S01`–`#S13`, [PNG references](../../design/screens/), [tokens](../../design/tokens.json), [brand](../../brand/BRAND_CONTRACT.md), [BR-19 / screen specifications](../../spec/SCREEN_SPECIFICATIONS.md). The thirteen 780×1688 PNGs are static 2× renderings of the 390×844 logical target, **not** iOS or Android goldens. Preserve S01–S13 with only the already approved branding amendments; reuse their semantics, do not redesign. |
| Authority and blockers | [Launch record](../../../.ai/approvals/UI-FIRST-LAUNCH-2026-12-11.json) and [journal](../../../.ai/handover/UI-FIRST-IMPLEMENTATION.md). No tracked native app/build or fonts were found. No UI, licenses, binaries, goldens, logos, tokens, fixtures or authorization records are added or changed by this proposal. S14–S21 and X01–X10 are contracts/briefs, not visual references. |

## Candidate production fonts — links only

The family names come from D06 and the tokens; these exact candidate files are **not approved for bundling**. Prefer the pinned bytes with a verifiable upstream-to-catalog match, not a mutable branch, CDN subset or a system substitute. Git blob IDs below identify public repository objects, not packaged-artifact SHA-256s.

| Candidate | File provenance and license |
|---|---|
| **Manrope**, upright variable, `wght` 200–800; Latin runs | [`fonts/variable/Manrope[wght].ttf`](https://github.com/googlefonts/manrope/blob/6f81ebecdf65e4463b798cc07b16a4f8d5216917/fonts/variable/Manrope%5Bwght%5D.ttf) at project pin `6f81ebecdf65e4463b798cc07b16a4f8d5216917`, with [project build config](https://github.com/googlefonts/manrope/blob/6f81ebecdf65e4463b798cc07b16a4f8d5216917/sources/config.yaml). This file and [Google Fonts v4.504 delivery](https://github.com/google/fonts/blob/8f9a401dbb3793e0d1264b15d96aa253f05280f5/ofl/manrope/Manrope%5Bwght%5D.ttf) both have blob `23dcf5e05a97f19a3567d40ebb3765580a4325f7`. [Project OFL.txt](https://github.com/googlefonts/manrope/blob/6f81ebecdf65e4463b798cc07b16a4f8d5216917/OFL.txt) and [delivery OFL.txt](https://github.com/google/fonts/blob/8f9a401dbb3793e0d1264b15d96aa253f05280f5/ofl/manrope/OFL.txt) match at `472064afc4b8dec9079fab03b8ffafb617a1b2d8`: SIL OFL 1.1, 2018 Manrope Project Authors notice. The [later catalog update](https://github.com/google/fonts/commit/b31870aff700ab7a1d74fa0c6887d95beb9e0037) changes the URL/version and the font blob (`75274da58537d6123b14f2cd0c355ad4681fc2b3`); it is not the byte-matched candidate above. |
| **IBM Plex Sans Arabic**, upright static v1.101; Arabic runs | [Project delivery directory](https://github.com/googlefonts/plex/tree/e80bf9282a630e70d6c1459f4125c9ec0e75316b/Google-Fonts-Fixes/fonts/IBM-Plex-Sans-Arabic/fonts/complete/ttf), at `e80bf9282a630e70d6c1459f4125c9ec0e75316b` in the Google-maintained Plex fork; [pinned catalog directory](https://github.com/google/fonts/tree/702964cf46bd1bf33d0745d24bbaac33edf8b8af/ofl/ibmplexsansarabic) and [metadata mapping](https://github.com/google/fonts/blob/702964cf46bd1bf33d0745d24bbaac33edf8b8af/ofl/ibmplexsansarabic/METADATA.pb). All seven delivery/catalog file pairs match below. [Project LICENSE.txt](https://github.com/googlefonts/plex/blob/e80bf9282a630e70d6c1459f4125c9ec0e75316b/LICENSE.txt) and [catalog OFL.txt](https://github.com/google/fonts/blob/702964cf46bd1bf33d0745d24bbaac33edf8b8af/ofl/ibmplexsansarabic/OFL.txt) match at `c35c4c618fab33da8695177b3a6cefe0810b7b28`: SIL OFL 1.1, IBM Corp. notice, Reserved Font Name “Plex.” The pin verifies delivered static files, not a reproducible source build. |

| Weight | Exact basename in both linked Plex directories | Matching Git blob |
|---:|---|---|
| 100 | `IBMPlexSansArabic-Thin.ttf` | `032f08e00b3c1a6b681d64b2a47e5e7bd9a9f213` |
| 200 | `IBMPlexSansArabic-ExtraLight.ttf` | `5b76ced2c97dbe6ea7ef252b7713ac63d6970c4f` |
| 300 | `IBMPlexSansArabic-Light.ttf` | `b1837f60f271e329c0873467c3f83c720d879d04` |
| 400 | `IBMPlexSansArabic-Regular.ttf` | `e779068718b9801b809605b2bf3067121cce524c` |
| 500 | `IBMPlexSansArabic-Medium.ttf` | `e82313893b5b5b6af3e7429f5b798666f1e0b097` |
| 600 | `IBMPlexSansArabic-SemiBold.ttf` | `f7a7fc87747a9ddabb3557d4a3f4140a7a1460b0` |
| 700 | `IBMPlexSansArabic-Bold.ttf` | `211ff62d8d1778bff69a1b3a906b2ad1686564bc` |

Before bundling: review which weights each role actually needs, preserve the applicable unmodified license and copyright notice with redistribution and document their packaged location. Do not separately sell the font or modify, subset, rename, synthesize missing weights or silently substitute without review; check OFL reserved-name terms for any modified asset. The reference Inter/Noto Sans Arabic fallback is not the production selection. Future iOS/Android evidence must inspect the selected files' internal versions, names, axes/weight and character coverage, record SHA-256 of exact input and packaged bytes and notices, and prove offline registration, actual rendered family/weight per script, and missing-glyph behavior in an installed build. Review Arabic joins/marks, both numeral sets, mixed runs, signs, separators, currency and percentage ordering, tabular figure alignment, expected line breaks and baseline shifts, and long balances. Neither license presence in an upstream tree nor catalog metadata establishes any of that.

## Shared icon semantics for platform proposals

Targets are read from the gallery and the corresponding immutable PNGs; Unicode and the mic drawing identify **slots**, not production shapes or assets. Keys describe meaning, not glyph identity. “Control” includes a slot representing an action, even where the target screen is separately gated. “Row” means an adornment on the parent control, not a duplicate focus target. “Cue” means a genuine standalone pictogram that has no independent action; expose the meaning in the accompanying text/state, not as a second screen-reader node. Map the keys below to separately proposed iOS/Android assets or native components, not to glyph lookalikes. Keep labels and states even if assets can be shared.

| Stable key | Actual occurrence(s) | Class / direction |
|---|---|---|
| `nav.home` | Bottom nav, S01/S04/S06/S07/S08/S09/S11/S13 | Control, Home; no icon flip |
| `nav.activity` | Same bottom nav | Control, Activity including Smart inbox; no icon flip |
| `nav.speak` | Same bottom nav, center (`♩`) | Control, global voice entry, **not** music; no flip |
| `nav.payments` | Same bottom nav | Control, Payments (calendar/grid cue); no flip |
| `nav.insights` | Same bottom nav | Control, Insights (chart cue); no flip |
| `voice.start` | S01 primary SVG microphone in orb | Control, start capture; no flip |
| `voice.cancel` | S02 header `×` | Control, cancel/discard, not finish/save; no flip |
| `voice.finish` | S02 square in “Tap to finish” control | Control, stop listening and review draft; no flip |
| `space.switch.expand` | S01 downward caret beside Personal | Control adornment; open S07, not a separate focus target; downward stays down |
| `row.disclosure` | S01 two attention rows; S05 Reminder; S07 Personal and Rental portfolio (also drawn on gated Side business) | Row; points to logical end, mirror in RTL |
| `reservation.month.previous` | S11 inline pair of month controls, first in EN | Control, previous month; reverse directional asset/position in RTL |
| `reservation.month.next` | S11 same pair, second in EN | Control, next month; reverse directional asset/position in RTL |
| `capture.draft.selected` | S03 Carrefour, Fuel, Coffee checkmarks | Selection cue on each selectable row; announce selected/unselected, never posted |
| `capture.account.choice` | S03 Cash, Bank card, Assign later (`○`/`●`) | Single-choice native control states, not separate icon assets; no flip |
| `capture.review.summary` | S03 “I found 3 expenses” standalone sparkle | Cue; extracted draft summary, not success or a shortcut |
| `inbox.sms` | S01 “3 transactions captured” envelope | Row; captured bank SMS review, not compose/send |
| `payment.due` | S01 installment attention clock; S05 Next payment | Row/cue; due timing, no flip |
| `ledger.entry` | S01 Carrefour recent-activity lined rectangle | Cue, ledger entry |
| `ledger.income` | S01 Salary diagonal arrow | Cue, incoming income; preserve financial meaning, not navigation |
| `inbox.transfer` | S04 InstaPay transfer bidirectional arrow | Cue, potential own-account transfer; not a button |
| `inbox.duplicate` | S04 Possible duplicate nested square | Cue, candidate duplicate; never imply already merged |
| `inbox.recorded` | S04 Automatically recorded Carrefour check | Cue, recorded item in the preserved fixture; not S03 selection or new auto-post authority |
| `payment.draft.kind` | S05 Car installment header nested square | Cue, payment schedule draft, not duplicate or payment execution |
| `payment.recurrence` | S05 Frequency circular arrow | Cue, recurrence, not refresh or retry |
| `payment.account` | S05 Payment account lined rectangle | Cue, account assignment field |
| `payment.reminder` | S05 Reminder `♧`, next to its text and row chevron | Row, reminder lead time; no flip, no separate action |
| `payment.settled` | S06 Internet · November check | Cue, paid/linked state; not a mark-paid button |
| `space.personal` | S07 Personal lined rectangle | Row, personal finance space |
| `space.rental` | S07 Rental portfolio and S12 Space (Rental portfolio), vertical-line rectangle | Row/cue, rental space identity |
| `property.entry` | S08 three property rows; S10 North Coast chalet row, vertical-line rectangle | Row/cue, property identity, not a new icon button |
| `booking.date.range` | S10 between Check-in and Check-out (`→`) | Non-action directional cue; follow logical start-to-end chronology in RTL, do not swap the dates' semantics |
| `booking.nights` | S10 Nights clock | Cue, stay duration, not a clock control |
| `booking.nightly.rate` | S10 Nightly rate lined rectangle | Cue, per-night price |
| `booking.deposit.declared` | S10 deposit row diagonal arrow | Cue, declared deposit; reference wording is not settlement proof (D12/D14) |
| `reservation.checkout` | S11 Omar diagonal arrow | Cue, guest leaves; distinct from check-in and from income |
| `reservation.cleaning` | S11 Cleaning service sparkle | Cue, cleaning event; not generic AI action |
| `reservation.checkin` | S11 Ahmed diagonal arrow | Cue, guest arrives; distinct from check-out |
| `reservation.collection` | S11 Collect remaining balance lined rectangle | Cue, collection due; not already received |
| `match.candidate` | S12 Possible booking match standalone sparkle | Cue, unconfirmed match; not confirmed/posted |
| `match.property` | S12 Property house | Cue, property identity; not Home or logo |
| `match.booking` | S12 Booking clock | Cue, booking/dates |
| `match.payment.type` | S12 Payment type lined rectangle | Cue, booking deposit classification |
| `match.balance.remaining` | S12 Remaining balance diagonal arrow | Cue, outstanding balance; not a check-in or confirmation |
| `ask.suggested.prompt` | S13 two “Try asking” rows with diagonal arrows | Row cue, suggested query; not external link or increase. Confirm interaction in route review; no separate arrow target. |

For diagonal status/money cues, do not blanket-mirror: preserve the domain meaning and require platform RTL review of the proposed symbol. For shared nav use logical order and actual route/context selection. The fixture marks Home throughout the repeated nav, including S06 Payments; do not infer correct selected-state behavior from this. Resolve route-specific visual/accessible selection with the reference owner before freezing goldens, not via a score exemption.

| Explicit exclusions and deferred occurrences | Disposition |
|---|---|
| `deferred.home.header.trailing` — S01 `♧` after the space selector | Unlabeled placeholder; S05's labeled reminder does not establish a Home notification action. Hold mapping and behavior pending approval. |
| `deferred.header.more` — gallery header `···` on S03–S13 | No approved menu items or behavior. Don't create a menu, focus node or golden exception from punctuation. |
| `deferred.space.business` — S07 Side business nested square and accompanying disclosure | Genuine but illustrative/gated, not active on the baseline personal/rental path. No production mapping required until enabled with approved design. |
| `text.inline.ornament` — S03 Correct by speaking mic, S07 Create a new space plus, S08 Record by voice mic, S10 Booking extracted from voice sparkle, S13 respondent sparkle and the mic on the gallery's lower scrollable “Ask about your money” prompt (not in the default PNG viewport) | Text-attached marks, not separate icon controls or symbol-mapping requirements. This does not disable a supported text action; where behavior/design is not established, do not infer it from the mark. |
| `nonicon.visual` — S01 exact logo; S02 waveform/orb and listening timer; S06 `15/20/25` date chips; S09 property illustration and six labeled action tiles; S11 calendar blocks/legend; S13 answer bars; labels, bullets and punctuation | Brand, graphics, numeric text, or text controls, not native icon assignments. Keep visible and scored; provide meaningful text alternatives for graphics. The S01 logo doesn't substitute for the Home icon. |
| `os.chrome` — mock time/status marks on S01–S13 | OS chrome placeholders, never app icons. Use actual OS chrome only in native evidence. |
| `deferred.route.visuals` — S14–S21, X01–X10 and missing states of S01–S13 | No icon inference or final placement from adjacent routes, including Back/overflow/settings affordances not shown. Shared nav keys may be reused only when the approved design actually includes them. An approved Back action, wherever later present, must return correctly and mirror in RTL. |

## Capture manifest, coordinates and acceptance

### Proposed capture profiles

Use portrait full window, measured **including** system insets, at the exact logical dimensions below. Each row means the Cartesian product of both supported minimum platforms and both proposed fixture locale IDs, not an iOS-to-Android comparison. OS patch/image/device model, density/backing scale and actual screenshot dimensions are locked **per pair** after proving the profiles are available. No substitute device size, crop or resampled image earns a pass.

| Profile | iOS 18: logical pt | Android 14: logical dp | Language/direction and appearance |
|---|---:|---:|---|
| Compact | 360 × 800 | 360 × 800 | `en-EG` LTR and `ar-EG` RTL, light |
| Reference | 390 × 844 | 390 × 844 | `en-EG` LTR and `ar-EG` RTL, light |
| Large | 430 × 932 | 430 × 932 | `en-EG` LTR and `ar-EG` RTL, light |
| Listening state (S02), at each size above | Same three sizes | Same three sizes | Both locales. Preserve S02's dark listening surface with system appearance light and verify separately with system appearance dark; no light recolor of S02, no unapproved dark variants on other routes. |

For each approved route/state/profile save one manifest record per stable scroll/interaction checkpoint. Fields: route/state/fixture ID and revision, selected workspace/space/currency, expected actions and focus, scroll anchor and offset, locale/direction/numbering settings, timezone `Africa/Cairo`, local date `2026-12-10` and clock `09:41`, orientation/appearance, text scale, reduced motion and keyboard/permissions state. Record iOS/Android model or profile ID, OS image/build, system navigation mode (gesture proposed for the standard profile), status ownership and safe-area bounds, logical and raster dimensions, backing scale/density, app revision/build hash, capture tool/version, lossless PNG path and SHA-256. Freeze synthetic data and layout phase (for S02 listening, stable `00:06`, transcript and waveform frame; don't mask them). No personal data in captures. Use default text size for normative pairs; record separate 200% reflow/assistive evidence, and score it only against its own approved like-for-like golden.

Record canonical source ID/hash, separate platform golden ID/hash and approval reference, candidate PNG ID/hash, mask ID/hash and approval reference, pixel-format/ICC handling, counts and diff artifacts. Store the unmodified screenshots, mask overlay with rectangles and owners, and highlighted diff; record human finding/disposition and accessibility evidence per applicable state. Canonical PNG and HTML are first-pass design/geometry targets, not normative pixel denominators. Only compare with the owner-approved golden for that same platform, route/state, device/OS image, logical and raster dimensions, locale, theme, scale and fixture. If a pair cannot be produced exactly, report **not comparable/not tested**; do not silently shrink, align, translate or substitute.

### Proposed OS-chrome-only mask rule

1. Origin is the top-left of the **original PNG raster**. A mask manifest entry is a half-open integer rectangle `[left,top,right,bottom)` in screenshot pixels (`left ≤ x < right`, `top ≤ y < bottom`), with chrome element ID/owner, OS/profile scope and reason. Require `0 ≤ left < right ≤ W` and `0 ≤ top < bottom ≤ H`; reject malformed, out-of-bounds or unapproved entries. Use the same frozen rectangle list on both same-size rasters. Exclusion set is the union, with overlapping pixels counted once. No candidate-dependent coordinates.
2. Default proposal is `rects: []`. The only standard eligible areas are **individual OS-owned top status items**: clock, signal/Wi-Fi group, battery and an actual system-only status indicator if present. Propose the minimum bounding rectangle(s) containing the OS-painted coverage including its antialias fringe in the pinned profile, measured from verified OS bounds/chrome evidence; no blanket status strip, guessed mock-status height or padding added to hide differences. Record the resulting exact pixel coordinates and preview the mask over both images before approval. Not measured here; no final rectangles are claimed.
3. Keep the system home/gesture indicator and navigation chrome deterministic and **unmasked** by default. If a bottom system indicator cannot be stabilized, require a separately approved exact rectangle over that OS element alone; it must not cover the app's bottom navigation, background differences outside the indicator bounds or any safe-area inset as a whole. If chrome cannot be separated from an app-owned element under this rule, treat the pair as blocked rather than masking the overlap. Cutouts, inset offsets and app placement are profile geometry, not a blanket exclusion.
4. No keyboard, permission sheet, in-app timer/waveform/transcript, animated content, logos, glyphs, focus rings, amounts, cards, clipping or app chrome may be masked by this proposal. Capture OS-owned overlays as separate state evidence, then compare the unobscured app against its own approved checkpoint. Do not change masks after seeing a failure; any exception requires independent inspection and approval before use.

### Normative pixel decision and overrides

Decode both lossless PNGs into the same opaque 8-bit sRGB RGB representation with deterministic, recorded color-profile handling. Reject incompatible captures or undeclared transparency (no implicit background compositing). No pixel resampling or per-image alignment. For unmasked pixels only, compute `d(p) = max(|R_native−R_golden|, |G_native−G_golden|, |B_native−B_golden|)`. A pixel counts as in tolerance iff **every** channel is within 12 inclusive. Define `N = W×H − |union(mask rectangles)|` and `K = count(unmasked pixels where d(p) ≤ 12)`. Pass the numeric criterion iff `N > 0` and `100×K ≥ 98×N`, without rounding. Report raster dimensions, masked count, `N`, `K`, `N−K`, percentage and diff; SSIM may be reported with method/region for diagnosis only. Exactly 12 passes a pixel, 13 in even one channel fails it; exactly 98% passes the numeric criterion. The mask is not counted as either passing or failing pixels.

Regardless of score: verify exact tokens, fixed geometry within ±2 logical units and, after font approval, text baselines within ±4 logical units; preserve hierarchy, component order, spacing and label legibility across widths. A wrong amount/currency/sign, misleading draft/paid/booking status, wrong action/destination/state, wrong scope, hidden or clipped content, overflow, unapproved glyph/layout change, inaccessible target or wrong direction fails even with a perfect score. RTL must mirror logical order/disclosure/month navigation while preserving meaning; isolate amounts, currencies, dates and mixed Arabic/Latin runs rather than reversing digits. Verify logical VoiceOver/TalkBack focus, localized names/roles/selection/state, modal focus return, accessible field errors and status announcements, non-color cues, AA contrast, 48 logical-unit hit targets and 200% text with reachable primary actions and no truncated money. Provide calendar/chart list or text alternatives and verify keyboard/manual fallback, offline/denied/error/cancel behavior, draft preservation, and pending confirmation/idempotency under BR-19. Test P0 state coverage, no critical/high defects or unapproved diffs, and require independent human review of screenshot pairs; the percentage alone never closes a gate.

## Handoff boundary

Reference inspection and public provenance checks are documentation evidence. The platform writers delivered the proposed [iOS 18 symbol map](IOS_ICONS.md) and [Android 14 symbol map](ANDROID_ICONS.md). Delivery does not establish which symbols and variants actually resolve and render in a native build, how they behave in RTL, or whether the owner accepts the mappings. Those checks and approvals remain pending, as do decisions on ambiguous/deferred slots; licensed package/registration and glyph/weight proof; approved state designs, available native profiles and measured mask manifests; separate approved native goldens; actual native screenshots/diffs, real-device and accessibility tests; and independent UX re-review of this revised wording. No screenshots were generated and no product, G0 or release gate is claimed passed.

- Local evidence: full `gh issue view 16 --repo ayaziz/ezeeflow --json body,title,state,url,comments` exited 0; `py -3.12 scripts/agent_sync.py check` and `py -3.12 scripts/orchestrate.py verify work/UI-001-work.json` exited 0 before/after the proposal. Public GitHub API tree/contents and license GETs exited 0. Read-only publication comparison found no backlog/task-prompt diff from the pin. The protected-source Git diff check and the proposal's local-link, unique-key, route-coverage and whitespace checks exited 0.
- Intake diagnostics: the proposal directory was absent before writing; the initial gallery-line split hit a PowerShell operator error and the first DOCX text preview hit console encoding. Both reads were retried successfully without source changes.
- Rework scope: only the handoff wording in this file. UX-designer writer released to the parent orchestrator. Next: independent UX re-review at the exact revised result; the orchestrator owns that handoff and result packet.
