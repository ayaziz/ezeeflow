# UI-008 independent UX review — changes requested

**Witness:** `ux-reviewer` `16e8b8b5-90b4-477a-8b49-9ebd75f5f96a`, separate context. **Revision:** `5e9d405e758db4eba7bdd1e89f5a521d36a48460` from `6629d19ae23fb8c8222f955623257f3d1d4b3795`. **Review packet:** `fd08902bcdaa5a2144c0f395f11faedb531eae73160a721f804d020505fb635e`. The orchestrator transcribed the read-only witness's findings.

| Severity | Path and finding |
| --- | --- |
| Medium | `STATE_BRIEFS.md` S10 Deposit conflict and `ACCEPTANCE.md` MONEY-01/02: observe both S10 deposit slots and outstanding before Confirm. After Confirm observe the authoritative obligation and S11 collection activity, then the separately gated S12 match contract. Keep the settled S10 column only as a comparison, not a post-confirmation destination or second Confirm. Scope the English no-payment copy to “by this action”, matching Arabic. |
| Medium | `ACCEPTANCE.md` cancellation: add a separate eligible pre-check-in example with an existing verified receipt/allocation and explicit synthetic terms yielding a proposed refund. Cancelling and replay must preserve receipt/journal/allocation history, not send money, reverse a receipt, execute a refund or send a message. Any refund recording is a separate reviewed action after actual settlement. No new default, entitlement or entry. |
| Low | `STATE_BRIEFS.md` success and cancellation, `ACCEPTANCE.md` booking/cancellation outcomes: assert that authoritative success and replay show and speak the booking reference and scoped unit, as in accepted UI-002 (BR-19). No new route, receipt or Undo. |

On static review, direct and quote-linked paths, authoritative race, same-ID recovery, scoped timeline/list and half-open dates, the frozen bilingual deposit conflicts, integer amounts and the X06 future-only history-preserving edit were supported. The PNG/HTML preserve the S10 deposit row/caption and the illustrative `12,500` also present in S11; `17,500` due on declaration alone and `12,500` after one verified allocation reconcile manually.

**Pending separately:** S10 visible/spoken copy and amounts, S11 overflow/list/status affordances, manual/Business and cancellation entry/states, X06 entry/visuals/actual terms, explicit fee/refund and possible later hold settings. No policy reopening or visual/implementation approval.

**Evidence limits:** Witness used file reads, search, frozen PNG/HTML comparison and manual dates/amounts, not shell, Git/remotes or hash recomputation. Orchestrator profile/packet, whitespace/protected paths and Node vectors exited 0. No native screenshots, accessibility, device or runtime tests. Resolve scoped findings sequentially and re-review the exact revision.
