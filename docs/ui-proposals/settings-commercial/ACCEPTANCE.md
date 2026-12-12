# UI-012 / #27 — Settings, recovery, privacy and subscription acceptance

**Proposed acceptance only.** These are synthetic cases, not executed product tests or approved copy. Minimums remain iOS 18 / Android 14; G0 is pending. Reuse the released [state briefs](STATE_BRIEFS.md) and [UI-002 route contracts](../navigation/ROUTE_MAP.md#route-inventory): S21 is the context for S20, X09 and X10, not a new global launcher, layout or separate export route. S01–S13, approved brand, tokens and references are unchanged.

## Criteria and traceability

The [task criteria](../../plan/tasks/UI-012.md), in order:

1. Show full-access free beta with no initial fixed expiry/payment, future paid prices labeled research, and distinct beta/complimentary/paid grant states
2. Read/export survive expiry; wrong-key/corrupt import never overwrites live data
3. Consent/revoke/delete/recovery copy has unresolved policy labels

| Criterion / surfaces | Controlling sources | Cases |
| --- | --- | --- |
| 1–2 / S20–S21 | [D07/D15 approved overlay](../../spec/APPROVED_DECISIONS.md), [approved errata](../../governance/APPROVED_ERRATA.md), [BR-14](../../spec/PRODUCT_FLOWS.md#crm-and-entitlements); master v1.1 [§14 scope](../../product/MASTER_BLUEPRINT_TEXT.md#14--domain-integrity--privacy), [§15 routes](../../product/MASTER_BLUEPRINT_TEXT.md#15--ui-extension--anti-drift-controls), [§16 entitlements](../../product/MASTER_BLUEPRINT_TEXT.md#16--commercial-model--entitlements), [§17 research scenarios](../../product/MASTER_BLUEPRINT_TEXT.md#17--founder-economics--scenarios). Earlier trial, paid restrictions and cache/grace assumptions are not beta rules. | G1–G5; brief A/B |
| 2–3 / S21–X09 | D02, master §§14–15, [BR-15 privacy](../../spec/ARCHITECTURE.md#security-and-privacy-requirements), [recovery contract](../../spec/ARCHITECTURE.md#recovery-synchronization-and-operations), [X09/X10 design briefs](../../spec/SCREEN_SPECIFICATIONS.md#missing-design-briefs). | R1–R4; brief C/E |
| 3 / X10 | D16, master §§14–15, BR-15, [UI-011 stop and delivery/deletion distinctions](../connectors/STATE_BRIEFS.md#queue-and-local-review). Reuse distinctions only, not new connector controls. | P1–P4; brief D/E |
| 1–3 / all four | D06 and errata, [BR-19](../../spec/SCREEN_SPECIFICATIONS.md#state-and-interaction-rules), [UI contract](../../design/UI_IMPLEMENTATION_CONTRACT.md), [tokens](../../design/tokens.json), [brand](../../brand/BRAND_CONTRACT.md). | A1; brief E |

## S20/S21 — Grant source and retained access

Use synthetic Workspace A (authorized) and Workspace B (unauthorized), with record `R-01` in A. Run paid cases with beta alone, complimentary alone, and neither; keep the independent grants unchanged in each run. Later paid cases are conditional designs, not an active store flow.

| Case | Given / when | Observable pass |
| --- | --- | --- |
| G1 — Initial beta | Open S21/S20 with beta only and no purchase or receipt. Include one implemented capability available on the device and one blocked by device/support, permission or actual service availability. | Show free access across **all implemented tiers/features**, subject to actual support. Explain the real availability reason, not a tier restriction. No initial fixed expiry date, payment, receipt, payment method, paywall, active checkout or automatic charge. Any reference to future paid prices is marked **research only**, without amounts, live terms or fabricated clock/countdown. Advance notice before restrictions is required; timing and delivery are pending. |
| G2 — Source separation | Compare unpaid beta, explicit valid complimentary grant, and later verified paid grant in the same authorized scope. | Each has a distinct source and consequence. Complimentary is not a purchase, and beta is not a promise of permanent access. A verified paid grant adds only its authorized paid capabilities; do not infer a grant from a receipt alone or claim eligibility or store availability. |
| G3 — Attempt and purchase restore | Compare pending, unverified, confirmed cancel, unknown outcome, no verified purchase found on restore, and later verified purchase restore (including replay). | Only verified results can add paid access. Cancel affects the attempt only; unknown is not cancelled or successful. Verified restore reports the paid source once, never restores user data or consent, and does not duplicate access on replay. No attempt changes other valid grants. |
| G4 — Offline checks, refund and revocation | For the later paid source, compare a correct-scope signed cache within both bounds with verified expiry reached, the approved revalidation bound reached, or a missing, invalid or wrong-scope cache. Compare outage with confirmed refund/revocation. | Honor cached paid authority only while both verified expiry and the explicitly approved revalidation bound permit it. No invented grace or access from an unverified cache. An outage is not a refund, revocation or proof of expiry; a verified event invalidates only the paid authority it affects. No paid result creates or removes an independent beta or complimentary grant. |
| G5 — Retained access | Compare before and after paid expiry/outage, including without an independent grant. Check both S21 status and the scoped command boundary. | `R-01` remains intact, readable and exportable, with basic manual finance still available in authorized A. Restrict only new commands without valid authority. No deletion, forced data downgrade, bypass of local data protections, or read/export from B. |

## X09 — Local encrypted backup and restore

Use `R-01` as the live baseline and a synthetic backup with distinguishable `R-02`. Compare the full scoped live state before and after unsuccessful cases, not just a visible row. These cases choose no format, driver or conflict algorithm.

| Case | Given / when | Observable pass |
| --- | --- | --- |
| R1 — Read-only inspection | Select an encrypted local backup, explicitly choose inspection and supply the user-held key, with no login or cloud access. | File selection and inspection do not write to live data. Stage read-only key, integrity, schema/version and scope checks; show a minimal authorized review summary only after successful validation. No key, raw contents or private file path in visible errors, speech or diagnostics. |
| R2 — Separate failures | Independently test a wrong key, a corrupt file, an unsupported schema/version and a scope mismatch. | Stop each import before commit. Distinguish reliably known causes; if ambiguous, report validation failure without guessing. For each, no overwrite, no partial live writes and `R-01` remains intact. No cross-workspace disclosure. |
| R3 — Review and Cancel | Stage a duplicate/conflict or a valid backup awaiting confirmation; Cancel before commit or change authority/data since review. | Explain the conflict within scope; exact policy is **pending**, not silent merge or force-overwrite. Inspection is not restoration. Cancel preserves live data; a stale review cannot authorize commit. |
| R4 — Future atomic restore | Under a future approved protocol, separately test a definite failure, interruption with unknown outcome, and verified success, including duplicate confirmation. Also consider a lost key. | Definite failure preserves live data; interruption stays unconfirmed until the authoritative outcome is known. Verify one atomic result in the reviewed scope, never a partial replacement; success only after verified commit. Back after submission is not undo. Confirming twice cannot apply twice. **Recovery disclosure pending**; no lost-key recovery promise or silent cloud fallback. |

## X10 — Scoped choices and honest outcomes

| Case | Given / when | Observable pass |
| --- | --- | --- |
| P1 — Opt-in | Compare absent, declined, Cancel and explicit opt-in for a synthetic source in A, including OS permission granted but app consent absent. | Disclose purpose, data and scope before an affirmative choice; only confirmed opt-in grants that use. OS permission, connection, backup restore or navigation does not confer consent. **Consent basis and notice wording pending.** |
| P2 — Revoke | Compare Cancel and confirmed revoke with remote enforcement confirmed or unconfirmed (including offline). Delay an already-pulled item until after the local stop. | Cancel changes nothing. Explain before confirmation what stops locally and when remote stop cannot be verified. On confirmation, stop local intake and publication immediately, including the delayed item; no new draft or late success. Report remote stop only when authoritatively confirmed for the scope. No automatic re-enable or implied deletion. **Revoke wording and queued-item disposition pending.** |
| P3 — Acknowledgement vs deletion | Compare transfer acknowledgement, queue expiry/visible failure, unknown deletion and independently confirmed raw deletion. | Neither transfer, acknowledgement, expiry nor a cleanup request proves deletion, draft creation or removal of a normalized record. Report deletion only for the confirmed scope; no resurrection on retry. D16 stands: no raw audio after extraction/cancel, raw SMS retention off, no OTP collection or private data in agent prompts/logs; delete acknowledged delivered optional raw transport data, cap undelivered queue at seven days with visible failure. |
| P4 — Export, delete and recovery | Preview the authorized export or selected deletion; Cancel, lose scope, or receive a confirmed or unconfirmed result. Compare a raw payload, an unreviewed draft and a normalized record with mandatory audit history. | Show affected and retained categories and limits for backups/previous exports. Cancel does nothing; no unauthorized export or deletion and no bypass of ledger/audit constraints. Do not infer record deletion from draft/raw removal or recovery of consent from restored data. **Deletion/retention exceptions, normalized provenance, export scope and recovery disclosures pending.** |

## A1 — Accessible status and return

For every case use the released brief's English and Arabic examples as alternative locales, not approved text. Compare visible and localized spoken scope, status, reason and next action. Announce meaningful changes once without sensitive values; keep focus stable during background checks. On Back/Cancel return focus to the authorized invoker, or the nearest authorized heading if scope changed, without exposing former-scope details. Check mirrored RTL order and directional controls, isolated mixed labels/numbers/currency, text (not color alone), and 200% scaling with readable status and reachable actions. These are future native checks, not VoiceOver/TalkBack evidence.

## Pending owner choices and evidence

- **Commercial:** later terms/prices/limits, notice timing and delivery, grant configuration, verified expiry/revalidation and revocation settings. No paid activation or store integration in this proposal.
- **Recovery:** allowed scope, duplicate/conflict disposition and exact confirmation/recovery wording; require an approved atomic protocol and encrypted local/fresh-device proof. No lost-key, crypto/format or driver decision here.
- **Privacy:** owner/legal review of consent basis and notices, revocation wording and enforcement, pending-item disposition, retention/deletion exceptions, normalized provenance, export/deletion authorization, lock-screen settings and recovery/backup disclosures. These are unresolved details, not reopened D16 defaults.
- **Visual/runtime:** no approval of new placement, routes, layouts or copy; no eligibility, accessibility, feasibility or store/legal compliance claim. Static documentation checks do not replace native/device evidence, individual visuals, owner/legal approval or independent review.
