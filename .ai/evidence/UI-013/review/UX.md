# UI-013 independent UX re-review — specification accepted

**Witness:** `ux-reviewer` `96d91dbb-2ac9-42a8-918a-f3dfce4087a3`. **Candidate:** `c8be24fb244df4f7bb59f7e8fc6e278ea9a554e8`, reworking `28a770eee2dbe1f6b4fea6ee95f1e1cd63c280fe`. **Review packet:** `a36da0126bb9618df44e1bcc568d9b29ada42a61c4537b654765be8e43c2cc27`. Orchestrator transcribed the separate witness's outcome. All six [initial findings](UX-INITIAL.md) are resolved, with no blocking regression.

| Route | Independently verified correction |
| --- | --- |
| S12 | `MATRIX.md:41`, `IOS.md:22`, `ANDROID.md:28` distinguish a fresh eligible partial-refund remainder from reversal/ineligibility. Bilingual receipt capacity and obligation outstanding are independent; exceeding either blocks the command without quiet capping or a new receipt. |
| S03, S05/X05, S12 | `MATRIX.md:22,32,34,41,65`, `IOS.md:11,22`, `ANDROID.md:17` distinguish Back from cancellation. Same-continuation re-entry focuses status before actions; no fresh Confirm, and supported retry uses exact scope, ID and canonical payload. S03's posting reference is not a cash receipt. |
| S02 | `MATRIX.md:31`, `IOS.md:21`, `ANDROID.md:25` distinguish no usable speech from terminal extraction failure in EN/AR. Discard audio, create no draft and preserve prior correction draft. Only supported manual recovery or fresh explicit attempt. |
| S20/S21 | `MATRIX.md:59–60,72–80`, `IOS.md:24`, `ANDROID.md:29` cover notice and both effective restriction cases on both surfaces in EN/AR, identifying the capability, scope and surviving verified grant if any. Retain data and basic manual finance/read/export. No new date, checkout or charge. |
| X10 | `MATRIX.md:70,82–87`, `IOS.md:26`, `ANDROID.md:31` distinguish future disclosure from authoritative completed local stop, with source/scope, intake, in-flight and unpublished results. Opening/Cancel changes nothing; no OS permission change, deletion or remote effect is implied. |
| S06 | `MATRIX.md:35`, `IOS.md:22`, `ANDROID.md:26` test actual and announced Payments selection when the shell is present; the frozen Home highlight is preserved and unresolved. |

All three acceptance criteria pass at specification scope: 25 bilingual route rows (13 protected references, 12 contract-only), isolated money/date/IDs, focus and announcements, 48-unit targets and 200% reflow **as future test requirements**, and distinct design versus native/device evidence. Parked routes are excluded. iOS 18 / Android 14 and the D06 98%/RGB threshold remain unchanged. S10/S11 deposit wording and balance remain an owner visual decision: EGP 17,500 due on an unverified declaration, EGP 12,500 only after a separate verified eligible receipt is allocated once.

**Evidence limits:** Witness independently used file reads, search and source-to-proposal walkthrough only. Orchestrator separately checked actual revision, protected paths, 25 rows, 83 relative-file links, release hashes, profile/package/baseline and packet reconstruction (exit 0). No witness shell/Git/remote commands, native run, owner signoff, platform baseline, device or G0 pass.
