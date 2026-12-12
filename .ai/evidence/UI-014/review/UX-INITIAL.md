# UI-014 independent UX review — changes required

**Witness:** `ux-reviewer` `b79d8575-9e50-462b-96a9-134810e79604`. **Candidate:** `e418083aeabc2ecb83e7ca2fe85c35d030dbf1b1` from `b77bced7267a0856f2857bf4039b6306f1e78a0e`. **Review packet:** `6d65a5f979d88eb57db8daa7478a0b318afa3cf5687c2019f7fdc36ea1c40481`. Transcribed by the orchestrator from the separate reviewer; no owner acceptance.

| Severity | Route | Required correction |
| --- | --- | --- |
| Medium | X05 / RENT-02 | `walkthroughs/ACCEPTANCE.md:43` must review the new payment amount and proposed allocation amount separately, as required by `payments/STATE_BRIEFS.md:53`. Recheck both bounds and assert paid/outstanding after the explicit allocation. Do not assume the whole new settlement is allocated. |
| Medium | S10 → S11 / BOOK-F | `walkthroughs/ACCEPTANCE.md:62` allows a false pass if both valid overlapping requests fail. Per `reservations/ACCEPTANCE.md:28` start two otherwise-valid requests with distinct IDs from the same available snapshot and require exactly one commit, with zero losing effects. Keep a separate lost-response case and the UI-008 CAL-01 positive control for unblocked adjacent turnover, not only the blocked case. |
| Low | S10 → S11 / result | `walkthroughs/STORYBOARDS.md:29` and `walkthroughs/ACCEPTANCE.md:57` should include “by this action” / «بهذا الإجراء» inside each visible/spoken specimen saying no payment was recorded. Do not deny an independently recorded receipt. Reference `reservations/ACCEPTANCE.md:42`. |

All three linked non-CRM journeys and 15 exception combinations are present, but source fidelity and the race assertion need correction. First expense arithmetic, separate rent paths and balances, direct Cairo stay and separate verified receipt allocation, scoped focus/continuation, and BOOK-F unknown-result handling are otherwise consistent. The synthetic/no application code criterion is verified at specification scope. No unsupported entry, quote case, connector or customer send was found in the proposals.

**Evidence limits:** The witness used file reads, search and a design walkthrough against the master text companion, D01–D17, live scope, BR-19, UI-002/UI-013 and applicable domain and presentation briefs. No reviewer command exits, native/device tests or DOCX embedded material inspection. The orchestrator separately verified the exact HEAD/worktree, released hashes, full issue/scope, profile/package/baseline, whitespace and packet (exit 0). The frozen S10/S11 deposit discrepancy, new entry/recovery visuals, D06 native evidence and G0 remain open.
