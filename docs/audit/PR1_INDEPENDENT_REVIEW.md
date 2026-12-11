# Independent review of PR 1

Reviewed original immutable head: bf679c494ea34188be46ab4346da59c42adce058 against d022523cc4fa0218daced514491fc97038623c58. A separate reviewer context independently read the source and ran checks from a pristine disposable archive; the original package checks and thirteen tests passed. Reproductions used disposable mutations; no reviewer edits or external writes occurred. Findings were returned before the primary author changed the files.

| ID | Priority and original evidence | Finding | Remediation |
|---|---|---|---|
| R01 | P1 scripts/orchestrate.py:95 | `.ai/state/` or `.ai/state` scope contains forbidden authorization file | Normalized case-insensitive ancestor/descendant protection, including resolved internal aliases |
| R02 | P1 scripts/orchestrate.py:87–89 | JSON string false is truthy; scalar acceptance/dependency fields accepted | Strict boolean authorization and task/rule/list schemas; malformed input rejected |
| R03 | P1 scripts/orchestrate.py:113–120 | Master DOCX and visual assets omitted from packet hashes | Actual source tree/skills/authority/manifest hashes plus baseline digest checks |
| R04 | P2 scripts/orchestrate.py:139–151 | Checksum-valid rewritten packet can omit inputs or change scope | Schema-2 packet records task path; verification reconstructs whole canonical packet |
| R05 | P2 scripts/orchestrate.py:121–124 | Changed canonical role can coexist with stale provider profile | Generation drift check required before packet generation/verification |
| R06 | P2 scripts/orchestrate.py:74–76,112,121 | Review task can select unrestricted implementation role | Formal reviewer must use review-mode profile; writing owner and reviewer distinct |
| R07 | P2 docs/spec/DOMAIN_CONTRACTS.md:21 | Direct S10 booking incorrectly requires quote version | Quote reference conditional; quote-backed path retains identity/version/expiry checks |
| R08 | P2 docs/spec/DOMAIN_CONTRACTS.md:18,34–35 | Unique command on journal conflicts with multi-journal corrections/batches | CommandReceipt unique per command; journals have independent IDs and 1:N relation |
| R09 | P2 docs/spec/PRODUCT_FLOWS.md:33 | Aggregate allocations compared to already-reduced outstanding | New allocation bounded by current outstanding; aggregate by adjusted total due; 100/60/40 fixture |
| R10 | P2 docs/spec/PRODUCT_FLOWS.md:19 | Changed payload error inconsistent with command contract | DUPLICATE_PAYLOAD_MISMATCH is canonical; CONFLICT means aggregate revision |

Additional execution-readiness fixes: generated Copilot profiles opt in to repository instructions for subagents; explicit orchestrator delegation tool; canonical delegation/context/stop contract and UI-first prompted backlog. The two source conflicts remain recommendations (D06/D17), not silent baseline changes.

Regression checks are in scripts/test_orchestrate.py. Original audit evidence remains unchanged; current results and follow-up independent verification are recorded under .ai/evidence/REVIEW-002/. No application, device, model execution, product ratification or owner signoff is implied by this review. A fresh reviewer pass checks the final proposed revision separately.

## Follow-up independent findings

The reviewer independently rechecked commit 10a6b33cf9603d00e8b6994beba69e573b627e5b from a pristine archive. All ten original findings were resolved; package checks and all twenty-two then-current tests passed. The reviewer also validated every planned task scope and the UI-first dependency order.

R11 (P2, scripts/publish_plan.py): publication compared only committed BACKLOG.json while reading task prompts from the working tree. The tool now compares every publication source against the selected immutable commit, freezes both prompt contents and manifest digest for rendering, and checks exact remote titles/bodies after upload. Two additional regressions cover uncommitted prompt rejection and rendering without any working-tree reads. During initial publication all relevant sources were independently checked clean against the selected source commit; exact remote read-back then confirmed all forty-one issues match their pinned source, with no assignments.

Final independent verdict at 5c24c699421617c94ef60695061018dd40933e98: no remaining blocking findings in the reviewed docs/tooling; all twenty-four tests passed from a fresh archive and all thirty-four publication source files match the pinned published commit. Provider model execution, native/device behavior and owner decisions remain outside that verdict. Detailed observations are in .ai/evidence/REVIEW-002/INDEPENDENT_REVIEW.md.
