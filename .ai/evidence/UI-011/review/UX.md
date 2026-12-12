# UI-011 independent UX re-review — specification accepted

**Witness:** `ux-reviewer` `b163c8ff-2841-4728-aa04-475619c16f38`, separate read-only context. **Revision:** `0f87ae5c76a156c2618deda8dedd0d647102c5c1` from `27029f9145ef227a4b7f1d47df2c2475ed1bc80e`. **Packet:** `3ef4a96f6eb48e4fec63f1617a55d00a355de02a7e1d3ed9434b2d4ed2860187`. The orchestrator transcribed the witness's recommendation. Both findings are resolved; all three unchanged acceptance criteria are met at specification scope.

| Initial finding | Resolution |
| --- | --- |
| Medium — pre-confirmation disclosure | `STATE_BRIEFS.md:32–38,63` and `TRANSPORT_EXPECTATIONS.md` T5 show and announce in both locales, for both revoke and disconnect, that local intake stops on confirmation and remote stop remains unverified whenever enforcement cannot be proven. Open or Cancel changes nothing. Confirm blocks local intake/publication immediately; separate authoritative remote outcomes require evidence. T7 still bars late drafts and success after stop or loss of authority. |
| Low — focus after authority loss | `STATE_BRIEFS.md:54,63` returns focus only to a retained authorized origin or nearest authorized heading. Former-scope context is neither shown nor announced, even masked or queued for speech. |

The witness confirmed scoped manual offline share/paste independent of S19, distinct unverified/unavailable/denied/expired states, scoped consent with visible revoke/disconnect, bounded retry and D16 expiry, transfer acknowledgement distinct from raw deletion, no automated reply or current eligibility claim, and eleven synthetic transport vectors. The earlier privacy re-review remains evidence for its own candidate; the final UX walkthrough found no regression in its controls.

**Evidence limits:** Witness used file reads, searches and walkthrough only; no independent shell, Git, hashes, remote, runtime or device checks. Orchestrator separately verified the exact HEAD, proposal hashes, profile sync, packet reconstruction, Git whitespace/scope/protected paths, and package and plan checks (exit 0). S19 entry/copy/visuals, D06 platform evidence, operating eligibility, terms and remote enforcement, and consent, retention, pending-queue and non-commit acknowledgement details remain open. No actual connector activation, sending, provisioning or owner gate acceptance.
