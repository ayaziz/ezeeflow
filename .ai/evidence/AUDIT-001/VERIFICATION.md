# Verification evidence

Date: 11 December 2026. Baseline revision: d022523cc4fa0218daced514491fc97038623c58 plus the proposed working diff on review/greenfield-spec-agent-audit. This is author verification, not independent review or owner acceptance.

The checked environment is Windows with the Python 3.12 host interpreter. Python emitted an environment prefix diagnostic but completed the checks successfully. CI specifies Python 3.11 on Windows and Linux. Commands and actual final outputs are in checks.txt; sanitized client observations are client-probes.json and copilot-acp.json.

Required checks: package baseline hashes and counts; UTF-8/LF profile generation and no drift; twenty canonical role contracts and sixty profiles; nineteen uniquely owned rules; local documentation links; thirteen orchestration tests; deterministic packets for Codex/Copilot/Claude and packet digest/source/revision verification. The negative cases include unauthorized implementation, missing authorization, stale/tampered packets, changed governing input, unsafe paths, protected references, unresolved dependencies, unknown roles/rules, unready task states and self-review.

Original references are preserved byte-for-byte, including all DOCX/PNG/HTML/tokens. The project state still forbids implementation. No application code, infrastructure configuration or fabricated product execution evidence is added. No model turn is started during client checks. Independent review, end-to-end provider task execution/handover and product/device gates remain pending.

Known client failures: connector create_branch returned 403 Resource not accessible by integration; Copilot ACP session/new returned selected-account credential authority error. Initial Codex debug --strict-config was unsupported; corrected debug call and separate strict app-server startup both exited 0. Initial Windows checkout converted LF to CRLF; isolated checkout and committed .gitattributes preserve LF and existing manifest hashes.
