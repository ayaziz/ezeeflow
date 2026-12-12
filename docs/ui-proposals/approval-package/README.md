# UI-015 · Non-CRM visual approval package

**For owner review — no new visual approval.** [#30](https://github.com/ayaziz/ezeeflow/issues/30) · F05 / M2 · [owner scope notice](https://github.com/ayaziz/ezeeflow/issues/30#issuecomment-7650528862) · [current delivery](../../plan/CURRENT_DELIVERY.md). `UI-FIRST-01-NON-CRM` covers S01–S13, S20–S21 and X01–X10. Historical S14–S19, quote-backed CRM and connector/WhatsApp entries are parked. Frozen specimens may still show the historical Business entry; it is excluded, including as a placeholder, and is not a decision requested here.

1. [Visual decisions](VISUAL_DECISIONS.md) — exact owner questions, before/after references to prepare, missing entry/state visuals, and what must be frozen for fonts, icons, masks and platform goldens.
2. [Native handoff](NATIVE_HANDOFF.md) — future app slices and prerequisites, G0 blockers, and how to capture and record iOS/Android evidence. It is not authority to start app work.

## Preserved S01–S13 references

The baseline is the [selected source at `5bde0a630662a2a114a9588abed92f774e7e8ae8`](https://github.com/ayaziz/ezeeflow/tree/5bde0a630662a2a114a9588abed92f774e7e8ae8), including the [master DOCX](https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/product/ZeeFlow_Master_Product_Blueprint_v1.1.docx), [baseline SHA-256 manifest](https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/MANIFEST.json) and [pinned gallery HTML](https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/reference.html). The gallery links below open the matching sections of the byte-identical local HTML when rendered as a page. See the [master text, especially §§10, 15 and 18–19](../../product/MASTER_BLUEPRINT_TEXT.md), [BR-19 screen specifications](../../spec/SCREEN_SPECIFICATIONS.md) and [native contract](../../design/UI_IMPLEMENTATION_CONTRACT.md).

Every PNG/HTML pair is an **immutable approved source reference for preservation**, not a native golden. The linked briefs were accepted as specifications; their new state treatments are **proposed, not approved visuals**. Retain both sources when they disagree; do not normalize or mask away a discrepancy. No replacement images are included.

| Route | Pinned PNG | Gallery anchor | Accepted brief and visual decision impact |
| --- | --- | --- | --- |
| S01 Home | [PNG][s01-png] | [#S01](../../design/reference.html#S01) | [Home states](../home-spaces/STATE_BRIEFS.md#proposed-states-within-existing-slots): scoped balance and activity states, no added cards. |
| S02 Voice capture | [PNG][s02-png] | [#S02](../../design/reference.html#S02) | [Voice capture](../capture/STATE_BRIEFS.md#s02--foreground-voice-capture): permission, interruption, offline and manual recovery treatments. |
| S03 Capture review | [PNG][s03-png] | [#S03](../../design/reference.html#S03) | [Capture review](../capture/STATE_BRIEFS.md#s03--typed-capture-review): V03 iOS selector construction; the frozen mixed specimen does not define a picker or default. |
| S04 Smart Inbox | [PNG][s04-png] | [#S04](../../design/reference.html#S04) | [Inbox exceptions](../capture/STATE_BRIEFS.md#s04--smart-inbox-exceptions): decide visible and spoken treatment of “Auto-recorded,” “Automatically recorded” and “Merge transactions.” No automatic posting: merge only two uncommitted drafts; posted duplicates require a separate reviewed correction. No implied S12 shortcut. |
| S05 Payment draft | [PNG][s05-png] | [#S05](../../design/reference.html#S05) | [Payment draft](../payments/STATE_BRIEFS.md#s05--payment-draft--مسودة-دفعة): schedule preview and denied-notification recovery. |
| S06 Payments | [PNG][s06-png] | [#S06](../../design/reference.html#S06) | [Payments](../payments/STATE_BRIEFS.md#s06--payments--الدفعات): V02 preserves the frozen Home highlight; Payments is the actual selected destination, and its visible treatment needs approval. |
| S07 Your spaces | [PNG][s07-png] | [#S07](../../design/reference.html#S07) | [Spaces order and scope](../home-spaces/STATE_BRIEFS.md#preserved-order-and-scope): current-space selection and scoped Rental return; no Business entry. |
| S08 Rental portfolio | [PNG][s08-png] | [#S08](../../design/reference.html#S08) | [Rental portfolio](../portfolio/STATE_BRIEFS.md#s08--rental-portfolio--محفظة-العقارات-المؤجرة): how to distinguish ready and unavailable metrics while X08 is disabled. |
| S09 Property detail | [PNG][s09-png] | [#S09](../../design/reference.html#S09) | [Property detail](../portfolio/STATE_BRIEFS.md#s09--property-detail--تفاصيل-العقار): decide imagery and treatment of the header marker, visible in both assets despite the inherited portfolio note. No menu is implied. Keep all six slots in order; unresolved slots need an accessible unavailable treatment, not a dead button or redirect. |
| S10 Booking draft | [PNG][s10-png] | [#S10](../../design/reference.html#S10) | [Booking draft](../reservations/STATE_BRIEFS.md#s10--booking-draft): V01 deposit wording/amounts, plus direct-booking exception states. |
| S11 Reservations | [PNG][s11-png] | [#S11](../../design/reference.html#S11) | [Timeline and accessible list](../reservations/STATE_BRIEFS.md#s11--reservations-timeline-and-accessible-list): V01 collection values. For V04, both frozen assets show the header marker; the inherited HTML-only premise in UI-008/UI-013 is mistaken and those inputs remain unchanged. Decide a non-actionable treatment, not an action or menu. Separately decide the same-route accessible list with equivalent data and scoped return. |
| S12 Payment match | [PNG][s12-png] | [#S12](../../design/reference.html#S12) | [Payment match](../matching-ask/STATE_BRIEFS.md#s12--payment-match--مطابقة-الدفعة): no approved entry; distinguish received, allocatable and outstanding amounts. |
| S13 Ask ZeeFlow | [PNG][s13-png] | [#S13](../../design/reference.html#S13) | [Ask ZeeFlow](../matching-ask/STATE_BRIEFS.md#s13--ask-zeeflow--اسأل-zeeflow): V05 suggestions and HTML-only editor/mic and overflow imply no interaction or entry. |

**Decide settlement first (V01).** An unverified EGP 5,000 declaration leaves EGP 17,500 due on S10/S11; booking confirmation does not record a payment by that action. EGP 12,500 is due only after a separate verified, eligible EGP 5,000 receipt is actually allocated to that obligation. Keep the frozen depiction intact; it is not the declaration-state test oracle. The exact visible and spoken EN/AR correction, including the S12 impact, is deferred to the [owner decision sheet](VISUAL_DECISIONS.md#1-decide-how-to-resolve-preserved-reference-discrepancies).

## Route-only proposals — no approved image or entry

These are scoped briefs, not launchers, mockups or approved native treatments. Any described entry is a proposal or contract relationship only. Leave unapproved entries unexposed.

| Route | Accepted route/state brief | Decision focus |
| --- | --- | --- |
| S20 Subscription | [Subscription](../settings-commercial/STATE_BRIEFS.md#s20--subscription) | Manage plans and grant states. Beta is free full access across implemented capabilities, with no initial fixed expiry or payment required; no checkout. |
| S21 Settings | [Settings](../settings-commercial/STATE_BRIEFS.md#s21--settings) | Settings origin and scoped storage, privacy, access and export rows. |
| X01 First launch | [First launch](../personal-foundation/WIREFRAMES.md#x01--first-launch) | Local setup, language/privacy and no-account continuation. |
| X02 Accounts | [Accounts and account resolution](../personal-foundation/WIREFRAMES.md#x02--accounts-and-account-resolution) | Contextual account setup and return to any retained draft. |
| X03 Activity | [Activity and entry detail](../personal-foundation/WIREFRAMES.md#x03--activity-and-entry-detail) | Activity origin, provenance and correction treatment. |
| X04 Manual capture | [Manual capture to review](../personal-foundation/WIREFRAMES.md#x04--manual-capture-to-s03-review) | Manual entry, errors and retained draft into S03; no posting here. |
| X05 Payment detail | [Payment detail](../payments/STATE_BRIEFS.md#x05--payment-detail--تفاصيل-الدفعة) | Obligation entry, separate due/paid/outstanding and link-existing vs new payment. |
| X06 Lease | [Lease](../reservations/STATE_BRIEFS.md#x06--lease-routestate-brief-only) | Scoped lease entry, term and dues; no new S09 tile. |
| X07 Maintenance | [Maintenance and capital improvements](../portfolio/STATE_BRIEFS.md#x07--maintenance-and-capital-improvements--الصيانة-والتحسينات-الرأسمالية) | Scoped maintenance entry and operating vs capital review. |
| X08 Returns | [Returns and metric detail](../portfolio/STATE_BRIEFS.md#x08--returns-and-metric-detail--العوائد-وتفاصيل-المؤشرات) | Exact scoped metric entry and text equivalent; no inference from neighboring art. |
| X09 Import/restore | [Import/restore](../settings-commercial/STATE_BRIEFS.md#x09--importrestore) | Staged recovery, conflict and interruption; prove preservation before restore. |
| X10 Privacy/permissions | [Privacy and permissions](../settings-commercial/STATE_BRIEFS.md#x10--privacy-and-permissions) | Scoped entry; distinguish disclosure from completed local stop. |

## Approval and evidence

- **Policies are already approved.** No separate D01–D17 reapproval. D01: SwiftUI on iOS 18 and Compose on Android 14. D17: preserve the [exact owner-approved logo](../../brand/ZeeFlow_Approved_Logo.png) and S01/S13 branding-only corrections under the [brand contract](../../brand/BRAND_CONTRACT.md); [tokens](../../design/tokens.json) and existing goldens stay unchanged. D06: at least 98% of unmasked pixels with each RGB channel delta ≤12; SSIM is diagnostic only. Semantic, accessibility, wrong-amount and clipping failures override the score.
- **Approve exact variants, not this index.** An owner disposition must identify each decision/route/state, applicable platform/locale/profile, exact revision and old/proposed reference hashes, reason, affected tests, visible/spoken behavior and focus, with explicit approval or deferral and its source. A scoped deferral leaves the affected UI blocked. Use the [visual policy](../foundation/VISUAL_POLICY.md) for proposed fonts, license checks, empty-by-default masks and golden rules; review the [iOS](../foundation/IOS_ICONS.md) and [Android](../foundation/ANDROID_ICONS.md) icon maps with their provenance and rendering checks. Proposed choices are not freeze approvals.
- **Witnessed so far:** accepted [navigation contract](../navigation/ROUTE_MAP.md), [UI-013 bilingual matrix](../review-accessibility/MATRIX.md) and [independent specification review](../../../.ai/evidence/UI-013/review/UX.md); [UI-014 storyboards](../walkthroughs/STORYBOARDS.md) and [synthetic acceptance cases](../walkthroughs/ACCEPTANCE.md) for first expense, rent collection and direct booking were [independently accepted](../../../.ai/evidence/UI-014/review/UX.md) at `04d6b2db6e305c127fcbf17114cdcb12d84331fd` and closed at `bec5e2cb52aefaec077cee630f57d23425097e91`. These are specification results, not executed journeys.
- **Still blocked:** no individual missing-state/route visual signoff, platform golden or mask approval, native screenshot pair/diff, native accessibility result, or physical-device proof supplied here. Use [iOS acceptance checks](../review-accessibility/IOS.md), [Android acceptance checks](../review-accessibility/ANDROID.md), the [native evidence checklist](NATIVE_HANDOFF.md#evidence-by-stage) and [remaining evidence/configuration register](../../spec/DECISIONS.md). The [owner launch](../../../.ai/approvals/UI-FIRST-LAUNCH-2026-12-11.json) did not pass [G0 feasibility](../../../.ai/tasks/G0-001.md); device/toolchain readiness is not established by these docs. Application tasks remain blocked pending applicable feasibility proof, exact visual dispositions and fresh scoped app authorization. Spend, paid activation and release remain separate.

**Next:** Have a separate UX reviewer verify the exact assembled UI-015 revision, with findings recorded under `.ai/evidence/UI-015/review/`. Then present the prioritized [decision sheet](VISUAL_DECISIONS.md) to the owner, recording approval or deferral per variant. Use a separately authorized G0 packet to confirm toolchain/device access and gather feasibility evidence. No automatic owner signoff or app start follows from package review.

[s01-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S01.png
[s02-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S02.png
[s03-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S03.png
[s04-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S04.png
[s05-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S05.png
[s06-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S06.png
[s07-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S07.png
[s08-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S08.png
[s09-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S09.png
[s10-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S10.png
[s11-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S11.png
[s12-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S12.png
[s13-png]: https://github.com/ayaziz/ezeeflow/blob/5bde0a630662a2a114a9588abed92f774e7e8ae8/docs/design/screens/S13.png
