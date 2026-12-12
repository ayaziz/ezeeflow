# UI-012 privacy boundary review

## Initial review — changes requested

**Witness:** `security-reviewer` `422d3b18-f438-4df3-ad28-ceb9c5f183a8`, separate read-only context. **Revision:** `23b16a4be1bc2f180d3962da227cc3cac410690d` from `f3b6b0a4f80c94ac4a926e143a555d9cafa97679`. **Packet:** `1cd3172e9a802b9c87afc2fb8ba72c4827f5873003d49dc5244b01cb69ca4052`. The orchestrator transcribed the witness's findings. These are specification findings, not observed runtime failures. This does not replace formal UX review.

| Severity | Finding |
| --- | --- |
| High | X09 replacement and `ACCEPTANCE.md` R3–R4 require authorized, atomic restore but do not explicitly protect newer mandatory live ledger/audit history on otherwise valid restore. Verify that a valid older backup cannot destructively replace current history or bypass current privacy restrictions when preservation is unproven. Leave merge, migration and recovery protocols open. Master §14, BR-19 and UI-002 govern. |
| Medium | X10 revoke and `ACCEPTANCE.md` P2 describe immediate local stop only for the connector. Require confirmed revoke to immediately stop ingestion and unpublished work for every affected supported consented source, even a local-only source whose OS permission remains granted. Cancel changes nothing. Remote confirmation and queued disposition remain separate. BR-15 governs; UI-011's remote behavior is not an exception for local sources. |
| Medium | X10 introduction and `ACCEPTANCE.md` P4/A1 do not explicitly specify or check locked-surface privacy. Any later-approved lock-screen notice is generic, with no amounts, names, identifiers or raw content, including in announcements. Current workspace authorization is not permission to disclose on a locked surface. Keep settings, copy and native verification pending (BR-15, UI-011). |

The witness confirmed independent free beta, complimentary and paid sources; authorized read/export and basic manual finance; encrypted local backup and no write on failure, Cancel, conflict or uncertain outcome; opt-in separate from OS permission and no consent restoration; scoped deletion proof and mandatory history protections for deletion. No commercial, legal, retention or runtime approval. Driver/format, fresh-device restore, conflict/transaction evidence, grants/configuration, terms, owner/legal copy and per-platform visual evidence remain open. G0 remains pending.

**Checks and limits:** Witness independently verified profile sync and packet before and after, article/backlog hashes, prerequisite/source ancestry, frozen prompt/backlog, frozen proposals, dependency/protected scope and whitespace (exit 0). A broader product-source comparison included the authorized launch record (exit 1); it was unchanged from the work base (exit 0). Witness verified the local frozen issue mirror, not the live issue. No remotes, writes, runtime/device tests or real data.

## Re-review — findings resolved

**Witness:** same independent privacy context. **Revision:** `a4353f47b4acff3b1b1c61550ce709c12c62eafc`. **Packet:** `89f9eaee9c492a046761597fd111091ba6e5c5d55c5b6e664cdea3a129c70ec5`. All three initial findings are resolved at specification scope.

| Initial finding | Resolution |
| --- | --- |
| High — protected history on restore | X09 and R5 recheck mandatory live ledger/audit history and current restrictions at review and commit. Even a valid authorized older backup cannot proceed when preservation is unproven or proof lapses. No mutation, alternate restore, success or regrant of revoked consent. |
| Medium — immediate revoke | X10 and P2/P5 apply immediately to all affected consented sources, including local-only processing and unpublished results while OS permission remains. Cancel changes nothing. Independent sources, scoped reads, manual workflows and reviewed records remain; remote outcome and pending queue disposition are separate. |
| Medium — locked notices | X10 and P6 distinguish locked-surface privacy from scope authorization. Hypothetical notices and announcements are generic in both locales, without amounts, names, identifiers or raw content. No exact copy or settings approved. |

The witness confirmed unchanged free beta and independent grants/read/export, local encrypted backup under a user-held key, staged validation and authoritative atomic restore conditions. Profile/packet before and after, article/backlog hashes, ancestry, protected/published comparisons, unchanged S20/S21 and whitespace checks exited 0. No witness writes, remotes, services, runtime or device checks. G0 remains pending. Formal independent UX review must still examine this candidate.
