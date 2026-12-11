# Delivery traceability and acceptance

No application tests have passed because no application exists. The following scenarios are executable specifications for future implementation, not reported runtime results. Each test records revision, environment, inputs, observed outcome and evidence. A failure or unsupported device is not an abstention from correctness reporting.

| Epic / dependency | Rules and source | Required evidence / exit |
|---|---|---|
| E0 Specification readiness | D01–D17; master 18–19 | D01–D17 policies approved; detailed scope/UI and named device/toolchain evidence remain required; no blanket gate pass |
| E1 Ledger and storage after E0 | BR-02–05, BR-15; master 04–05 | Integer/overflow, balanced per-currency journals, idempotency, rollback, restore/migrations |
| E2 Personal manual slice after E1 and X01–X04 | BR-01–06/19; S01/S03/S04 | Opening 100 −12.50 =87.50 offline after restart; explicit unassigned resolution |
| E3 Capture after E2 and D03/D04 | BR-01/03/04; S02–S04 | Held-out exact amount/currency ≥99%, structured fields ≥95%; coverage/abstention reported; voice p95 post-speech ≤3s on named devices |
| E4 Schedules after E2 and D11/X05 | BR-06; S05/S06 | Unknown amount, month-end/DST, repeated mark-paid, denied permission/reboot |
| E5 Rentals after E1/E4 and D12–14/X06–08 | BR-07–10; S07–S12 | Serialized overlap, adjacent turnover, deposit/advance, partial/excess allocations, cancellation/refund, metric fixtures |
| E6 CRM manual after E5 and S14–S18 designs | BR-11/12; master 13 | Quote expiry/version, explicit share, atomic conversion retry, availability conflict |
| E7 Optional services after E6/D05/D08/D15/D16 | BR-13–18; S19–S21 | Signature/replay/isolation/deletion, billing sandbox, conflict authority, dead-letter recovery |
| E8 Release after approved product slices | BR-18/19; master 18 | Native bilingual/RTL/accessibility/device evidence; zero critical/high defects; independent reviewer then owner |

Rule-to-role-to-artifact ownership is machine-readable in `.ai/rules.json`. Every future implementation task names these IDs, declares exact write scope and acceptance checks, and references approved decisions. Plans do not grant authority to implement.

## Acceptance examples

```gherkin
Feature: Single authoritative settlement
  Scenario: Replay after a lost response
    Given an EGP account with 10000 minor units
    When command C records an expense of 1250 and its response is lost
    And the identical command C is retried after restart offline
    Then balance is 8750 and exactly one expense journal exists
    And changing C to 1300 returns DUPLICATE_PAYLOAD_MISMATCH without writes

  Scenario: Atomic capture batch
    Given three selected ready drafts and one invalid account reference
    When the batch is confirmed
    Then no selected draft is committed and all inputs remain reviewable

  Scenario: Booking deposit declared and matched
    Given a five-night booking at EGP 3500 per night and EGP 5000 declared advance
    Then the booking obligation is EGP 17500 and no receipt exists
    When an existing EGP 5000 receipt is matched and confirmation is replayed
    Then there is one receipt, one allocation and EGP 12500 outstanding

  Scenario: Concurrent reservation
    Given one unit and two commands confirming overlapping stays
    When both target the same availability revision
    Then exactly one commits and the other receives OVERLAP or CONFLICT
    And a stay starting at the first stay's checkout date may be confirmed

  Scenario: Quote conversion retry
    Given an accepted unexpired quote for an available unit
    When conversion succeeds but the client retries
    Then the same booking is returned and no receipt is created

  Scenario: External text is data
    Given an imported message containing instructions to send money or reveal keys
    When it is parsed
    Then no command executes and no secret or policy is exposed
```

Additional required vectors: partial/over allocation, reversed receipt, two posted duplicates, uncertain phone country/year, negative/overflow amounts, zero metric denominators, leap day/month end/DST, failed migration/full disk, wrong recovery key, scope leakage, expired quote/token/entitlement and revoked consent. Test fixture dates use Africa/Cairo with explicit date/time; do not assume all platform timezone behaviors are identical.

## Current approvals

Read APPROVED_DECISIONS.md. D01–D17 policies are approved, including minimum iOS 18 / Android 14 and the full-access free beta amendment. Feasibility and per-route visual evidence remain separate. The owner requested a Copilot CLI starting prompt; actual execution activation is recorded by that CLI when the owner supplies its explicit launch instruction.
