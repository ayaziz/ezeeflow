# Proposed architecture and operations

The approved implementation baseline is empty. Existing documents, fixtures and brand assets are reusable; no application code, cloud resource, identity provider or legacy component is a dependency. References to reusing C# or Auth0 in the master are historical options, not work items. This ADR proposal requires owner ratification under D01/D02.

## Boundaries and contracts

Native SwiftUI and Compose own presentation, lifecycle, microphone/notification permissions and secure storage. Shared KMP owns Money, lifecycle state machines, command validation, ledger, availability, allocation and query projections. Repository interfaces expose transactions and observable scoped queries. Infrastructure implements these interfaces with a storage driver selected after encryption/migration/restore proof. Platform interfaces are SpeechCapture, SecureKeyStore, NotificationScheduler, AttachmentStore and ShareImport; each returns available, denied, unsupported or retryable failure. Offline availability is a runtime capability, never inferred from OS version alone.

Presentation → application command/query ports → domain. Storage and native adapters depend inward. Optional AI returns schema-constrained drafts and has no ledger/SQL tools. Optional remote transport owns webhook verification, authentication, entitlement verification and encrypted change delivery; it cannot bypass command validation on the device. No mandatory sign-in or remote call on the core manual path. Toolchain versions, minimum OS, driver and dependency pins stay blocked under D01–D04 until tested; do not fabricate a validated matrix.

## Security and privacy requirements

BR-15 governs trust boundaries. Threats include malicious source text, spoofed financial senders, replay, hostile attachment/import, stolen device/backup, logs leaking guest information and cross-workspace access. Parse imported text as data with a fixed allowlist schema; reject embedded instructions, unsupported fields, invalid encodings, oversize input and attachment paths outside the private store. Query and command scopes are validated even when UI already selected a space. Signature verification precedes remote deserialization/tenant dispatch. Never store secrets in task packets or CI.

Keys use native secure storage; no key plaintext in backup or logs. Driver encryption and key-loss recovery need D02. App lock is distinct from database encryption. Proposed default: no retained raw audio after draft extraction/cancellation; SMS raw text off unless explicitly opted in; lock-screen notices omit money/names. Exact retention durations, legal basis, export redaction and deletion exceptions need D16. Stop consented ingestion immediately on revoke; prevent retries from resurrecting deleted data. Use synthetic fixtures only for agent work. No compliance claim is made.

## Recovery, synchronization and operations

BR-16: optional synchronization uses versioned change envelopes, workspace identity, event UUID and expected aggregate revision. Concurrent ledger edits never use last-write-wins; route to review. Recheck booking overlap at authoritative sync resolution; offline clients may create conflicting tentative changes, which must not be presented as globally guaranteed bookings. Disable shared booking confirmation until D08 chooses a reservation authority. Tombstones propagate and backups disclose retention limitations. Single-device operation remains the first supported consistency model.

Outbox entries persist with domain effect; delivery failure retries with bounded exponential backoff and jitter, then visible intervention. Acknowledgement replay is safe. Remote failure must never roll back a committed local expense. Notifications are best-effort signals; the in-app due queue is authoritative. Rebuild schedules after restart, timezone or permission changes using stable occurrence IDs.

BR-17: diagnostics expose only command IDs, redacted error codes, versions, durations, queue age and capability status. Do not log raw audio/text, account identifiers, names or balances. Crash recovery, corrupt backup, full disk, migration interruption, permission revocation and expired tokens have recovery instructions and synthetic test cases. No infrastructure is provisioned by this review.

## CI and release design

BR-18: documentation/agent CI runs Python 3.11+ checks, generated-profile drift, task packet negative tests and immutable asset hashes on Windows/Linux. Application CI is a future specification: domain and property tests → storage/migration fixtures → Android tests → macOS iOS builds → native screenshots/accessibility → physical-device capture/background tests → independent review → owner gate. Do not add fake app builds to report green. Required branches/status checks and signing/secrets need owner setup. Release requires privacy/store and device evidence; documentation checks cannot satisfy a product gate.
