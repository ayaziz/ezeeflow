# Greenfield repository audit and remediation

Audit date: 11 December 2026. Baseline: `d022523cc4fa0218daced514491fc97038623c58` on main. Scope: documentation, UI references, business flows, canonical agent definitions and provider tooling. All application implementation is treated as nonexistent. No app, infrastructure, purchase, message, deployment or merge is delivered.

## Inventory and source review

The [complete inventory](INVENTORY.json) lists all 133 baseline files with Git blob identities, sizes, review method and disposition. GitHub connector read all 99 UTF-8 files, including archives, HTML, tokens, six skills, sixteen canonical role bodies and forty-eight generated profiles. The 34 binary files were retrieved through the authorized local Git checkout because the connector's generic fetch does not support binary downloads. Three DOCX files were extracted from OOXML: master v1.1 (570 paragraphs, 14 embedded media), archived strict v0.2 (297 paragraphs, 14 media) and archived architecture v0.1 (182 paragraphs, one media). Active S01–S13 were visually reviewed using the supplied overview, along with their HTML and contracts. This is not a rendered DOCX layout audit or native screenshot assessment.

Useful sources are retained unchanged: master DOCX/text, archived material, all PNGs, gallery HTML, tokens and brand contracts. Existing 16 roles and six skills remain; the roles gain specific input/output/authority/handover contracts. Original references to working code, C# reuse or Auth0 do not create application dependencies. Product remains ZeeFlow; repository remains ezeeflow.

The source hierarchy remains proposed except approved branding. The audit request authorizes documentation/tooling edits and publication for review, so no extra permission was requested for reversible work. Project authorization state and human approval directory are unchanged.

## Findings and remediation

| ID / severity | Evidence and effect | Remediation / residual |
|---|---|---|
| A01 High | Master 04/14 and UI S10/S12 describe deposits without a complete atomic settlement/allocation contract; declarations could become duplicate receipts | BR-03/08/09, command table and five-night EGP fixture distinguish declaration, receipt and allocation; owner approves reporting policy D14 |
| A02 High | Master 14 states overlap prevention but leaves race, quote acceptance and booking cancellation boundaries implicit | BR-07/12 specify serialized availability checks, quote/version/expiry checks and atomic conversion; shared reservation authority remains D08 |
| A03 High | UI contract additional-scope gate and master 15 leave onboarding/manual/account/payment routes and state variants without approved designs | S01–S21 behavior matrix plus X01–X10 content/interaction briefs; visual references/native goldens still D06 |
| A04 High | `.ai/roles/*.md` repeated generic descriptions; architect/planner could not write their own specifications under review-only mode | Preserve 16 role identities, add business/data/UX/DevSecOps roles; 20 explicit contracts and 19 uniquely owned rules with distinct reviewers |
| A05 High | Shared protocol was manual; profile drift check alone did not validate task scope, dependencies, stale handovers or provider behavior | Deterministic task packets with source hashes, role/rule routing, revision/scope/dependency guards and verification; client execution remains an explicit step, no autonomous scheduler claimed |
| A06 Medium | Master closing paragraph says v1.0 overrides despite v1.1 title; disputed requirements could be selected arbitrarily | D17 exposes proposed erratum; original master preserved, affected decisions blocked |
| A07 Medium | UI contract 98% pixels within delta 12 differs from master 15 SSIM ≥0.98 | D06 requires one explicitly approved metric; no baseline rewrite or false pass |
| A08 Medium | `agent_sync.py` used locale-dependent reads/writes; Windows checkout line endings failed immutable text hashes | Explicit UTF-8/LF generation and `.gitattributes`; original manifest digests remain unchanged |
| A09 High | Privacy, FX, recurrence, entitlement and metric policies lack implementation-level choices | Proposed contracts and D10–D16 isolate unresolved decisions; no invented compliance or approved prices |
| A10 Medium | No CI enforced profile/contract checks | Windows/Linux specification checks workflow; no fake app build or product test |

## Verification and limitations

See [provider validation](../agents/VALIDATION.md) and [verification evidence](../../.ai/evidence/AUDIT-001/VERIFICATION.md). Package hashes, generated adapters, rule ownership, link checks and negative orchestration tests are checked locally. Existing binary/reference assets and owner approval state remain unchanged. Tests validate review tooling only. No application behavior, speech/SMS feasibility, encryption driver, billing or device gate is passed.

The GitHub connector returned HTTP 403 Resource not accessible by integration when creating the requested branch, despite reporting push permission. Read inventory remained on the connector; publishing uses the installed authenticated Git/GitHub client as the authorized fallback. No tokens are copied into repository artifacts.

Copilot protocol session creation is blocked by its selected-account credential resolution. Codex custom-role selection and full three-provider execution/handover are not proven by configuration checks. Independent human review and product ratification remain pending; self-verification is not presented as independent acceptance.

## Remaining decisions

[D01–D17](../spec/DECISIONS.md) enumerate owners, evidence and affected scope. Immediate readiness blockers are toolchain/storage proof, missing screen/state/font/icon approvals, Arabic speech and native capture feasibility, financial reporting/FX/recurrence policies, optional service eligibility and privacy/entitlement decisions. These do not prevent reviewing the documentation PR, but they prevent declaring the product ready for implementation/release. The [delivery matrix](../spec/DELIVERY.md) sequences proposed work and acceptance evidence.
