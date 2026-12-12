# UI-009 independent UX review — changes required

**Witness:** `ux-reviewer` `a4f10fe8-c4fc-49eb-b452-9df77aed570a`, separate context. **Revision:** `488489d29207d8d6618c9286c433b1ff66f6739b` from `531825408ba7369f04f3e9d0cfea21191c90ed75`. **Review packet:** `9851a181d93231edb4774597c6d16a142d17ee4b6b2636b01c643cb377f720b2`. The orchestrator transcribed the read-only witness's findings.

| Severity | Path and finding |
| --- | --- |
| Medium | `QUERY_EXPECTATIONS.md` Q14 implies quote checks for a request that identifies no quote. Use a direct priced draft with no quote requirement or inferred Business access, and explicit bilingual check-in and checkout yielding `[2027-01-04, 2027-01-06)`. Keep any linked-quote case separately gated under UI-008. |
| Medium | `QUERY_EXPECTATIONS.md` outbound/privacy gate: “Obfuscate sensitive input in logs” would leave room to log private input. Require non-content diagnostics only; no private utterances, payloads or source fields in logs or agent prompts. D16 remains authoritative. |
| Low, non-blocking | `QUERY_EXPECTATIONS.md` Q08 has an incomplete-set counterexample but no complete multi-property comparison. Add independent synthetic comparable inputs with an expected order and a tie, without borrowing frozen figure values or extending the UI-007 fixture implicitly. |

S12 met the specification-level criteria: separate receipt remainder and due bounds, EGP 40.00 succeeds and 40.01 fails on outstanding rather than receipt capacity, no new cash, audited reversal/refund and same-ID historical result distinct from current. Back does not cancel or resubmit; re-entry focuses status. The S13 read scope, time/basis/freshness, no invented values and route boundaries were consistent apart from the localized findings. The witness compared frozen PNGs, HTML, tokens and approved brand; the state brief introduces neither S04-to-S12 nor an S13 launcher, editor or suggestion action.

**Pending separately:** S12 entry, alternate assignment/reversal, candidate/amount/error/retry placements and exact bilingual balance wording; S13 affordances, parent selection, metadata placement and historical snapshot eligibility; approved native baselines and evidence. D13/D14 runtime reporting and D16 retention/pilot evidence are not established.

**Evidence limits:** Witness used file reads, static comparison and manual arithmetic, not commands, Git/remotes, hashes or file writes. Orchestrator profile/packet, whitespace/protected paths and Node arithmetic exited 0. No app/native screenshots, visual diffs, device accessibility or gate pass. Correct only the query proposal, then independently re-review a new exact revision.
