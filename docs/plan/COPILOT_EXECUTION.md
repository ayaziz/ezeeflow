# Publishing and executing Copilot tasks

GitHub issues are the durable backlog. Publication is not assignment, model execution, owner approval or a promise that nested delegation works in every Copilot surface. No tasks are assigned to Copilot by this plan; application work remains prohibited in the current session. The source branch is `review/greenfield-spec-agent-audit`, while main still has the initial profiles until an owner-approved merge.

## Supported delegation workflow

Prefer a supported Copilot CLI/IDE runtime that can select `orchestrator` and invoke named custom subagents. Check credentials and runtime capabilities first. Resolve the selected branch to an immutable commit, verify its BACKLOG manifest and generated profiles, read the task issue and its in-repo prompt, then record a fresh task with current revision and real scoped authorization. Generate and verify a schema-2 packet. The orchestrator delegates one bounded writer at a time, passing source hashes, scope, rules, decisions and acceptance; specialists return observations and actual check results. A different reviewer context inspects the exact result revision. If delegation is unavailable, return BLOCKED_PROVIDER_DELEGATION and preserve the task; never simulate independent agents.

Copilot CLI custom subagents do not inherit repository custom instructions by default. Generated `.github/agents/*.agent.md` profiles explicitly use `include-custom-instructions: true`, and prompts still require reading AGENTS.md/.ai/PROTOCOL.md. The orchestrator profile declares the `agent` tool alias alongside read/search/edit/execute. Specialist tool access does not enlarge task authority. See the official [CLI custom-agent guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli) and [tool/configuration reference](https://docs.github.com/en/copilot/reference/custom-agents-configuration).

GitHub's [customization comparison](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations) distinguishes subagent support by surface. A cloud issue can select a custom agent, but issue assignment alone is not verified nested orchestration. Check the actual runtime; if it cannot delegate, use the CLI/IDE workflow rather than claiming the graph ran. [Cloud setup](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents) describes default-branch availability; [profile versioning](https://docs.github.com/en/copilot/reference/custom-agents-configuration) is branch/commit-specific. Do not assume new review-branch profiles are already available from main.

## Per-task contract

Read the [current delivery scope](CURRENT_DELIVERY.md) before applying a frozen issue prompt. The current branch preserves the published issue texts as historical evidence; scoped tasks must use the live route, dependency and path overrides, and deferred work must not be dispatched.

Each task has a stable ID, feature/milestone, proposed status, kind, dependencies, decision dependencies, exact candidate paths, specialist roles, distinct formal reviewer, acceptance and a complete orchestrator prompt. D dependencies identify policy/implementation gates; design documents may capture unapproved alternatives and open questions, while actual implementation requires approved semantics. Estimates are relative planning ranges, not deadlines.

Before execution, split a broad future item into an approved verifiable slice if it will exceed one to three focused sessions. Current issues do not authorize new app folders. Do not automatically authorize a task, close an owner gate, merge a PR, send a customer reply, change credentials or activate a paid resource. Stop on source conflicts, stale packets, unmet dependencies, missing authority, unsupported delegation or overlapping writers. GitHub project status is tracking metadata, not authority.

Each result includes a draft PR or proposed artifact only if that publication is authorized, revision, source/decision traceability, changed files, commands/exits, actual versus unavailable evidence, review findings and next-step handover. The owner's approval remains distinct from specialist or orchestrator completion.

## Current owner decisions and delegated execution

The original planning-only paragraphs describe publication, not a permanent prohibition on later owner-authorized execution. D01–D17 policy choices are now approved in APPROVED_DECISIONS.md and .ai/approvals/D01-D17-2026-12-11.json. No repeated approval is needed for those policies; remaining proofs/settings are still open. Use [COPILOT_START_PROMPT.md](../agents/COPILOT_START_PROMPT.md) when the owner is ready to activate implementation in a CLI session.

When the owner actually supplies that launch prompt, its explicit authority can authorize a narrowly recorded bootstrap update to execution state, task records and ordinary task completion. Record the actual owner instruction and delegated scope, never assert that the owner personally inspected task outputs. Backlog execution_authorized=false remains historical plan metadata; use separate scoped task records for live execution. Detailed visual/policy changes, new spending, customer messages, main-branch merges and launch remain owner-only gates. This documentation pass has not activated or run the CLI.
