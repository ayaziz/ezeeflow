# UI-FIRST-01 implementation journal and handover

## Launch — 2026-12-11

- Provider/role: Copilot CLI, orchestrator. Authority: `.ai/approvals/UI-FIRST-LAUNCH-2026-12-11.json`; original D01–D17 evidence unchanged.
- Integration branch: `copilot/ui-first-implementation`; clean source `5bde0a630662a2a114a9588abed92f774e7e8ae8` matched PR #1 and fetched source head. Main and PR #1 untouched. Implementation checkout is under `work/ui-first-implementation` relative to the source checkout.
- Plan pin: `f07a31409d88cb5d40e181d1140b535e4543ee39`, backlog SHA-256 `64b4a3f965994625722c2e93e4053476bb69524defa1ac007847b98b793e1287`. Source-to-tip diff for the backlog and task prompts was empty.
- Source audit and reuse: no existing app modules or native builds. Reuse the approved policies, historical audit, contracts and immutable references; do not generate or replace them. PLAN-001 traces each approval/erratum to evidence and outstanding checks through the file/decision breakdown in its task record.
- Intake checks: `git fetch` and PR source inspection exited 0; `python3 scripts/agent_sync.py check` failed under Python 3.10 (no `tomllib`), and `py -3.12 scripts/agent_sync.py check` and `scripts/orchestrate.py validate` exited 0. `package_check.py` found CRLF-converted source assets in the initial checkout; it and `spec_check.py`, `plan_check.py`, and `agent_sync.py check` exited 0 in a separate byte-exact worktree. No immutable source asset was changed in Git.
- Project #8: initially missing `read:project`, then the account could not resolve the project. The owner granted `atef-aziz-swo` access. Project read and update authorization were verified; the overview was corrected and the tracking, F00 and PLAN-001 items moved to In Progress. PLAN-001 start is recorded at https://github.com/ayaziz/ezeeflow/issues/13#issuecomment-7635838038.
- G0 feasibility, missing visual approvals, paid activation and release are not passed.

## PLAN-001 — writer handoff

- Source/branch: launch pin above. Issue #13, no prerequisites. Architect, product-owner-proxy and financial-engineer wrote sequentially in separate contexts and released their claims. Only `docs/plan/decisions/ARCHITECTURE.md`, `PRODUCT.md` and `FINANCE.md` are task content.
- Verified pre-dispatch schema-2 packet digests in writer order: `560632ace9f9d0b7856a655f88a78e0e578a6957063e6634363d85f3ad0971f8`, `aac2eeb1bac902d9b54466d4a1471312b65ae56410089689ebd8eee3d6ec9c4c`, `db45e62a2a3661e82a904a5939e1bd9b915eadedc8fb6f228c239c4edcb510ad`. Each specialist's preflight passed. Old packets rejected the new docs as expected; original input hashes were not edited by the specialists.
- Remaining proof is tracked in the three artifacts, not represented as a runtime test.

## PLAN-001 — accepted specification

- Local review candidate `a648bde85475545d3d9f6f743e5a5e18a68f2395`; verified review packet `ea1fc74de434944c98c26f315e0008d0f465afb5730f707841af1504534f1e19`.
- Independent reviewer accepted the specification, no requested changes. Commands/exits and one historical README wording note: `.ai/evidence/PLAN-001/review/QA.md`. Routine closure is delegated by the launch, not personal owner acceptance.
- Writer released: yes. Next in M0: PLAN-002 (#14), actual named specialist round-trip and fresh-context handover. This is documentation/evidence only; no G0 or visual gate passed.

## PLAN-002 — intake

- Accepted PLAN-001 evidence pushed at `70438523048ac2af65bc5d6adf679058aba7b080`. The sole integration draft is https://github.com/ayaziz/ezeeflow/pull/43, based on `review/greenfield-spec-agent-audit`.
- Full issue #14 fetched; no prerequisites. Audit found working profile and packet checks and prior specialist/QA execution, but no PLAN-002 same-revision specialist handover round-trip. Reuse existing scripts and profiles; write only task evidence. First specialist records runtime checks and outgoing handover, second resumes solely from disk at the same revision, independent QA then reviews exact result. No app, tool rewrites, or product gates.
- Same-revision runtime dispatches, in order: `devsecops-engineer` (`930a5e69-e8c4-4df3-b3e4-084c860b428c`) and `documentation-engineer` (`455a4763-00a8-48b6-be6d-41addf30c70c`). Both released their writer claims. Work packet `b2670c6212e17ca09933716f24d17cbe76b6c8b376f1fa8101870feff656098c` and 115 governing input hashes independently reconstructed by each specialist. Results are in `.ai/evidence/PLAN-002/`; next: independent QA at the exact candidate revision.

## PLAN-002 — accepted runtime evidence

- Independent QA verified candidate `f8e8b90c5f5162696dd0a39ffa5f07d6e31a96e3` and review packet `03f5b8270a39d2189fa2a80d9503a5dc3d21813af7eabe66971e82816edb0866`. No blocking findings or changes required. See `.ai/evidence/PLAN-002/review/QA.md` for checks/exits and limitations. Routine closure is delegated, not personal owner review.
- Writer released: yes. Next in M0: PLAN-003 (#15); PLAN-001 dependency closed and its evidence reviewed. No app, visual or G0 gate passed.

## PLAN-003 — intake

- Full issue #15 fetched and reconciled with the frozen plan; dependency PLAN-001 closed. Starting revision `d6a4d4ededb23e6252634a4f092f00342f6fca7d`.
- No existing proposal files under `docs/ui-proposals/`. Reuse the active screen/domain contracts, approved D10-D14 overlay and existing examples; only synthetic fixture and presentation specification files in the scoped breakdown. Map named routes and states to the port, create the deterministic dataset, and verify fixture arithmetic and linkage before independent QA. Production code, real data, visual approvals and G0 evidence are out of scope.
- Writers completed sequentially and released: `business-analyst` (`2b42ecf7-bdd6-4ac2-9ed5-d9278b88330e`), `data-architect` (`56906b0d-5a21-4316-a394-8a46eb9a8ee3`), `financial-engineer` (`6269dce1-be91-4b52-b7e1-35faa5a16b17`). Verified work packet `ca7452c15cddcb3adfdb3b5afbc456297f9d6304fe0c99287efc587ad80123d4`; proposal inputs outside the packet were handed off by SHA-256 (`PORTS.md`: `81dadbb6cbaa2f58a5807fe5fe7dc155720035f358408ce06839d2f67e6ea568`; `presentation-v1.json`: `589a6d178c8d20e477bcbdb9e7fabc6fe58da157a4fd0dbf65c47a928b6aec24`). Static fixture checks passed; this did not exercise a ledger. Next: independent QA at the exact candidate revision.
- Independent QA requested two fixes at `dc0003d28c561dbbaa8244f45a145167c07988dd`; arithmetic, state coverage and proposal scope passed, but identity resolution must stay within a variant and an inert adapter must not imply a timed-out command rolled back. Findings and exits: `.ai/evidence/PLAN-003/review/QA-INITIAL.md`. Rework uses the same specialist scopes sequentially, then independent re-review.

## PLAN-003 — accepted specification

- Candidate `32b66f937a271e05dddf7c1366dc26c337b77e24` and review packet `7475c5e5ec9f2b11accf3590e32321e6a36e0037f0573a3c16f3e3e2b84a3954`. Both findings resolved by the original port and data specialists; exact-revision independent QA recommended acceptance. See `.ai/evidence/PLAN-003/review/QA.md`. Routine closure is delegated, not personal owner review.
- Writer released: yes. Next in M1: UI-001 (#16), proposed font/license, native icon mapping, masks and visual comparison policy. G0, pending visual references and native runtime evidence are not passed.

## UI-001 — intake

- Full issue #16 verified at the plan pin; PLAN-001 dependency closed and M0 evidence pushed at `7e23e9cb63c158e2a7428de3ea4d16b56bd6a1c1`. Source assets: thirteen immutable S01-S13 PNGs, HTML baseline and tokens; no tracked font binaries in `docs/`, no native app project and no existing `foundation/` proposals.
- Reuse D06/D17, the visual contract, gallery, tokens and design references. Map font and license provenance and comparison criteria to `VISUAL_POLICY.md`; map the same icon semantics to the platform proposal files; QA reviews the exact result. Do not select or approve production assets, add dependencies, render fake screenshots or change references.
- Host inventory: Windows has Java, Android `adb` and emulator executables on PATH, but no Gradle or Xcode command was found and no app build entry point is tracked. Physical-device access is not established by this check. Native proof and founder approvals remain separate.
- Sequential writers released: `ux-designer` (`b346bdc9-b44e-43ad-ac2f-9f09604b3ca6`), `ios-engineer` (`eca762fd-1043-4b2b-95a8-a0a613bff719`), `android-engineer` (`9bc1d2c1-20b1-44af-9142-56f665a0222d`). Verified work packet `29227e99afdf03834744c85a7330d0a56105280d75b6c9ae8d71b78f27d57f01`. Both specialists covered all 51 keys; packaging, measured masks and native behavior were not tested. Foundation proposal hashes: visual policy `31663821c04bae900625ed05d470a4269f14e32beaeba06f4af6a0ce0f33824f`, iOS `1dd5c0875e38d7516e4202da482608875b522d6b39aeddce59f8d4b6d53b3500`, Android `6352dcc0adfe415a6be84120f4fd46ec06e30322e61ae219327030dc2b42bbb2`.
- Initial independent UX review found no blocking specification defect. It flagged stale handoff wording and open visual decisions (S10 declaration copy, S06 selection, S03 iOS selection, S13 row behavior). See `.ai/evidence/UI-001/review/UX-INITIAL.md`. Carry decisions into proposed route briefs and the owner packet; correct handoff wording before routine closure. No source assets or approved policies are to change.

## UI-001 — accepted specification

- Candidate `eb8f3d572e6d09fc052caf9634b9473671170e07`, verified re-review packet `a2e13ff497b51b07b93876ef6e245a620c71bee794ce9c58761e2d52c713c8d9`. The handoff correction passed independent UX review; read/search findings and command-capable checks are recorded separately in `.ai/evidence/UI-001/review/UX.md`. No visual gate passed; routine closure is delegated.
- Writer released: yes. Next in M1: UI-002 (#17), route, navigation and accessible-state patterns; both UI-001 and PLAN-003 are accepted.

## UI-002 — intake

- Full issue #17 and embedded prompt fetched, pinned plan unchanged. Accepted dependencies UI-001 and PLAN-003. Starting revision `f97b67d4c998418690c17f3a09146092d5843192`.
- Reuse the S01-S21/X01-X10 screen specifications, protected gallery and D06, the PLAN-003 ports/states and the UI-001 comparison and icon proposals. No existing navigation/component proposal to replace. Route map traces destinations and unresolved entries; component patterns trace focus, continuation, retry and bilingual reflow. Carry the S06 selection finding and related unresolved S03/S13 behavior from UI-001; no new designs or production code.
- Both writers released: `ux-designer` (`a946317e-4307-4615-9835-9a997a1c5731`) and `business-analyst` (`ac8fb587-b5d4-4b59-bd8f-75bb7f8fbee4`). Packet `ea62fbdc81e2f9474b80ac4d413944d00eba714fde4836926c8b6af0bd091196` verified. Static source-link, route/state and fixture checks passed. Proposal SHA-256: route map `d7a7bc323e6732dc6dd2fb18f8d72087226dba4250604ae22f1a69a2cee00c0f`, state patterns `716d5336262b4b56cec9d847ccffd005dac46225114f021d45ead5394ae360f2`. Next: independent UX review of exact result.
- Initial independent UX review at `e0834333a83a98afcdbd652398619a0739a59775` requires explicit S05 reminder/denial and S04-to-S12 entry dispositions plus selected-parent scope clarification. See `.ai/evidence/UI-002/review/UX-INITIAL.md`. Original scoped writers fix sequentially, then independent re-review.

## UI-002 — accepted specification

- Candidate `8c4611d67e1b9114a6c6b4b2037548b60c62e5c3`, re-review packet `8b5c370fec7b82a1c0963dac563c19536de7e1174f8291b773f3b30ca5d9811f`. The route writer corrected all three findings; the component proposal stayed aligned and unchanged. Separate UX re-review recommended acceptance, with reader-vs-shell evidence in `.ai/evidence/UI-002/review/UX.md`.
- Writer released: yes. Next in M1: UI-003 (#18), proposals for first launch, accounts, activity and manual entry. No pending visual or feasibility gate was passed.

## UI-003 — intake

- Full issue #18 fetched and reconciled with the frozen plan; UI-002 dependency accepted. Starting revision `2441330f0d32d26b2ef45683ca4820483da173b6`.
- Reuse X01-X04 screen briefs, current route and component state proposal, immutable reference rules and PLAN-003 synthetic finance examples. No existing proposed first-run wireframes or runtime screens. Proposal-only bilingual specimens plus acceptance evidence; preserve local-first, manual review, existing layout/branding and pending visual approval boundaries. No new behavior, live data or runtime acceptance.
- Both writers released: `ux-designer` (`d038df1b-4ca4-41c4-9e18-69f19ac3a6dc`) and `business-analyst` (`566d2883-bb7c-4d67-9fb4-2f47be32b158`). Verified work packet `172112baecafa1976afb3ba02a887d66be256d5523230f9e8333c55d419b23b2`; four bilingual briefs and eight specification scenarios with static local-link and arithmetic checks. Proposal SHA-256s: wireframes `e347f0f78822419d55ee5dcb51b23ed8ab96970cc78ba712095a12a76835343d`, acceptance `3db48ebd41e1eb569afeb04a62cd82783b5da8505c24f656cfd470d3dc0043af`. Next: independent UX review of exact result.
- Initial independent UX review at `ab83f7e93f03f4bde205635af1cab4c2fb6d0054` requires explicit outer X02 entry/return, first-run and submitted-review resumption, actionable bilingual rejection, scope and unrepresentable-money checks, plus order/date-copy fixes. See `.ai/evidence/UI-003/review/UX-INITIAL.md`. Original writers rework sequentially before independent re-review.
- Exact re-review `24f7328f6bb7974928db79184318b82892fa4fe6` cleared all five findings. One remaining wording clarification in X02-C: only a known non-zero balance requires a supported balance-clearing path. A retry of an unavailable eligibility read can return eligible zero without a transfer. Evidence: `.ai/evidence/UI-003/review/UX-REREVIEW.md`. Correct the scenario, then confirm on its exact revision.

## UI-003 — accepted specification

- Final candidate `85b8e0dfbc98efc52ef3d16f976fdb240789f243`, verified packet `f9a5524dcfcf12fd623d01591a1c4bf95839046e7474d251b652622a06b436a4`. Independent UX confirmed the archive clarification without changing acceptance. See `.ai/evidence/UI-003/review/UX.md`. Routine closure is delegated; no visual or feasibility gate passed.
- Writer released: yes. F01 scope complete. Next: UI-004 (#19) Home and Spaces state design, then personal and rental proposals in plan order.

## UI-004 — intake

- Full issue #19 fetched and reconciled with the frozen plan, UI-003 dependency accepted. Starting revision `09089bf1a2c122a3ddd28faee70e05863751a819`. No existing `home-spaces/` proposal.
- Reuse protected S01/S07 references, route and state patterns, D06/D10 and PLAN-003 synthetic examples. Draft a layout-preserving state brief, then verify and specify scoped balance/unavailable/unassigned distinctions. UI-003 account-entry and continuation decisions stay pending. No changes to brand/reference, app code, product policy or owner-only gates.
- Sequential writers released: `ux-designer` (`dcb3b979-1f82-4257-af92-028ab657e38e`) and `financial-engineer` (`c7b0dc8a-baee-466f-8329-cc0a8863e1b0`). Work packet `fa357af2bae1a9062e7b9ec6d121bfdb7bdd0971a6217a7a923ecaf5df6fdafc` verified. State briefs SHA-256 `bf3f1a5095fe34fa50aab5af7c7e7f49b2aba74f06eba717f7e25232999eb758`, expectations `646d813e0a0f424accbc2faca12e54797fb754f59d3e72437a6e6862a17e1173`. Static scope and EGP fixture checks passed; no runtime exercised. Next: independent UX review of exact result.
- Independent review of `46a90b1aa387f1c809a5d629167db60359cb61cb` found the criteria satisfied at spec level but requested explicit resumed-status focus under BR-19 and a negative inaccessible-space aggregate scenario. See `.ai/evidence/UI-004/review/UX-INITIAL.md`. The scoped state-brief writer corrects both; finance unchanged unless a conflict is found.

## UI-004 — accepted specification

- Candidate `5d385408eb07db003678625b8cddcee855c649df`, re-review packet `5431eb6014cfeb48bb4dde5601f690efbd4e7c50e140b36274f7eb16927de395`. Both findings resolved; independent UX recommended acceptance, recorded in `.ai/evidence/UI-004/review/UX.md`. No owner visual, G0 or release gate passed.
- Writer released: yes. Next UI-005 (#20), Voice/review/Smart Inbox exceptions.

## UI-005 — intake

- Full issue #20 fetched and reconciled with the frozen plan, UI-004 dependency accepted. Starting revision `5f061d7a52f48f70fad242885623547fcdc26caf`. No existing `capture/` proposals.
- Reuse S02-S04 references, D03/D04/D06 and D16, prior route/state/continuation proposals and PLAN-003 synthetic examples. Scope is exception-state design and acceptance only; no capture implementation, new visual references, physical-device proof, data access, policy change or external services.
- Both writer claims released: `ux-designer` (`aad3e40d-6a1b-4e49-a7b0-0f653f21ff12`) and `intelligence-engineer` (`7789009e-1c56-48d3-8887-a7210cf092db`). Verified work packet `a076401c5c2156cc609707db2e57cbdf3a7c6f1fb19b55a8978deeba8f8a2880`; briefs SHA-256 `b754514663025244e739072fb613e5dc088e8e878ebb43c0831f60c22b1e77ef`, expectations `188df4267dd11e5f737a46d29c6b191cc312cc5d34e77e97c8b4200c016d771e`. Eleven proposed scenarios with static source/fixture checks; no device or runtime exercised. Next: independent UX review of exact result.
- Initial independent UX review of `fe19957673f19bdfa32cf2196dc025d7dff7a6f6` requires clarifying S03 date/classification review, distinguishing mixed posted/draft pairs from two posted duplicates in S04, and explicitly disposing of raw audio after no usable speech or terminal extraction failure in S02. See `.ai/evidence/UI-005/review/UX-INITIAL.md`. Original scoped writers fix sequentially before exact-revision re-review.

## UI-005 — accepted specification

- Candidate `0427bc81bc6d33206f1dd532dcd16cf0cd02f498`, re-review packet `185a3015dc4fc4043697f907475a0d9ea42de125090822c160870a5f32092096`. Independent UX verified all three fixes; see `.ai/evidence/UI-005/review/UX.md`. Routine closure is delegated; no visual or feasibility gate passed.
- Writer released: yes. Next UI-006 (#21), schedules, Payments and payment detail.

## UI-006 — intake

- Full issue #21 fetched; published prerequisite UI-003 is closed. Starting revision `519c498833250d34e89a399fec83a943a77ab079`. No existing `payments/` proposal.
- Reuse original S05/S06, X05 route contract, D11 and BR-03/06/19, UI-002's native settings and X10 distinction, prior retry/focus patterns and synthetic fixtures. The proposed visual and semantic slices cover denied notification recovery, reviewed existing-versus-new settlement and future-only recurrence; no native work or approval.
- All three writers released in sequence: `ux-designer` (`bc33bb86-3203-4e5e-bf94-dfc4ff8d3607`), `business-analyst` (`edc24aba-4e03-4cb3-a7f0-597ce4d93804`) and `financial-engineer` (`03c8ab7b-c791-4c17-bd23-f41ba0a93903`). Work packet `8042112d7a42fdac3c3f4b30800e4a5198f2024086ada8b426e48a9cbd6c4add` verified. SHA-256: briefs `22a7ea9a3ea7803168a0969b172ba179b3663802eb30a357a4bafd6d78b0b9a0`, acceptance `eba75e8aec0baa9e15891c0bf8bb93138609c1d5313af4da2944868d18c4e009`, financial vectors `bf68b4b84cf3adde5dce70084607ae3dd89b51e722d419c4f4e907e08dc2a8c4`. GitHub issue lookup, Python 3.12 profile/packet verification and static Markdown, integer and calendar checks exited 0. Python 3.10 profile check lacked `tomllib`; rerun succeeded with 3.12.
- Unknown-amount eligibility and edits involving partially covered or not-yet-materialized occurrences remain open; no D11 policy reopened. X05, preview/calendar, recovery presentation and deferred states still need native visual approval/evidence. Next: independent UX review of the exact integrated candidate.
- Independent UX review of `a8cd52108893d6e6d16090e6a96421fbaae2320e` found that Back while confirmation is unresolved needs an explicit scoped transition: leave the view without rolling back or resubmitting, announce status without stealing focus, and block fresh submission until the same command is resolved. See `.ai/evidence/UI-006/review/UX-INITIAL.md`. Original writers fix the brief and acceptance sequentially; the financial vectors stay unchanged.
- Both original writers released their fixes. Updated SHA-256: brief `4e99f9a691abfe56155450766283097c27eb8c5fc2c1d2ed37e63ec2b55551af`; acceptance `062086a9a8f37be9e3d39c8443f8c2491ce70908248867030470029dffa19338`. CMD-01 now exercises the transition for schedule save and both settlement paths. Profile sync, rework packet `e89364a1604db7380c1e92735d7da21374677c1fcd0058d0de6daa8752f71974`, static links/scope, whitespace, standalone Cairo/EGP fixture recomputation, plan and package checks exited 0. Packet generation at `changes_required` initially exited 1; transitioning the authorized rework to `in_progress` allowed verification. Next: exact-revision independent re-review.

## UI-006 — accepted specification

- Candidate `315c4caa405d16a94700f76b21de6193b5e9d35e`, verified packet `1ce471ad40bce130d87d71893e25942ad7e7e45cf7dfa2f5204ca040cf81d8fd`. Independent UX confirmed the unresolved-Back fix without changing the three acceptance criteria; see `.ai/evidence/UI-006/review/UX.md`. Routine closure is delegated, not personal owner review. G0, visual and release gates remain pending.
- Writer released: yes. F02 proposal work is complete. Next UI-007 (#22), portfolio/property and metric drill-down proposals; UI-002 (#17) is closed.

## UI-007 — intake

- Full issue #22 and comments fetched, body matched its frozen prompt, and published prerequisite UI-002 is closed on disk and GitHub. Starting revision `edcdf51afe99c14dbec35ac4afdc57f3adc1066a`; no existing portfolio proposal. #21 closed, F02 proposal work marked Done on Project #8, and draft #43 updated after publication.
- Reuse original S08/S09, existing six-action route mapping, accepted scoped-state patterns, BR-08/10/19, D06/D13/D14 and PLAN-003 synthetic fixtures. First writer covers S08/S09 and deferred X07/X08 states; second supplies exact accounting/metric examples. Preserve layout, reference images and tokens. No property management or financial runtime, new route approval, product policy or owner-gate change.
- Both sequential writers released: `ux-designer` (`200d5e22-8859-4687-b07c-a34f23e5fff3`) and `financial-engineer` (`71d773c1-871a-42ef-884e-908fcbb501fc`). Work packet `f619cc19bb062aeb492c1c677f86cf41265bfd99c65e7e7b5f8bbe2dc6e153aa` verified. SHA-256: briefs `b4726bb05f83b2a5c328641bdefa1298f4615c1b12dcfa2d581dd124d85885a4`, financial vectors `26c22d37cefa0cae972194821abefdc3276fc99f4a23df5a49aea2e0f137c089`. Full issue, profile/packet, link/scope, whitespace and synthetic arithmetic checks exited 0. Initial HTML reads encountered console encoding errors; UTF-8/escaped output reruns succeeded. #22 and F03 moved to In Progress on Project #8. Next: independent UX review of the exact result.
- Pending before implementation: S08 metric entry and row-value meaning; S09 reference header discrepancy and deferred Expenses/Guests/Documents; X07 receipt requirements and X07/X08 visuals; runtime recognition, funding, reporting, freshness and accessibility evidence. Fixtures are not production policy or device evidence.
- Independent UX review of `cb0d7c047db66521733d2ec04904ab48987e0907` requested explicit visible/spoken metric context while X08 is disabled, recognitions that reduce unearned advance without changing cash or allocated outstanding, and a negative BR-08 cancellation example. See `.ai/evidence/UI-007/review/UX-INITIAL.md`. Rework remains within the same two paths, one original writer at a time, followed by exact-revision re-review.
- Both original writers released their fixes. SHA-256: brief `12d1fe54c8505f59cf9b0d4df825cefd12835e823be53dc386674671a285deb9`, vectors `888355ba4074d7eae619d1f7ae622726e29aba8c42743820cfcc96a560d76fd6`. Rework packet `3768d56b4ff6183bd791e8be743cd035b2f34e30e729255629744230f50d0c4b`, profile sync, scoped static bilingual/link/arithmetic checks and whitespace exited 0. Independent orchestrator recomputation of cash, NOI, obligations, TTM and unique unit-night examples also exited 0. No production or device evidence. Next: a separate witness re-reviews the exact amended revision.
- Independent re-review of `6e1bf8eb72d0dd30ab1b0de029dddaa469bfc2da` confirmed the recognition and cancellation fixes. The occupancy specimens must exercise the S08 portfolio slot rather than a property-only read, and their stated spoken order must match the examples. See `.ai/evidence/UI-007/review/UX-REREVIEW.md`. Original UX writer owns the single-file fix; finance remains pinned and unchanged.
- Original UX writer released the standalone, complete Rental portfolio specimens for S08 and aligned visible/spoken freshness order. Brief SHA-256 `56fbaff3b362217d079fee12c0892e37575eadcf8a02da00578c21e580d92b62`; financial SHA unchanged. Rework packet `47a5dc4ba835a7e42e4c39c07670211171a8efc4ac05d53455133c30aa92c1b0`, profile sync, static specimen/scope and whitespace checks exited 0. Next: independent re-review of the pinned correction.

## UI-007 — accepted specification

- Exact candidate `de23dcd4c4a43059aa19d6bdf83bb55a07b8be9b`, verified packet `50705b68b7d6c8c347d9e0b9979212923007cfb8016db5643bceed6907307bd8`. Independent UX accepted the full-portfolio specimens and reading order; recognition and cancellation fixes remained unchanged. See `.ai/evidence/UI-007/review/UX.md`. Delegated routine closure only; owner visual, G0 and release gates remain pending.
- Writer released: yes. Next UI-008 (#23), booking, reservations, leases and cancellation. F03 remains In Progress.

## UI-008 — intake

- Full issue #23 and comments fetched, body matched its frozen prompt, and prerequisite UI-007 is closed on disk and GitHub. Starting revision `6629d19ae23fb8c8222f955623257f3d1d4b3795`; no existing `reservations/` proposal. #22 was marked Done on Project #8 and the accepted evidence is published in draft #43.
- Reuse original S10/S11, UI-002/UI-006 continuation and scoped retry, UI-007 cancellation evidence, PLAN-003 synthetic facts and D06/D11/D12 and BR-07/08/12/19. First writer covers S10/S11 and deferred X06 states; second covers deterministic lifecycle and acceptance scenarios. Preserve both original S10 “Deposit received” occurrences and the gallery amounts while carrying the visible/spoken conflict to owner visual review: a declaration alone is not receipt, earned rent or a reduction in outstanding. No application code, owner-gate change or new production routes.
- Both sequential writers released: `ux-designer` (`acf9272a-4593-4115-b71e-44d5ce9a8e1b`) and `rental-crm-engineer` (`bb3996d2-c5f5-47af-97dd-78d2eba0aa30`). Work packet `5753a42bff978bca130ebbe5dbdb2e273d67db5b0135ba30a707e6c4b51c644e` verified. SHA-256: brief `2fa9223e8465502cf11bdcb51d74deb10685f3abc0be67675527326e3adb0a91`, acceptance `45126128264f8d56fca758c9e9fac0cedf5af006e09af25dff211c3823c3a57a`. Issue/frozen prompt, dependency, Python 3.12 profile/packet, link/scope/whitespace and synthetic calendar/money checks exited 0. Bare `python3` lacked `tomllib`; the first acceptance check had a wrong expected link count. Both corrected reruns passed. Orchestrator independently recomputed half-open night and EGP declaration/allocation arithmetic (exit 0). #23 marked In Progress on Project #8. Next: independent UX review of the exact result.
- Pending before implementation: S10 deposit wording and balance in both channels, S11 reference header and list affordances, separately approved manual/quote-linked and cancellation states and entry, X06 lease route visuals/entry and actual terms, explicit fee/refund configuration and runtime/native evidence.
- Independent UX review of `5e9d405e758db4eba7bdd1e89f5a521d36a48460` requires separating pre-confirm S10 from post-confirm obligations/S11/S12, exercising no refund when a verified payment exists, and asserting visible/spoken authoritative booking reference and scoped unit on success/replay. See `.ai/evidence/UI-008/review/UX-INITIAL.md`. Original writers correct their own paths sequentially, then the independent reviewer checks the exact new result.
- Both original writers released their fixes. SHA-256: brief `8388bdd359d973309bbbfec64a56300354725d7a5b03b30c16a0cba865c7125e`, acceptance `996578d57cb0ab1c25888b80f2cd2c435d7a9a8ec0549f32b5722ea934cbb39b`. Rework packet `90b9d71077034bc13da80a3f95b45394df5f3a0f3b228ac6794386d70af60484`, profile sync, static sequencing/calendar/refund arithmetic, link/scope and whitespace checks exited 0. CANCEL-03 tests a verified allocated advance and a proposed, unissued refund that leaves cash and allocation history intact. Next: independent re-review of the pinned correction.

## UI-008 — accepted specification

- Exact candidate `0cd40f12aebaa6bbf1c7f020a01629ef23af8044`, verified packet `298a4a1c5196d61045ad256129f71a3cc6b02e6d1d9407d154f1d8ab8df5b301`. Independent UX accepted all three fixes without changing task criteria. See `.ai/evidence/UI-008/review/UX.md`. Delegated routine closure only; owner visual, G0 and release gates remain pending.
- Writer released: yes. Next UI-009 (#24), S12 payment matching and S13 Ask; published prerequisites UI-008 and UI-006 are accepted. F03 remains In Progress.

## UI-009 — intake

- Full issue #24 and comments fetched, body matched its frozen prompt, and both accepted prerequisites UI-008/UI-006 are closed. Starting revision `531825408ba7369f04f3e9d0cfea21191c90ed75`; no existing `matching-ask/` proposal. #23 was closed and marked Done on Project #8, with accepted evidence in draft #43.
- Reuse original S12/S13 and approved branding, UI-002 entry/state patterns, UI-006 reviewed same-ID retry, UI-007 metric context, UI-008 declaration and PLAN-003 synthetic facts. Scope: bilingual state proposal, deterministic allocation and read/query vectors, sequential specialists with separate paths. S12 entry and alternate-assignment design, and S13 suggested-query action/entry/placement remain pending. No new routes, runtime, raw customer data, financial/visual policy or owner-gate changes.
- `ux-designer` (`1f238c50-ac22-46d0-b1e9-01d1c779d4fa`) released `STATE_BRIEFS.md` SHA-256 `a1ac3d43dcad45a2e8708696e8cd7919efcd1fbb95cc66cddd4c32548b46af95`. Full issue/frozen mirror, prerequisite ancestry, Python 3.12 profile sync, work packet `557a9b3e83584c71a48dc5ce3dadcbebe9c65350ad70c046bde2bd6b384f61a8`, links/anchors, encoding, scope and whitespace checks exited 0. Bare `python3` lacked `tomllib`; the 3.12 rerun passed. #24 moved to In Progress. Next: finance adds allocation vectors, then intelligence adds query vectors, followed by independent UX review.
- `financial-engineer` (`9020eeb8-9caf-443f-9bfa-c6871c62e104`) and `intelligence-engineer` (`a6fd18a0-e74d-45be-b2d2-a29ba47f74ea`) released sequentially. SHA-256: allocation `d283067c54297e4c8daa4481edb8ff01d9e4b673d9419d5546bcf8841b90519a`, query `b8e78a20293381a55bdb70de248a9296b7b33e84e4de9eee223f09af4e9869c8`; brief unchanged. Issue/frozen prompt, dependency, Python 3.12 profile/packet, link/scope/bilingual/money and whitespace checks exited 0. One local row matcher initially counted a traceability row as a scenario; corrected rerun passed. Orchestrator recomputed minor-unit bounds, partial/unapplied amounts and audited refund repair (exit 0). No app or native/device proof. Next: independent UX review of the exact result.
