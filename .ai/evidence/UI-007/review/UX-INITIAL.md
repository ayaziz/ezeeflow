# UI-007 independent UX review — changes required

**Witness:** `ux-reviewer` `f28429f4-08c1-44a1-83f1-d8b44cb6e17f`, separate context. **Revision:** `cb0d7c047db66521733d2ec04904ab48987e0907` from `edcdf51afe99c14dbec35ac4afdc57f3adc1066a`. **Review packet:** `610714bef506c98508071f434f98497da395982f6151390ca1084d3cc1a0f900`. The orchestrator transcribed the read-only witness's findings.

| Severity | Path and finding |
| --- | --- |
| Medium | `STATE_BRIEFS.md`, S08/S09 and X08: concrete occupancy-exclusion and yield-basis disclosures are in pending X08. Specify what is visible and spoken for separately dated ready metrics with X08 disabled. If proper context cannot be presented, gate the affected production metric rather than permitting a bare percentage. No new controls or layout decision. |
| Medium | `FINANCIAL_EXPECTATIONS.md` §A / `STATE_BRIEFS.md` X08: specify remaining unearned advance after earned-rent recognition: `500000` before first completion, `150000` after first, `0` after second. Recognition creates no cash and does not change already-allocated outstanding. Align with D14 and the “Earn rent” domain example, without adopting a production schedule. |
| Low | `FINANCIAL_EXPECTATIONS.md` §D: add a separate BR-08 cancellation vector for a confirmed unpaid, unstarted stay; release booking nights subject to independent blocks, cancel the unpaid obligation, and do not claim any cash movement or earnings. A proposed refund is not settlement. Do not assume a fee or refund entitlement. |

Original S08/S09 content order, six destinations or explicit unavailable behavior, focus and scope patterns, X07 review boundary and X08 context isolation were supported. Manual arithmetic matched EGP 1,000 net cash; 16,500 earned NOI; 12,500 property and 15,500 portfolio outstanding; 8.4% yield; and 5/10 realized versus 3/12 forecast occupancy. Missing inputs, zero denominator, genuine zero, staleness and currency mismatch were distinct.

**Still deferred:** Metric entry, row value semantics, overflow and parent selection, Expenses/Guests/Documents, receipt requirements and X07/X08 visual and freshness choices stay pending. D06/D13/D14 are not reopened.

**Evidence limits:** Witness used read-only source comparison and manual arithmetic; no shell, Git/remotes, writes or hash recomputation. Orchestrator profile/packet, whitespace and protected-path checks exited 0. No app, native screenshot, visual diff, accessibility or device proof. Fix the scoped findings and independently re-review a new exact revision before closure.
