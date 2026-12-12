# UI-008 independent UX re-review — recommend acceptance

**Witness:** `ux-reviewer` `16e8b8b5-90b4-477a-8b49-9ebd75f5f96a`, separate context. **Revision:** `0cd40f12aebaa6bbf1c7f020a01629ef23af8044` from `6629d19ae23fb8c8222f955623257f3d1d4b3795`. **Review packet:** `298a4a1c5196d61045ad256129f71a3cc6b02e6d1d9407d154f1d8ab8df5b301`. The orchestrator transcribed the read-only witness's findings.

| Original finding | Resolution |
| --- | --- |
| Medium — S10 draft vs. settlement | MONEY-01/02 and the brief place both deposit slots and visible/spoken EGP 17,500 before Confirm. After Confirm observe the authoritative obligation and scoped S11; one eligible allocation in separately gated S12 leaves EGP 12,500 without posting cash twice. The settled S10 column is comparison-only, not a destination, second Confirm or S12 launcher. “By this action” qualifies the no-payment wording in both languages. |
| Medium — no automatic refund when a payment exists | CANCEL-03 has a verified EGP 5,000 advance and allocation. Explicit synthetic terms waive EGP 2,000 unpaid and propose a single EGP 5,000 refund marked not issued. Cancellation and replay preserve receipt, journal and allocation history; no outgoing cash, refund, reversal or message. Later recording requires separate review and verified settlement. CANCEL-01/02 preserve the unpaid, draft, unresolved and checked-in distinctions. |
| Low — scoped success and replay | Visible and spoken authoritative outcomes identify the same booking reference and scoped unit on success and replay. Announce once when first known; replay remains readable without a duplicate alert. No new route, receipt or Undo. |

**No regression observed:** Direct booking still needs no quote, linked terms and version are rechecked atomically, and the same scoped timeline/list distinguishes overlap from unblocked adjacent turnover. X06 remains route-only; selected future unsettled edits do not rewrite history. No further specification changes requested.

**Pending separately:** S10 visible and spoken wording and balance presentation; S11 overflow and list/status affordances; manual, Business and cancellation entry/presentation; X06 entry, visuals and actual lease terms; explicit fee/refund and any later hold configuration.

**Evidence limits:** Witness used reads, searches and manual EGP arithmetic. Orchestrator profile sync, packet verification and whitespace/protected-path comparisons exited 0; witness did not rerun commands, recompute hashes, independently verify Git, or use remotes. No runtime, screenshots, accessibility or device proof. Proposal acceptance under delegated routine closure only, not owner approval or any feasibility/visual/release gate pass.
