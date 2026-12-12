# UI-011 independent UX review — changes required

**Witness:** `ux-reviewer` `b163c8ff-2841-4728-aa04-475619c16f38`, separate read-only context. **Revision:** `45e282f2b75b1d8cb757de58e18dddd0f4b72ac1` from `27029f9145ef227a4b7f1d47df2c2475ed1bc80e`. **Packet:** `2503c82d5977ece5b6cb79adcb7977a37a695b5367188405a4ce763f77cd14c1`. The orchestrator transcribed the witness's findings.

| Severity | Finding |
| --- | --- |
| Medium | `STATE_BRIEFS.md:32–38`: the bilingual offline revoke/disconnect confirmation promises intake will stop without qualifying remote intake. Before the user confirms, explicitly show and announce that the local block takes effect on confirmation and remote stop remains unconfirmed whenever it cannot be verified. Retain separate authoritative revoke and disconnect outcomes. Extend `TRANSPORT_EXPECTATIONS.md` T5 to cover both before and after confirmation in both locales. No new action, route or enforcement behavior. |
| Low, non-blocking | `STATE_BRIEFS.md:38,54`: if workspace authority is lost, focus a retained authorized origin or nearest authorized heading as in UI-010. Do not refocus or announce even masked context from the now-unauthorized scope. |

**Acceptance:** Manual selected share/paste independent of optional S19 and unavailable/denied/expired states are met in the written proposal. Consent, queued failure, bounded retry/expiry, stop-after-pull and separately evidenced deletion are specified; criterion 2 needs the confirmation correction above. No automated reply or current eligibility claim is met. No new route, layout, retention decision or D06 exception. The prior privacy re-review is corroboration, not a substitute for UX review.

**Evidence limits:** Witness read local branch/HEAD, files and frozen issue mirror using `view`/`rg`; compared the three criteria to task/backlog/packet. No shell, independent digest reconstruction, remote, runtime or device checks. S19 copy/layout/entry and D06 baselines, provider eligibility/onboarding/pricing and remote enforcement, legal notice/consent, queue disposition and retention remain pending. No closure, activation or owner approval.
