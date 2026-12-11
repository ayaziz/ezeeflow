# Provider adapter validation

Checked 11 December 2026 on Windows with Python 3.12. Installed clients: Codex CLI 0.174.0; Claude Code 2.1.345; GitHub Copilot CLI 1.0.106-8. Configuration and discovery checks below start no model turn and perform no application work. They do not establish cross-client execution equivalence.

| Layer | Observed result | Limit |
|---|---|---|
| Canonical generation | 20 roles → 60 exact generated profiles, no drift; TOML parsed with stdlib tomllib | Schema/format validation, not model obedience |
| Codex | `codex app-server --strict-config --print-startup-config` exit 0; `codex debug prompt-input` exit 0 and root instructions present | Custom role selection/spawn and handover not exercised; debug does not support --strict-config (initial attempt rejected, then corrected) |
| Claude Code | SDK stream-json initialize control request succeeded and reported all 20 expected project agents | No user message, model turn or tool execution; initialization process terminated after discovery |
| Copilot | `copilot instruction list --json` exit 0 discovered AGENTS.md, CLAUDE.md and repo instructions; ACP initialize succeeded | ACP session/new failed selected-account credential authority resolution; no custom-agent runtime selection or model execution |
| Task packets | codex/copilot/claude produce deterministic packets with source hashes, rule routing and preserved acceptance criteria | Advisory scope; clients must honor it, actual diff must be reviewed |
| Failure behavior | Tests reject stale/tampered packets, unsafe/baseline/application paths, unready tasks, missing authorization, unresolved dependencies, self-review, unknown IDs and closed implementation gate | No distributed file lock, approval signature or OS sandbox equivalence claimed |

The sanitized observations are stored under `.ai/evidence/AUDIT-001/`. Copilot authentication must be corrected by the account owner in its normal login flow, then custom agent selection and a synthetic read-only task should be rerun. For all providers, complete a fresh-session handover on one committed revision before claiming end-to-end validation. Do not change global credentials or relax permissions to make a check pass.

To reproduce Claude discovery without a model turn, start `claude --print --input-format stream-json --output-format stream-json --verbose --strict-mcp-config --no-session-persistence`, write the following single control request to stdin, inspect `response.response.agents`, then terminate the process without sending a user message:

```json
{"type":"control_request","request_id":"config-only","request":{"subtype":"initialize"}}
```

Copilot discovery used `copilot --acp --disable-builtin-mcps` with JSON-RPC `initialize` (protocolVersion 1) followed by `session/new` (repository cwd, empty mcpServers). The failure is captured verbatim in copilot-acp.json. No session/prompt request was sent. SDK/ACP interfaces can evolve; use the checked client versions when reproducing these observations.

## Adapter sources and supported shape

Current official documents were checked during this audit:

- [Codex subagents](https://developers.openai.com/codex/multi-agent/): project `.codex/agents/*.toml`, required name/description/developer_instructions and supported per-agent config overrides.
- [GitHub custom agent configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration): Markdown profiles with description frontmatter and optional tool aliases; absent tool restrictions inherit all tools. IDE/cloud handoffs are not assumed portable.
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents): project `.claude/agents/*.md`, name/description plus prompt body and optional tools.
- [Codex app server](https://developers.openai.com/codex/app-server/) and [Claude CLI](https://code.claude.com/docs/en/cli-reference): initialization/configuration interfaces used for non-model checks.

Review profiles use read-only Codex sandboxing. UX/release inspection profiles restrict Claude/Copilot to read/search; QA/security include execution tools for rerunning checks, with task-scoped write authority still governed by protocol. Tool permissions are not semantically identical across providers. Host capture can persist reviewer output when agent inspection tools have no write capability.

## Usage

Run from repository root with Python 3.11+ (`py -3.12` on this audited Windows host):

```text
python scripts/agent_sync.py check
python scripts/orchestrate.py validate
python scripts/orchestrate.py packet .ai/tasks/AUDIT-001.json --provider codex --output work/packet.json
python scripts/orchestrate.py verify work/packet.json
python scripts/package_check.py
python -m unittest discover -s scripts -p "test_*.py" -v
```

AUDIT-001 pins the initial review base. It intentionally becomes stale after new commits; do not rewrite historical evidence merely to make it executable. A new authorized follow-up task must record the current revision, scope, dependencies and reviewer. A fresh packet is mandatory after input or revision changes. A SHA-256 digest detects accidental drift; it is not a signed approval or proof of author identity. The harness does not invoke clients, grant permissions, send messages or merge work.

## Review follow-up

The independent PR review adds strict schema-2 packet reconstruction, full governing-source hashes, protected-directory ancestor/alias checks, type validation, reviewer-mode checks and profile-drift prerequisites. Generated Copilot profiles now opt in to custom instructions when used as CLI subagents. The orchestrator has an explicit delegation tool alias and a sequential specialist contract. See [the independent findings](../audit/PR1_INDEPENDENT_REVIEW.md) and [current Copilot guidance](../plan/COPILOT_EXECUTION.md). Historical client observations above are preserved; these tooling changes do not claim to resolve account credentials or prove new model execution.
