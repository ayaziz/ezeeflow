# UI-011 privacy boundary review

## Initial review — changes requested

**Witness:** `security-reviewer` `1a513ae8-22fd-4445-979c-05d9b8d1cc9f`, separate read-only context. **Revision:** `99b982087af9810a01aee48ad0cb7f7458ec8648` from `27029f9145ef227a4b7f1d47df2c2475ed1bc80e`. **Packet:** `550df1e68fd95fc6e25267368f60a14a474390cf6e92260004598bc63a0f2454`. The orchestrator transcribed the witness's findings. These are specification gaps, not observed runtime failures. This does not replace formal UX review.

| Severity | Finding |
| --- | --- |
| Medium | `TRANSPORT_EXPECTATIONS.md:23–24,28`: specify observable rejection of unprotected transfer and operations outside the caller's least permissions. Keep credentials out of diagnostics, packets, CI and fixtures. Require a protected rotation and invalidation path before activation, without choosing a key store, provider or rotation interval. Master §§13–14 and BR-15 govern. |
| Medium | `STATE_BRIEFS.md:32–34` and `TRANSPORT_EXPECTATIONS.md:25,27`: extend the stop race to content already pulled before stop or loss of workspace authority. It must not create or reveal a new connector draft or success status when authorization is no longer current. Existing reviewed records are not implicitly deleted; allowed status and cleanup cannot resume ingestion. Pending queue disposition remains open. |
| Low | `STATE_BRIEFS.md:32,45–46` and `TRANSPORT_EXPECTATIONS.md:25–27`: distinguish acknowledged transfer, expiry and independently confirmed raw deletion. Provide a scoped, content-free visible/spoken deletion outcome. Do not report unconfirmed deletion as success or add a delete action, route or retention period. |

The witness confirmed proposal coverage of offline selected input independently of the connector, unverified versus ineligible, scoped consent and authorization, no history or scraping, signature-before-routing and scope checks, encrypted durable intake, deduplication, distinct acknowledgements, bounded retry and no resurrection. D16 deletes acknowledged delivered raw content and caps undelivered raw at seven days with visible failure. No private diagnostics or notification content, instruction execution, quote advancement, posting, settlement, automated reply or send.

**Checks and limits:** The witness verified profile sync and packet before and after; work-base, product-source and UI-010 ancestry; protected-path, frozen prompt, UI-010 proposal and whitespace comparisons; and article/backlog hashes (exit 0). Bare `python3` sync lacked `tomllib`; Python 3.12 passed. The witness checked only the frozen local issue mirror, not GitHub. No runtime, device or live eligibility/consent/delivery test. Separate approval/evidence remains for official account eligibility and terms, provider and remote enforcement, legal/pilot and retention questions, disclosures, pending-queue and non-commit acknowledgement policy, S19 visuals and D06. G0 remains pending.

## Re-review — findings resolved

**Witness:** same independent privacy context. **Revision:** `45e282f2b75b1d8cb757de58e18dddd0f4b72ac1`. **Packet:** `2503c82d5977ece5b6cb79adcb7977a37a695b5367188405a4ce763f77cd14c1`. All three initial findings are resolved at specification scope; no further privacy rework requested.

| Initial finding | Resolution |
| --- | --- |
| Medium — transport and credentials | T6 requires encryption in transit and at rest, no fallback for unprotected transfer, per-operation least privilege, and protected rotation/invalidation without widening access. No credentials in diagnostics, packets, CI or fixtures. No provider or rotation interval chosen. |
| Medium — stop after pull | S19 and T7 recheck at creation and publication. Confirmed local stop or loss of current authority blocks new drafts, disclosure and success even while remote enforcement is unconfirmed. Existing reviewed records are not implicitly deleted; visibility remains scoped. Cleanup or status cannot restart ingestion. |
| Low — raw deletion status | S19 and T8 distinguish acknowledgement, expiry and independently confirmed raw deletion. Unknown is unconfirmed. Visible and spoken English/Arabic status is authorized-scope and content-free. No new delete action or retention period. |

The witness confirmed the three criteria and eight original vectors are unchanged, including offline manual input, scoped opt-in and isolation, retry/retention bounds, no resurrection and no automated reply or eligibility claim. Profile sync and packet verification before and after, article/backlog hashes, ancestry, frozen prompt, protected scope, original-vector and whitespace comparisons exited 0. No files edited by the witness; no remote, real-data, runtime or device checks. Activation, G0, terms, retention and visual gates remain open. Formal UX review still applies to the same proposal revision.
