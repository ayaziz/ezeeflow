# Domain and command contracts

Status: implementation specification under APPROVED_DECISIONS.md; detailed contracts/evidence and execution still require their scoped gates. This is not application code. Source: master sections 01, 04, 05, 13, 14. Rules BR-01–BR-14 are defined in PRODUCT_FLOWS.md.

Rule anchors: BR-02 settlement; BR-03 idempotency; BR-05 money; BR-09 allocation bounds. These contracts implement the proposed behavioral definitions in PRODUCT_FLOWS.md.

## Shared command protocol

All mutation entry points (native UI, voice review, import and optional sync) call a typed application service. Envelope fields: schemaVersion=1, workspaceId UUID, commandId UUID, commandType enum, aggregateId UUID, expectedRevision nonnegative integer, capturedAt UTC instant, effectiveLocalDate ISO date, timezone IANA ID, provenanceIds UUID array and payload object. Do not put binary floating-point amounts in a payload: money is `{minorUnits: signed integer serialized as decimal string, currency: ISO currency code, exponent: integer}`. Validate exponent from the approved currency registry, positive magnitudes for command inputs, storage range and arithmetic overflow. IDs are generated once before submission and survive retries. Canonical payload hashing uses sorted keys, explicit nulls, UTF-8 and normalized decimal strings; canonicalization version is persisted with the command.

Result is `{commandId, status, aggregateId, revision, journalIds, allocationIds, warnings}`. Errors are VALIDATION(field,reason), NEEDS_REVIEW(missingFields), CONFLICT(currentRevision), DUPLICATE_PAYLOAD_MISMATCH, OVERLAP(conflictingIds), QUOTA(capability), CAPABILITY_UNAVAILABLE or STORAGE_RETRYABLE. Errors never partially commit. UI retains draft on all failures. No SQL, model-generated code or arbitrary tool names are accepted as commands.

| Command | Required payload | Atomic changes and guards |
|---|---|---|
| OpenAccount | space, currency, label, opening money, effective date | Account + opening journal + dedup; reject duplicate ID |
| RecordExpense / RecordIncome | account, category, money, date, optional property | Journal + source link + projection invalidation; same scope/currency |
| Transfer | sourceAccount, destinationAccount, money | Both postings; accounts distinct, same currency in first slice |
| CorrectJournal | originalJournalId, reason, replacement | Reversal + replacement + allocation repair; revision check |
| CreateSchedule | amount or explicitly unknown, currency, recurrence, timezone, lead offsets | Series + first occurrences; no journal |
| SettleObligation | obligation, existingTransaction OR new settlement | One journal if needed + allocation; exclusive choice |
| ConfirmBooking | unit, dates, guest reference, pricing; optional quote ID/version for quote-backed bookings | Direct S10 voice/manual bookings need no quote. If a quote is linked, validate its ID/version/expiry. Availability reservation + booking + obligations; no receipt |
| AllocateReceipt | receipt, obligation, money | Allocation only, remaining amounts rechecked in transaction |
| CancelBooking / RefundReceipt | booking or receipt, reason, confirmed settlement where applicable | Release nights / cancel dues / explicit reversal links; preserve history |
| ConvertOpportunity | opportunity, quote ID/version, expected unit revision | One booking + obligations + opportunity link; recheck expiry/availability |
| ReviewCaptureBatch | ordered ready draft IDs and expected versions | All selected commands succeed or none; stable batch command ID |

## Storage schema and integrity

Every table has workspace_id; cross-aggregate foreign keys include workspace_id. All authoritative rows have UUID primary identity, revision, created_at and schema_version. Immutable journal rows are append-only. Local database transaction is the concurrency boundary; network calls never occur inside it.

| Entity | Additional required fields | Constraints / indexes |
|---|---|---|
| Space / Account | type, name / space_id, currency, exponent, archived_at | Account currency immutable after posting; workspace + space index |
| Journal / Posting | command_id, operation_sequence, effective_date, reversal_of / journal_id, account_id, signed_minor_units, currency | Journal identity is unique by workspace + journal_id; one CommandReceipt may link many journals (correction reversal/replacement, batch). Optional unique workspace + command_id + operation_sequence, never command_id alone. Balanced debit/credit per currency; index account/date |
| CommandReceipt | command_id, canonical_hash, canonical_version, result | Unique workspace + command_id; same transaction as effect |
| CaptureEvent / Draft | channel, external_id, source_hash, parser_version / event_id, state, typed_payload | Unique workspace/channel/external_id when present; unresolved queue index |
| Property / Unit | space_id, cost_basis / property_id, local_timezone | Unit scoped to one property; alias uniqueness after normalization |
| Booking / Hold | unit_id, start_date, end_date, status, expires_at | start < end; index unit/status/date; overlap guarded within serialized transaction |
| Lease / Obligation | unit_id, date range, schedule / source_id, occurrence_key, due_date, amount | Unique workspace + source + occurrence; amount unknown never treated as zero |
| Allocation | receipt_journal_id, obligation_id, minor_units, reversal_of | Currency/scope match; positive amount; aggregate bounds checked transactionally |
| Contact / Message | normalized identity, consent / channel, external_id, contact_id | Workspace-only identity matching; retention metadata |
| Opportunity / Quote | stage, contact_id, booking_id / version, expiry, pricing snapshot | Unique converted opportunity booking; immutable shared quote versions |
| Reminder | occurrence_id, local_time, timezone, platform_id, status | Unique reminder purpose/occurrence/offset; reschedule idempotently |
| Outbox / Tombstone | event_id, aggregate_revision, retry_at, acknowledged_at / deleted_id | Unique event_id; no raw private payloads in notification pushes |

No cached balance is authoritative. Rebuild projections from journal; migration must preserve postings, IDs, allocation bounds and command receipts. Attachments live outside DB with hash, protected path and transactional lifecycle marker. Backup exports a versioned manifest, encrypted DB/attachments, integrity checks and key/recovery metadata. Restore validates before replacing live storage; use staged restore with rollback on failure. Never overwrite a good store with partial import. Schema downgrade is unsupported unless an explicit tested migration exists.

## Proposed ledger examples and test vectors

These are internal product fixtures in EGP, not statutory accounting or tax advice. Convention: positive debit, negative credit. The base source is master section 04 and section 14; D14 policy is approved: earned rent per completed local rental night, independently of cash timing; contractual schedules and implementation evidence remain pending.

| Event | Debits | Credits | Expected effect |
|---|---|---|---|
| Opening 100.00 | Bank 10000 | Opening equity 10000 | Bank 10000 |
| Expense 12.50 | Groceries expense 1250 | Bank 1250 | Bank 8750 |
| Transfer 20.00 | Cash 2000 | Bank 2000 | Combined funds unchanged; income 0 |
| Refund expense 2.50 | Bank 250 | Groceries expense 250 | Net expense 1000 |
| Refundable security 50.00 | Bank 5000 | Security deposit liability 5000 | Revenue 0 |
| Advance rent 50.00 | Bank 5000 | Unearned rent liability 5000 | Earned revenue 0 until approved recognition event |
| Earn rent 10.00 | Unearned rent liability 1000 | Rental revenue 1000 | Bank unchanged |

Booking fixture: 20–25 Dec 2026, five nights × EGP 3500 = EGP 17500. Declared EGP 5000 advance has zero ledger effect until settlement. Existing receipt allocation EGP 5000 leaves obligation EGP 12500, with exactly one receipt. Reject allocation EGP 5000.01 from that receipt. A second allocation replay returns original result. A matching EGP 5000 message alone is insufficient proof of booking identity or settlement.

## Approved beta and entitlement contract

Proposed entitlement grant fields are grant_id, workspace_id, source (beta, complimentary or verified_store), policy_version, capability_set, issued_at, optional_valid_until, revoked_at and notice_state. These are contract fields, not an implemented schema. Under approved D07 the initial beta grant has no fixed expiry and requires no payment/receipt. Capability availability remains a separate device/feature check; unavailable features are not promised by a full-access grant. A null beta expiry is not a lifetime promise. Permanent complimentary grants require an explicit owner choice. Later restrictions require advance notice without automatic charging or data loss; the exact notice interval and offline revocation delivery remain configuration/design work. D15's verified-store expiry/revalidation rules govern paid grants only; an unverified purchase cannot override an independent valid beta grant.
