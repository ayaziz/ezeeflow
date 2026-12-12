# Current delivery scope — CRM parked

The owner's latest delivery instruction narrows the active UI-first iteration:

> I want to park CRM components from Current development Phase, I want it delivered separately, the reason is that I am still trying to assess the fesability of this, take out all UI/backend and other work for CRM and plan it in different iteration, foucs now on the other features

This changes **when**, not approved product policy. Use the [live scope record](../../.ai/state/delivery-scope.json) with the [published baseline](BACKLOG.json). When an issue's frozen prompt differs from the table below, apply this scope to the issue before generating a task packet. Neither this scope nor the historical issue text passes feasibility, new visual, spending, deployment or release gates.

| Published work | Current delivery |
| --- | --- |
| #25 UI-010, #26 UI-011, #38 SVC-001, CRM part of #39 SVC-002 | Park S14–S19, Business CRM entry/import, prospects/contacts, opportunities, quotations, quote-to-booking conversion, CRM follow-ups, customer handoff/messaging and WhatsApp connector/transport. No prototypes, implementation, tests, designs or approval requests for them in this iteration. Historical review evidence is not a current dependency. |
| #28 UI-013 | Review English/Arabic and accessibility for S01–S13, S20–S21 and X01–X10. Dependencies: UI-005, UI-006, UI-009 and UI-012 only. Record S14–S19 as excluded, not as uncovered current routes. Keep the three criteria, with “every route/state” meaning the current scope. |
| #29 UI-014 | Storyboards: first expense, rent collection and **direct rental booking without a quote**. Same accessibility, cancel, denied, offline, failure and retry expectations. Depends on UI-013. No inquiry-to-booking story. |
| #30 UI-015 | Visual decision packet for the current non-CRM routes only; keep approved S01–S13 untouched and exclude CRM, connector and quote-backed variants. Depends on UI-014. |
| #31 APP-001, #33 APP-003, #36 INT-002 | No CRM entry, placeholder, Business capture wiring, or quote-backed booking fixtures/commands. Keep the preserved navigation and references, direct booking, stays/leases, guest details necessary for direct booking, deposits, deterministic allocation and rental metrics. APP-001 presentation writes are confined to the proposed platform `Presentation/Shell/` paths; any build/bootstrap paths must be scoped separately once the toolchain is known. |
| #34 APP-004 | Future native **settings, privacy, recovery and entitlement presentation only**: S20/S21/X09/X10 under proposed platform Settings paths. Maintain honest availability, the free beta, and no checkout or unverified grants. Depends on APP-003 and UI-012. No CRM or connector presentation. |
| #39 SVC-002 | Optional **reservation sync/authority only**, after INT-002 and separate D08/D16 evidence and owner activation. `optionalServices/Sync/` only. No SVC-001 dependency, CRM ingestion, provider transport or paid provisioning. Core single-device operation does not depend on sync. |
| #41 REL-001, #42 REL-002 | Verify and release-review only the selected non-CRM scope. REL-001 requires INT-002 and INT-003, not SVC-001. Retain all applicable privacy, bilingual, build, device and owner gates; exclude unproven optional capabilities rather than claiming a pass. |

Personal manual capture and explicit share/paste remain local financial paths, not customer intake. Settings, encrypted backup/recovery, scoped consent and redaction, existing data/read/export, and D07/D15 beta and entitlement boundaries remain. No CRM affordance is activated by beta or by showing an unchanged reference fixture. D01–D17, iOS 18 / Android 14, and existing source artwork, tokens and goldens are unchanged.

## Separate CRM iteration — after feasibility

1. **Feasibility and scope decision.** Owner assesses whether to proceed. Before activation, establish expected workflow, approved scope, privacy/retention and operating constraints. Connector eligibility, onboarding, consent, cost and proof are separate from manual CRM. There is no calendar or activation commitment.
2. **Native design and presentation.** Reuse the historical proposals only after rechecking current source and obtaining owner-approved S14–S19 visuals and platform evidence. Deliver manual CRM first: selected intake, scoped identity, opportunity, quotation and follow-up. Integrate against verified direct booking and ledger contracts; conversion remains atomic and does not create a receipt.
3. **Optional official connector last.** Only if authorized and eligible, separately validate consent, isolation, retention, retry, delivery and disconnect. No autonomous responses, personal scraping, purchase or messaging is authorized. Use a separate release decision and evidence scope.

Accepted [manual CRM](https://github.com/ayaziz/ezeeflow/tree/8e45dc95d48cefa62c13d82ff9ad9f00e2ac0d03/docs/ui-proposals/crm) and [connector](https://github.com/ayaziz/ezeeflow/tree/0f87ae5c76a156c2618deda8dedd0d647102c5c1/docs/ui-proposals/connectors) proposals remain recoverable at their reviewed commits. The current branch retains original findings and review records, not the five CRM-only proposal files. No production CRM code was present to remove.
