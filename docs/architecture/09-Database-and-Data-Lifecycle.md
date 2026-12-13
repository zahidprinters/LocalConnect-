# 09-Database-and-Data-Lifecycle (Expanded Security Design — Draft)

LocalConnect — Database and Data Lifecycle — Security Design

**Status:** Planning draft only. SQLite with whole-database encryption is owner-approved in principle under D-016. The provider/version, key hierarchy, schema, retention behavior, protocol-dependent storage and backup mechanism remain subject to evidence, review and owner approval; this document is not an implementation contract.

All concrete schema examples, retention limits, API cutoffs, provider behavior and key handling in this draft are provisional. F-024 remains open; no specific encrypted-database provider/version or schema is approved.

## Encryption strategy

### Encryption scope

| Data area | Encryption | Key storage | Rationale |
|-----------|-----------|-------------|-----------|
| Identity credential private material | Provider, generation, wrapping and exportability are unselected | Key-role and recovery policy require owner approval | No cross-device recovery behavior is approved |
| Device credential private material | Provider, generation and exportability are unselected | Protection requirements must be defined under F-008 | New-device provisioning behavior is unselected |
| Session / ratchet state | Protocol-dependent | Database encryption key (DEK), if selected | Persistence and recovery behavior are proposals; see F-001 |
| Message content | Protocol-dependent | Selected session protocol + at-rest protection, if approved | Readable history after device replacement is unresolved (F-011/R-22) |
| Message keys | Protocol-dependent | Protocol-selected key lifecycle | Retention and memory handling must follow selected protocol |
| Database file | Whole-database encryption direction approved; exact implementation provider and cipher configuration remain open | Database encryption key hierarchy not yet approved | Provider, migration, ABI and recovery behavior require verification |
| File attachments | Candidate: XChaCha20-Poly1305 | Candidate per-file key | At-rest protection and erasure behavior require review |
| Backup archive | Candidate: XChaCha20-Poly1305 | Candidate: user password-derived key | Format/KDF parameters and readable-history policy are not approved; do not implement from this table alone |

**Identity distinction:** The LocalConnect ID is a public identifier derived from the ISK public key. It is not a private key and does not require encryption at rest. Only the ISK/IDK private key material is encrypted and protected as described above. The LocalConnect ID itself may be stored in plaintext in the contact and conversation tables as a reference identifier.

**Non-normative proposal:** The draft describes message ciphertext encrypted at rest under the DEK and session state persisted to support same-device session recovery. Message-key derivation, checkpoint retention, backup inclusion, new-device history readability and protocol-specific state handling are unresolved under F-001/R-22. No specific retention limit or history-restoration behavior is approved.

### Restore security (new device)

This sequence is a planning checklist, not an approved recovery flow. Device-key generation, password-based archive decryption, integrity/version validation, identity-key import, history restoration, session re-establishment, contact notification and old-device invalidation require the protocol and owner decisions recorded under F-001, F-011, F-012 and F-016. Archive identifiers remain metadata only and provide no rollback guarantee.

### Recovery security

- A protected backup/recovery design has not been approved; key derivation, archive format, identity-key handling and recovery UX remain open.
- No anti-rollback guarantee is made. The owner deferred mechanism selection until before a future recovery/restore feature; database generation metadata is not an independent rollback anchor.
- Device-key replacement and session establishment on a new device are proposed behavior, pending protocol selection and owner approval.
- Backup/restore scope was approved for first release by Nadeem Abbas on 10 December 2026. The exact promise, archive format, key hierarchy, recovery UX and mechanism remain unapproved under R-22 and require independent review.

### Database encryption key management — candidate model only

The steps below describe a planning candidate, not an approved key hierarchy, provider or implementation contract. F-008 and F-012 remain open.

1. **DEK (Database Encryption Key)** encrypts all database contents at rest. Generated on first app launch.
2. **KEK (Key Encryption Key)** may wrap the DEK under a future approved design. Android Keystore is one provider candidate; no KEK role or provider is approved.
3. A wrapped DEK may be stored in app-private storage if approved. Key custody and exportability are unselected.
4. Android Keystore does not provide a general-purpose monotonic counter API. No implementation may claim a complete anti-rollback guarantee from application metadata.
5. Startup and in-memory key handling must follow the approved provider and database design.
6. Memory clearing is best-effort; managed-runtime garbage collection, copies and compiler behavior prevent a guarantee of complete zeroization.
7. A password-based DEK recovery wrapper is only a candidate. Its format, KDF parameters/version, salt, nonce, authenticated metadata, enrollment and recovery UX are unapproved; do not claim this path is implementable until specified and reviewed.
8. Unavailable or invalid key material must fail safely; recovery, reset and user-facing behavior require an approved policy.

### Message encryption and persistence

**Protocol and storage behavior are not approved.** The detailed X3DH/Double-Ratchet-derived persistence and key-retention text elsewhere in this document is a non-normative proposal pending F-001; it must not be used as an implementation contract.

The selected protocol and owner-approved R-22 policy must determine message-key handling, encrypted database contents, same-device session recovery, new-device history readability, backup inclusion, and key retirement. Managed-runtime memory clearing remains best-effort. Until those decisions are recorded, neither readable-history nor ciphertext-only restore is promised.

### Key type distinction (protocol-dependent under F-001)

The following key categories are distinct and must not be conflated:

| Key category | Description | Persistence approval |
|--------------|-------------|---------------------|
| Message encryption keys | Keys used to encrypt/decrypt individual message ciphertext | Protocol-selected lifecycle; not approved for persistent storage here |
| Ratchet state | Current chain keys, counters, and DH state for active sessions | Protocol-dependent; no persistence behavior approved under F-001 |
| Previous receiving-chain checkpoints | Checkpointed state for out-of-order message handling | Protocol-dependent; retention limit not selected here |
| Skipped-message keys | Keys for messages received out of order | Protocol-dependent; retention window not selected here |
| Database encryption key (DEK) | Encrypts database file contents at rest | Addressed separately under "Database encryption key management" |

No key category may be persistently stored or migrated until F-001 selects a protocol and the owner approves the key-lifecycle policy. Do not treat ratchet state persistence as implicit permission to persist message-key material.

### Proposed survival scenarios (not approved)

The following scenarios describe proposed behavior only. Ratchet state, chain keys, counters, and DH keys are protocol-dependent under F-001. No persistence behavior for ratchet state or message keys is approved until F-001 selects a protocol and the owner approves the key-lifecycle policy.

| Scenario | Proposed behavior (pending F-001) |
|----------|-----------------------------------|
| Process termination | Session/ratchet state handling pending protocol selection; no restoration behavior approved |
| Phone restart | Same as process termination; no state restoration approved |
| Failed message delivery | Message stays in outgoing queue; retry behavior pending protocol selection |
| Database migration | Schema migration pending protocol selection; no ratchet state migration behavior approved |
| Backup and restore | Scope approved for first release; implementation and user promises remain blocked on R-22 policy, protocol/key decisions and independent recovery review |

### Atomic database/session updates (proposed, pending F-001)

All message writes and any associated state updates must be atomic. Ratchet state, chain keys, counters, and DH keys are protocol-dependent under F-001; no specific ratchet state persistence behavior is approved until F-001 selects a protocol.

Proposed transaction pattern (not approved as implementation contract):
1. Begin database transaction.
2. Write message to message table.
3. Update any protocol-dependent state (chain keys, counters, DH keys) as specified by the selected protocol under F-001.
4. Commit transaction.
5. Only after commit: request best-effort clearing of the message-key buffer; complete zeroization is not guaranteed in a managed runtime.
6. On failure: rollback transaction; retain previous state; do not advance message counter.

### Anti-rollback protection — limitations and design

**Anti-rollback protection has limited scope and must not be overclaimed.**

Android Keystore does not provide a general-purpose monotonic counter API. The design must not describe a Keystore generation counter as an implemented or guaranteed primitive.

Permitted guarantees:
1. Detect and report consistency differences or interrupted writes within application state where a reliable trusted comparison point exists.
2. Prevent partial database updates through transaction semantics.
3. On same-device restore, warn about or reject older application state only when the implementation has a tested, independently maintained trusted value.
4. Apply session restoration or replacement only as specified by the selected protocol and owner-approved recovery policy; no session-restoration behavior is approved here.

Explicit limitations:
1. A complete old database restore can restore its generation and ratchet metadata together, bypassing application-only comparison.
2. A new device has no prior trusted generation value, so first restore has no rollback comparison.
3. A backup identifier or timestamp is metadata, not independent anti-rollback evidence.
4. The design makes no physical-forensic or full backup restoration guarantee.

### Old message key erasure

- Message keys are cleared from application-controlled buffers on a best-effort basis immediately after encryption (sender) or decryption (recipient); complete managed-runtime zeroization is not guaranteed.
- When using a ratchet implementation selected under F-001, retired chain keys must be discarded according to that protocol's specified behavior; no custom chain-key lifetime or erasure guarantee is selected here.
- Any skipped-message-key retention limit must be defined by the selected protocol and implementation review; the draft's proposed limit is not normative.

## Backup and restore

### Backup and restore proposal (not approved)

- Cryptographic construction, KDF, parameters, archive format and recovery UX remain unresolved under F-012.
- Archive contents, including identity keys, message-history ciphertext, contacts, settings and device/session metadata, remain unresolved under F-011/R-22. This draft does not promise readable-history recovery or ciphertext-only recovery. Restoring a backup, if implemented, must match the owner-approved R-22 behavior and the independently reviewed key hierarchy.
- User-selected backup storage and archive identifiers are proposals only. An identifier or timestamp is metadata and MUST NOT be used to claim rollback detection.
- The new-device restore sequence, identity-key import, device-key provisioning, contact notification, session re-establishment and old-device invalidation require approved protocol and product decisions. Do not treat earlier step-by-step text as an approved recovery flow.

### Database encryption key (DEK) rotation

1. The design proposal rotates the DEK when the user changes their lock screen or biometric authentication, subject to the selected platform key-wrapping behavior.
2. The design proposal allows explicit DEK rotation.
3. DEK rotation re-encrypts the entire database with the new DEK.
4. The old DEK is cleared from application-controlled buffers on a best-effort basis; complete zeroization is not guaranteed in a managed runtime.
5. DEK rotation is recorded in the database audit metadata; the record is not an anti-rollback anchor.

### Lock-screen / biometric change handling

1. When the user changes their lock screen or biometric authentication, Android Keystore may invalidate hardware-backed keys.
2. If the selected provider exposes key invalidation, handle it according to the approved recovery design.
3. **Candidate recovery path:** If a future approved wrapping key becomes unavailable, recovery and user-facing behavior must follow the owner-approved design. This draft does not require or approve a DEK recovery path:
   - A user-chosen recovery password and Argon2id wrapper are only a candidate. The protected DEK-copy format, KDF parameters/version, salt, nonce, authenticated metadata and enrollment/recovery UX have not been approved.
   - Do not claim that recovery works until that format is specified and independently reviewed. If neither a valid KEK nor approved recovery material exists, the DEK is unrecoverable.
   - Password-loss and unavailable-key behavior remain unresolved and must not be represented as a product guarantee.
4. No silent software-key fallback is approved. Any downgrade/recovery path requires an explicit owner-approved security design.
5. User notification and recovery UX remain open.

### Corrupted database recovery

1. If the database file is corrupted (checksum mismatch, unreadable pages), the app refuses to start.
2. The user is prompted to restore from the most recent backup.
3. If no backup is available, the app starts with an empty database (loss of message history).
4. Corrupted database files are quarantined, not deleted, for forensic analysis.

### Deleted data remnants

1. Deleted messages and files may remain in database WAL (Write-Ahead Log) files, journal files, or temporary files until checkpointed.
2. WAL files are checkpointed regularly; deleted data is logically removed after checkpoint but may remain in flash storage due to wear levelling and filesystem behavior.
3. Temporary files are deleted; buffer clearing is best effort and does not guarantee physical flash erasure.
4. **Physical flash limitation:** Ordinary file deletion does NOT guarantee physical erasure on flash storage due to wear levelling, over-provisioning, and filesystem behavior. Deleted data may remain recoverable from flash storage even after deletion and checkpointing.
5. **Cryptographic erasure:** Destroying every usable copy of the encryption key(s) may make protected data inaccessible through supported application paths. This is not guaranteed if key copies, backups or recovery wrappers remain:
   - **Per-message deletion:** Mark message as deleted (logical purge), then destroy any per-message encryption keys if the message used per-message keys. Standard messages use the common DEK, so per-message cryptographic erasure is not possible without destroying the entire database key.
   - **Per-file attachment erasure:** Not currently guaranteed. Per-file keys stored in the encrypted database may have prior copies in WAL/journal remnants. Do not claim per-file cryptographic erasure until a reviewed key hierarchy and recoverability test demonstrate that the key cannot be recovered through supported paths.
   - **Whole-database erasure:** Destroying every usable copy of the DEK may make the database ciphertext inaccessible through supported application paths.
   - **Backup erasure:** Delete backup files; backup encryption key derived from user password cannot be destroyed without losing all backup data.

Distinguish:
- **Logical deletion:** Data marked as deleted, excluded from UI and queries.
- **Database purge/checkpoint:** Data removed from active database files but may remain in flash storage.
- **Per-file cryptographic erasure:** Not established by deleting a wrapped-key database row; requires a reviewed key hierarchy and evidence.
- **Whole-database cryptographic erasure:** Not guaranteed unless all usable DEK copies and recovery paths are accounted for and tested.

### Attachment encryption key storage

1. A historical proposal used unique per-file keys and XChaCha20-Poly1305; neither algorithm nor per-file key hierarchy is selected.
2. The current proposal stores per-file keys in the encrypted database, wrapped by the DEK; deletion of a row does not establish key erasure because older copies may remain in WAL/journal storage.
3. Attachment metadata (file name, size, hash) is stored alongside the wrapped key.
4. When a message is deleted, its attachment-key row may be logically deleted; no per-file erasure guarantee is made by this action alone.
5. Attachment files are stored in app-private storage with no world-readable permissions.

## Data deletion policies

| Data type | Local deletion | Remote deletion | Cryptographic erasure |
|-----------|---------------|-----------------|----------------------|
| Messages | Soft delete (marked deleted); physical purge after configurable period | Not supported (no server) | Not guaranteed — deleting the DEK row does not destroy ciphertext because other DEK copies may remain |
| Conversations | Soft delete; physical purge after configurable period | Not supported | Not guaranteed |
| Files | Temporary files deleted using the selected platform API; no secure-erasure guarantee is made | Not supported | Not guaranteed |
| Connection | Local relationship action follows approved F-016 policy | Typed remote revocation, if applicable, follows approved F-016 policy | Scope and enforcement remain unresolved |
| Account | App uninstall removes local data from app-private storage | Not supported | No cloud account to delete; local data remains in WAL/journal remnants until checkpointed |

**Important:** Local deletion does NOT delete from recipient's device. No server means no remote deletion capability.

### Deletion operation distinctions

| Operation | Effect | Cryptographic erasure? |
|-----------|--------|----------------------|
| App uninstall | Removes app-private files including database | Not guaranteed — WAL/journal remnants and backup copies may remain |
| Database file deletion | Removes database file from filesystem | Not guaranteed — file system remnants may persist |
| WAL/journal checkpoint | Commits pending writes and truncates journal | Not guaranteed — flash wear levelling may retain physical copies |
| Cryptographic erasure | Destroys every usable copy of the DEK | Makes ciphertext inaccessible through supported paths, but not guaranteed if key copies or backups remain |

Logical deletion, database purge/checkpoint, and cryptographic erasure are distinct operations. None of them guarantees physical flash erasure due to wear levelling, over-provisioning, and filesystem behavior.

### Deletion vs test contradiction resolution

Test T-15 verifies that deleted messages are removed from the local database. This is satisfied by soft-delete (marked as deleted, excluded from UI) followed by physical purge. The test passes when the message is no longer accessible in the UI and is physically purged after the configured retention period.

## Provisional data-retention examples (not approved requirements)

| Parameter | Default | Configurable |
|-----------|---------|--------------|
| Message history retention | All (no auto-delete) | Yes (user setting) |
| Soft-delete to physical purge | 30 days | Yes (user setting) |
| Outgoing queue retention | Until delivered or 30 days | Yes |
| Failed delivery retry limit | 10 attempts | Yes |
| File transfer max size | 100 MB (Wi-Fi), 16 MB (Bluetooth) | No (protocol limit) |
| Database max size | 2 GB | Yes (user setting) |
| Backup retention | User-managed | Yes |
| Ratchet skip-message window | 100 messages | No (protocol limit) |

## Database migration security (provider-neutral proposal)

- All migrations must be versioned using the owner-approved database provider's migration mechanism.
- Migration must preserve encrypted data (no re-encryption unless schema requires).
- Session-state migration follows the selected protocol; no specific state tables are prescribed.
- Migration tested against real existing data before release.
- Rollback plan documented for each migration.
- Failed migration: app refuses to start; user prompted to restore from backup.

## Known limitations and unresolved choices

- Full-database encryption may add startup overhead; quantify after the provider and key design are selected.
- Android Keystore support and any fallback require provider/API compatibility verification; no fallback is approved.
- Remote message deletion not possible (serverless design).
- Backup password recovery and device-credential migration behavior remain unapproved owner decisions.

## Database v1 design (proposed; pending F-024 and owner approval)

The following is a coherent v1 database design presented for review. It is NOT approved: F-024 remains open, no provider or schema is authorized, and no implementation is permitted until F-001 selects a protocol, D-010/F-023 approve the architecture, and the owner approves D-010.

### 1. Database provider proposal (pending approval)
Provider: SQLite (Android framework `android.database.sqlite`) with SQLCipher for at-rest database-file encryption, pending verification of license, maintenance, Android/ABI compatibility and CVE history under F-019/F-024. No provider is approved by this document.

### 2. Version 1 schema
All tables are encrypted at rest by the database DEK (whole-file encryption via SQLCipher). Application-layer private key material is additionally wrapped by a KEK (pending F-008/F-012 provider approval).

| Table | Purpose | Primary key |
|-------|---------|-------------|
| `identities` | Local identity(s); public LocalConnect ID reference | `identity_id` INTEGER PK |
| `devices` | Device credentials provisioned under an identity | `device_id` INTEGER PK |
| `trust_relationships` | One row per peer relationship | `relationship_id` INTEGER PK |
| `trust_state` | Durable ACCEPTED state + signed CONFIRM_RECEIVED ref (F-015) | `relationship_id` INTEGER PK |
| `outbox` | Durable signed outbound responses/retries (F-015) | `outbox_id` INTEGER PK |
| `messages` | Sent/received message records with delivery state | `message_id` INTEGER PK |
| `quarantine` | Pre-acceptance ciphertext buffer (F-015/F-016) | `quarantine_id` INTEGER PK |
| `attachments` | Attachment metadata + wrapped per-file key | `attachment_id` INTEGER PK |
| `db_meta` | Schema version, DEK rotation, migration bookkeeping | `key` TEXT PK |

Key columns and indexes (exact types pending provider selection):
- `identities`: `local_connect_id` TEXT UNIQUE (plaintext public reference), `isk_private_key_encrypted` BLOB, `created_at` INTEGER.
- `devices`: `identity_id` INTEGER FK → `identities`, `device_private_key_encrypted` BLOB, `created_at` INTEGER.
- `trust_relationships`: `local_identity_id` INTEGER FK → `identities`, `peer_local_connect_id` TEXT (plaintext reference), `peer_identity_public_key` BLOB, `state` TEXT, `created_at`, `updated_at`. Index on `(local_identity_id, peer_local_connect_id)` and `state`.
- `trust_state`: `accepted_at` INTEGER, `transcript_hash` BLOB, `confirm_ref` TEXT (points to `outbox.outbox_id`). One row per ACCEPTED relationship.
- `outbox`: `relationship_id` INTEGER FK → `trust_relationships`, `message_type` TEXT, `ciphertext_blob` BLOB, `nonce` BLOB, `created_at` INTEGER, `retry_count` INTEGER DEFAULT 0, `last_attempt_at` INTEGER, `ack_condition_met` INTEGER DEFAULT 0, `retention_until` INTEGER. Index on `relationship_id` and `ack_condition_met`.
- `messages`: `relationship_id` INTEGER FK, `direction` TEXT (inbound/outbound), `ciphertext_blob` BLOB, `timestamp` INTEGER, `delivery_state` TEXT, `is_quarantined` INTEGER DEFAULT 0. Index on `delivery_state`.
- `quarantine`: `message_id` INTEGER FK → `messages`, `ciphertext_blob` BLOB, `received_at` INTEGER, `expires_at` INTEGER. Index on `expires_at`.
- `attachments`: `message_id` INTEGER FK → `messages`, `file_name` TEXT, `size` INTEGER, `hash` BLOB (SHA-256), `wrapped_key_blob` BLOB, `storage_path` TEXT.

**Entity ownership & relationships:** one identity owns many devices; one local identity has many trust_relationships; one trust_relationship has one trust_state and many outbox rows and messages; one message may have one attachment. Peer `local_connect_id` is stored as a plaintext reference identifier only (not secret).

### 3. Encryption boundaries and key lifecycle

The following legacy schema/key table is a conceptual proposal only. D-016 approves SQLite with whole-database encryption in principle; it does not select SQLCipher, AES configuration, Android Keystore roles, a DEK/KEK hierarchy or any backup behavior.

| Data area | Protection | Key | Notes |
|-----------|-----------|-----|-------|
| Whole database file | Whole-database encryption direction approved; provider/configuration pending | Key hierarchy unapproved | Applies to all tables; exact provider, version, cipher and ABI require evidence |
| Identity/device private keys | Protocol/key-lifecycle design pending | Provider and wrapping role unselected | No key may be assumed exportable or backed up |
| Message content ciphertext | Protocol-dependent (selected protocol under F-001) | Protocol session keys | Not re-encrypted by app; stored as protocol ciphertext |
| Attachment ciphertext | Protocol-dependent / per-file key candidate | Per-file key wrapped by DEK | Per-file erasure not guaranteed (WAL remnants) |

**Key lifecycle:** DEK/KEK generation, wrapping, storage, rotation, invalidation and recovery are unapproved design choices. No key hierarchy is selected by this conceptual example. Best-effort in-memory clearing does not guarantee complete zeroization in a managed runtime. No key category may be persistently stored until F-001 selects a protocol and the owner approves key lifecycle.

### 4. Migration and corruption handling
- Migrations versioned via the provider's migration mechanism; schema version stored in `db_meta`.
- Migration preserves encrypted data (no re-encryption unless schema requires); rollback plan documented per migration.
- Failed migration: enter a clear recovery/error state, preserve the original database and report a redacted diagnostic; do not auto-reset or promise restore behavior until R-22 is designed and reviewed.
- Corruption (checksum mismatch, unreadable pages): fail safely, preserve/quarantine the original data where feasible, and present only owner-approved recovery choices; never silently start with an empty database or delete the original.
- WAL/checkpoint and deletion behavior depend on the selected provider; no physical-erasure guarantee is made.

### 5. Transaction contracts for trust-state / outbox operations (F-015)
- The ACCEPTED trust state and the signed CONFIRM_RECEIVED outbox record are committed in ONE durable transaction (`trust_state` + `outbox` rows). Transmission of CONFIRM_RECEIVED happens asynchronously from the committed outbox record after commit succeeds.
- Message write + associated protocol state updates are atomic within a single transaction; on failure, rollback and retain previous state; do not advance message counter.
- Outbox removal only after an owner-approved acknowledgement/retention condition is specified and met. No fixed retention duration is approved; define bounded storage and retry behavior under F-015/F-016 review.

### 6. R-22 scope evidence
- Backup/restore scope is approved for first release by Nadeem Abbas on 10 December 2026 (OD-6/OD-7).
- Identity recovery and readable-history recovery remain separate. Their exact promise and mechanism remain unapproved under R-22.
- No anti-rollback guarantee: database generation metadata and archive IDs/timestamps are metadata, not independent rollback anchors (OD-5). Anti-rollback mechanism selection deferred until before any recovery/restore feature.
- On same-device restore, warn/reject older state only when a tested, independently maintained trusted value exists; otherwise no rollback comparison. A new device has no prior trusted generation value, so first restore has no rollback comparison.
- Independent recovery review required before any backup/restore feature is implemented.

### 7. What remains unapproved (F-024 open)
Database provider, final schema, key hierarchy (KEK role/provider), encryption-at-rest scope beyond whole-file DEK, retention limits, backup archive format/KDF, recovery UX, and anti-rollback mechanism. None of the above is an implementation contract.

## Deliverable status

Database security planning draft only. SQLite with whole-database encryption is approved in principle; the provider/key hierarchy/schema remain open (F-024), and no database implementation is authorized. Any future migration testing follows the approved M-1/M-5/M-6 scope.
