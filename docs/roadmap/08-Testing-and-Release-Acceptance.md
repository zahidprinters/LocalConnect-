# 08-Testing-and-Release-Acceptance (Expanded)

LocalConnect — Testing and Release Acceptance — Detailed Procedures

## Test environment requirements

### Supported Android versions (first release)
| Level | Version | API | Status |
|-------|---------|-----|--------|
| Minimum supported | Android 10 | API 29 | Must pass all tests |
| Intermediate | Android 13 | API 33 | Must pass all tests |
| Target | Android 16 | API 36 | Must pass all tests |
| Compile SDK | Android 17 | API 37 | Forward-compatibility build |
| Future compatibility | Android 17 | API 37 | Local-network permission handling |

### Test-device matrix (minimum)
| # | Manufacturer | Model | Android | Role |
|---|-------------|-------|---------|------|
| 1 | Google | Pixel 7 | 14 | Primary |
| 2 | Samsung | Galaxy S23 | 13 | Secondary (different OEM) |
| 3 | Xiaomi | Redmi Note 12 | 12/13 | Third (different OEM, battery restrictions) |
| 4 | OnePlus | 11 | 13 | Fourth (different OEM) |

Two devices required for all P2P tests (one of each manufacturer pair).

**Minimum API coverage:** the declared minimum is Android 10 / API 29. The device matrix above must include at least one physical or emulated API 29 device before M-0 closure; the current matrix covers API 13+ only.

### M-1 shell and diagnostics test requirements (planned; not executed)

Before M-1 implementation, allocate test IDs and define pass/fail evidence for these cases. No implementation or test execution is authorized before Gate A and separate M-1 approval:

- Startup sequencing blocks optional modules until core/database initialization succeeds; failure is explicit and does not fall back to plaintext storage.
- Feature registry rejects missing, malformed, incompatible or dependency-invalid configuration without silent defaults; optional module start/stop is repeatable and cancellation releases resources.
- Developer Mode is unavailable in release builds; debug feature controls cannot disable trust, identity verification, redaction, migration or other security gates.
- Feature enable/disable updates routes and UI safely, preserves unrelated module state and reports errors.
- Universal hooks are typed, ordered where required, bounded, cancellable and resilient to optional-module failure.
- Diagnostics/log export contain no message plaintext, passwords, tokens or private keys; size bounds, retention, rotation and explicit export consent are verified.
- Permission denial/revocation is reported and degrades safely; tests cover the selected target-SDK and real-device matrix.

### Network conditions
- Same Wi-Fi network (router).
- Mobile hotspot (both directions: A hosts B joins, B hosts A joins).
- Bluetooth only (Wi-Fi disabled).
- Internet disabled (WAN blocked; Wi-Fi LAN active for LAN tests — see T-03).
- Weak network (throttled to 1 Mbps with 100ms latency).
- Network disconnection mid-transfer.
- Hotspot with client isolation / restricted multicast.

## Detailed test procedures

### T-01: Mutual connection approval
**Procedure:**
1. Install app on Device A and Device B.
2. Both create identities.
3. Device A discovers Device B on Wi-Fi.
4. Device A sends connection request (INVITATION).
5. Verify Device B receives request (state: INVITATION_RECEIVED).
6. Verify Device A state: INVITATION_SENT.
7. Device B does NOT accept. Verify no messaging possible from A.
8. Device B accepts (INVITATION_ACCEPT). Verify Device A state: ACCEPTED_LOCAL, Device B state: ACCEPTED_REMOTE.
9. Device A confirms (INVITATION_CONFIRM). Verify Device A state: ACCEPTED_REMOTE.
10. Verify no messaging possible yet (waiting for CONFIRM_RECEIVED).
11. Device B sends CONFIRM_RECEIVED. Verify Device B state: ACCEPTED (local commit on send).
12. Device A receives CONFIRM_RECEIVED. Verify Device A state: ACCEPTED (local commit on receive).
13. Verify encrypted message can now be sent in both directions.
**Pass criteria:** No message/call possible before each device independently commits its own ACCEPTED state (Device A after receiving CONFIRM_RECEIVED, Device B after sending CONFIRM_RECEIVED); states transition per state machine; no claim that both devices know simultaneously that the other has accepted.
**Status:** Conditional on F-001 and F-021; not started

### T-02: End-to-end encryption
**Procedure:**
1. Establish trusted connection between A and B.
2. Device A sends "HELLO WORLD".
3. Capture network traffic on Wi-Fi.
4. Verify ciphertext is not plaintext "HELLO WORLD".
5. Device B decrypts and displays "HELLO WORLD".
6. Modify one byte of captured ciphertext; replay to B.
7. Verify B rejects (authentication failure).
**Pass criteria:** Captured traffic unreadable; tampered message rejected.
**Status:** Not started

### T-03: No central server
**Procedure:**
1. Block WAN/internet access on both devices while keeping Wi-Fi LAN active (e.g., disable mobile data, block WAN routing at router level, or use airplane mode then re-enable Wi-Fi).
2. Verify discovery and messaging still work on LAN.
3. Verify no outgoing connections to external IPs (network monitor).
**Pass criteria:** Full functionality with internet disabled; no external connections; LAN communication works.
**Status:** Not started

### T-04: Local encrypted messaging
**Procedure:**
1. Establish trusted connection.
2. Send 10 text messages rapidly.
3. Verify all received in order, content matches.
4. Verify message IDs unique.
**Pass criteria:** 10/10 messages delivered; content exact; order preserved.
**Status:** Not started

### T-05: Offline message queue
**Procedure:**
1. Device B goes offline (airplane mode).
2. Device A sends 5 messages.
3. Verify A shows state: Queued.
4. Device B comes online.
5. Verify A retries and delivers all 5 without duplication.
6. Verify B shows state: Delivered for all 5.
**Pass criteria:** 5/5 delivered; zero duplicates; state transitions correct.
**Status:** Not started

### T-06: Local database persistence
**Procedure:**
1. Send 3 messages.
2. Force-stop app.
3. Reopen app.
4. Verify 3 messages still present.
5. Run database migration (simulate schema change).
6. Verify existing messages intact after migration.
**Pass criteria:** Messages survive restart; migration preserves data.
**Status:** Not started

### T-07: Automatic Wi-Fi discovery (later-release, deferred)
**Procedure:**
1. Run only after automatic discovery is included in a later owner-approved release scope.
2. Resolve D-014's stable-ID vs. rotating-ID privacy conflict and complete independent privacy review before selecting the discovery design.
3. Test the approved API/target-SDK-specific discovery path on supported devices.
4. Verify only approved minimal discovery data is exposed and no unapproved stable identity or private data is broadcast.
**Pass criteria:** Matches the later approved discovery/privacy/permission contract and supported-device matrix.
**Status:** Deferred; not part of first-release acceptance and not executed.

### T-08: Mobile hotspot communication
**Procedure:**
1. Exchange connection details using the owner-approved QR/manual flow; do not rely on automatic discovery.
2. Device A creates hotspot; Device B joins and establishes the approved authenticated connection.
3. Verify messaging works.
4. Device B creates hotspot; Device A joins and repeats the test.
5. Test with different manufacturers (Pixel + Samsung) and the approved permission/target-SDK matrix.
**Pass criteria:** User-mediated setup and messaging work in both directions on tested OEMs, subject to the approved permission behavior.
**Status:** Not started

### T-09: Bluetooth fallback
**Procedure:**
1. Disable Wi-Fi on both.
2. Enable Bluetooth discovery.
3. Send small text message.
4. Verify delivery and content match.
5. Verify clearly indicated as Bluetooth fallback.
**Pass criteria:** Small message delivered; fallback indicated.
**Status:** Not started

### T-10: Voice calling
**Procedure:**
1. Establish trusted connection.
2. Device A calls Device B.
3. Verify B receives incoming call.
4. B answers; verify bidirectional audio.
5. A ends call; verify call termination.
**Pass criteria:** Call connected; audio both ways; clean termination.
**Status:** Not started

### T-11: File sharing
**Procedure:**
1. Send 5 MB photo from A to B.
2. Verify progress shown.
3. Verify B accepts before receiving.
4. Verify file integrity (SHA-256 match).
5. Interrupt transfer mid-way; resume; verify complete file.
**Pass criteria:** Transfer complete; integrity verified; resume works.
**Status:** Not started

### T-12: Groups
**Procedure:**
1. Create group with 3 trusted users.
2. Send group message.
3. Verify all members receive.
4. Remove member; verify removed member cannot decrypt future messages.
5. Add new member; verify new member cannot read pre-join messages.
**Pass criteria:** Group delivery works; key rotation on membership change.
**Status:** Not started

### T-13: Phone number optional
**Procedure:**
1. Complete setup without phone number.
2. Verify all first-release features work.
**Pass criteria:** Full functionality without phone number.
**Status:** Not started

### T-14: Internet P2P
**Procedure:**
1. Devices on different networks.
2. Attempt direct connection (requires STUN/TURN).
**Pass criteria:** Connection established or graceful failure with clear error.
**Status:** Not started

### T-15: Message editing/deletion
**Procedure:**
1. Send message.
2. Edit message; verify edit indicator shown.
3. Delete message; verify marked as deleted and excluded from UI.
4. Verify message is physically purged after the configured retention period (default 30 days).
**Pass criteria:** Edit indicator visible; soft-delete hides message from UI; physical purge removes from DB after retention period.
**Status:** Not started

### T-16: Replies/reactions
**Procedure:**
1. Reply to message; verify reply link.
2. Add reaction; verify appears on message.
**Pass criteria:** Reply linked; reaction displayed.
**Status:** Not started

### T-17: Voice messages
**Procedure:**
1. Record voice message.
2. Send and play back.
3. Verify duration displayed.
**Pass criteria:** Recording plays; duration correct.
**Status:** Not started

### T-18: Conversation search
**Procedure:**
1. Send messages containing "testphrase".
2. Search "testphrase"; verify results.
**Pass criteria:** Search returns matching messages.
**Status:** Not started

### T-19: Message forwarding
**Procedure:**
1. Forward message to another contact.
2. Verify original sender attribution preserved.
**Pass criteria:** Forwarded message shows original sender.
**Status:** Not started

### T-20: Pinned/starred messages
**Procedure:**
1. Pin message; verify appears at top.
2. Star message; verify accessible from starred list.
**Pass criteria:** Pin and star functional.
**Status:** Not started

### T-21: User reporting/abuse
**Procedure:**
1. Report user; verify local report export is generated.
2. Block reported user; verify blocked.
**Pass criteria:** Local report exported; block effective; no central reporting required.
**Status:** Not started

### T-22: Backup/restore
**Procedure:**
1. Create encrypted backup with password.
2. Install app on new device.
3. Restore from backup with password.
4. Verify identity recovery, message-history contents/readability and new-session behavior against the owner-approved R-22 policy.
5. Attempt restore with wrong password; verify failure without exposing partial plaintext.
**Pass criteria:** Restore behavior matches the approved identity and readable-history policy; wrong-password restore fails safely. This test must not encode ciphertext-only or readable-history behavior until the owner decides R-22.
**Status:** Proposed; blocked on owner-approved R-22 policy and backup format.

### T-23: Final approval acknowledgement
**Procedure:**
1. Device A sends invitation to Device B.
2. Device B accepts.
3. Device A sends confirmation.
4. Device B receives confirmation and sends CONFIRM_RECEIVED.
5. Verify Device A does NOT enable messaging until CONFIRM_RECEIVED is received and verified (Device A commits ACCEPTED on receive).
6. Verify Device B enables messaging only after CONFIRM_RECEIVED is durably recorded and sent (Device B commits ACCEPTED on send).
7. Verify Device A and Device B commit ACCEPTED at different times — Device B first (on send), Device A second (on receive).
**Pass criteria:** Each device sends only after its own durable ACCEPTED commit; Device B commits with a durable acknowledgement outbox record, Device A commits after receiving and verifying CONFIRM_RECEIVED; no claim of simultaneous mutual knowledge.
**Status:** Not started

### T-24: Approval crash recovery
**Procedure:**
1. Start approval handshake between Device A and Device B.
2. Restart Device A mid-handshake (after sending INVITATION_CONFIRM but before receiving CONFIRM_RECEIVED).
3. Verify Device A resumes from persisted state on restart.
4. On Device B, persist ACCEPTED and the signed CONFIRM_RECEIVED outbox record, then simulate process death before transmission.
5. Restart Device B and verify it retransmits the same cached signed acknowledgement when Device A retries INVITATION_CONFIRM.
6. Deliver an application ciphertext from B while A remains unaccepted; verify A quarantines it without decrypting, displaying, indexing or notifying.
7. Deliver CONFIRM_RECEIVED; verify A commits ACCEPTED and only then processes eligible quarantined content, subject to approved size/count/expiry limits.
**Pass criteria:** Trust state and response outbox survive crashes atomically; retries are idempotent; pre-acceptance content is not processed; bounds and overflow behavior match the approved design.
**Status:** Not started

### T-25: Simultaneous invitations
**Procedure:**
1. Device A and Device B send invitations to each other at the same time.
2. Verify both devices converge on the same ACCEPTED trust relationship.
3. Verify no duplicate connections or conflicting states.
**Pass criteria:** Both devices reach ACCEPTED; deterministic merge produces consistent state.
**Status:** Not started

### T-26: Selected-protocol establishment and interoperability vectors
**Procedure:**
1. After F-001 approval, use the test vectors published by the selected protocol/library, not vectors from the legacy LocalConnect construction.
2. Verify supported protocol operations and interoperability against the selected implementation's authoritative vectors.
3. Verify peer establishment outcomes match across devices where the selected protocol defines such vectors.
4. Verify invalid credentials and malformed protocol messages are rejected as specified.
**Pass criteria:** The selected protocol's authoritative vectors and interoperability requirements pass without custom protocol behavior.
**Status:** Conditional on F-001; not started

### T-27: Selected-protocol concurrent session-establishment race
**Procedure:**
1. After F-001, exercise concurrent establishment attempts using the selected protocol's documented prekey/session-state model.
2. Verify race handling, replay protection and serverless/local state behavior against the approved integration contract.
**Pass criteria:** Concurrent attempts preserve the selected protocol's documented security properties without assuming a specific prekey design.
**Status:** Conditional on F-001; not started

### T-28: Selected-protocol session-state crash consistency
**Procedure:**
1. After F-001, identify persistence and crash boundaries in the selected protocol integration.
2. Inject process termination at each documented transaction/send boundary.
3. Verify the selected protocol's state, replay protection, recovery and message-ordering behavior after restart.
**Pass criteria:** No state rollback, unsafe key reuse or unintended message duplication beyond behavior defined by the approved protocol and persistence contract.
**Status:** Conditional on F-001 and F-024; not started

### T-29: Owner-approved backup migration
**Procedure:**
1. Create encrypted backup on Device A with password.
2. Install app on Device B (different device).
3. Restore from backup on Device B.
4. Verify identity, history, device provisioning and session behavior against the owner-approved R-22 policy and reviewed recovery design.
5. Verify source-device session handling only where specified by that policy.
**Pass criteria:** Restore behavior matches the approved recovery contract; no ciphertext-only, readable-history or session-invalidation promise is assumed.
**Status:** Conditional on owner-approved R-22/F-011/F-012; not started

### T-30: Wire-protocol fuzzing
**Procedure:**
1. Send malformed frames to the application (wrong length, invalid type, bad auth tag, oversized payload).
2. Verify the application does not crash.
3. Verify malformed frames receive the rejection behavior defined by the approved wire contract.
4. Verify connection is terminated gracefully on authentication failure.
**Pass criteria:** No crashes; graceful error handling; connection terminated on auth failure.
**Status:** Not started

### T-31: Approved transport peer authentication
**Procedure:**
1. After F-009 and F-023, attempt connection using an unrelated, invalid or revoked peer credential.
2. Verify rejection and peer-to-LocalConnect-identity binding according to the approved transport and credential profile.
3. Verify proof of possession only through the approved profile; do not assume a certificate chain structure or TLS client-certificate mechanism.
**Pass criteria:** Invalid peers are rejected and accepted peers are bound to the approved identity profile.
**Status:** Conditional on F-009 and F-023; not started

### T-32: Trust revocation
**Procedure:**
1. Establish trusted connection between Device A and Device B.
2. Revoke the connection from Device A.
3. Verify Device B cannot send new messages over the existing connection.
4. Verify Device B cannot establish new sessions with Device A.
**Pass criteria:** Revoked users cannot continue communication; new sessions denied.
**Status:** Not started

### T-33: Anti-rollback limitation and trusted-anchor verification
**Procedure:**
1. Review the approved anti-rollback design and identify the independently maintained trusted value, if one has been selected.
2. Verify an archive ID, timestamp, database sequence, or log stored with the backup/database is not treated as an independent trusted anchor.
3. If no supported trusted anchor has been approved, verify the product and UI make no same-device rollback-detection guarantee.
4. Exercise interrupted database transactions and restore according to the owner-approved restore policy; verify atomicity and recovery behavior without claiming full-backup rollback prevention.
**Pass criteria:** Tested behavior matches the approved design; no unsupported Keystore counter or full-backup anti-rollback guarantee is claimed. If no independent mechanism is selected, rollback detection remains explicitly unsupported.
**Status:** Proposed; implementation evidence deferred until database/recovery design is approved.

### T-34: BLE fragmentation
**Procedure:**
1. Establish Bluetooth connection between two devices with different MTU sizes.
2. Send messages larger than the negotiated MTU.
3. Verify fragments are reassembled correctly.
4. Verify interrupted transfers can resume.
**Pass criteria:** Fragmentation and reassembly work; resume after interruption works.
**Status:** Not started

### T-35: Historical duplicate test ID
**Procedure:**
This ID remains in the historical test catalog for traceability only. Its legacy custom-X3DH procedure is retired. Run T-26 for protocol-specific establishment/interoperability after F-001.
**Pass criteria:** Not applicable as a separate scenario; covered by T-26.
**Status:** Retired duplicate; see T-26

### T-36: Selected-protocol out-of-order message handling
**Procedure:**
1. After F-001, exercise the selected protocol's documented out-of-order and replay behavior using its supported test fixtures.
2. Send valid messages in and out of order within the selected protocol's documented limits.
3. Verify duplicate/replayed messages are handled according to the selected protocol and application contract.
**Pass criteria:** Selected protocol behavior and bounded resource rules are met; no custom ratchet fields or limits are assumed.
**Status:** Conditional on F-001; not started

### T-37: Selected-protocol nonce and authenticated-data behavior
**Procedure:**
1. Verify the selected protocol/library's nonce-generation and uniqueness requirements; do not assume an algorithm or nonce length before F-001.
2. Verify authenticated-data or transcript binding as specified by the selected protocol.
3. Tamper with authenticated fields and verify rejection where the protocol exposes such inputs.
4. Verify nonce handling, uniqueness/replay controls and representation exactly as required by the selected protocol; do not assume a per-message key model or require a transmitted nonce if the protocol derives or encodes it differently.
**Pass criteria:** Selected protocol nonce requirements are satisfied; authenticated associated data cannot be altered undetected; any probabilistic uniqueness claim is stated accurately.
**Status:** Conditional on F-001; not started

### T-38: Pre-session frame authentication on Wi-Fi and BLE
**Procedure:**
1. For each approved transport and protocol phase, send malformed or unauthenticated input before and after authentication; verify bounded rejection without crash or unintended state changes.
2. Verify peer/message authentication using only the selected protocol's approved authentication and transcript-binding rules; do not assume Ed25519, HMAC, TLS exporter, or a phase name from the legacy draft.
3. Verify frame and reassembly limits against the approved wire contract.
**Pass criteria:** Invalid input is rejected, resource limits are enforced, and no send-capable application channel is exposed before peer authentication.
**Status:** Conditional on F-001 and F-023; not started

### T-39: Approved credential-chain and key-possession verification
**Procedure:**
1. After F-009, test the approved identity/device credential chain and proof-of-possession mechanism.
2. Verify invalid, expired, revoked and incorrectly bound credentials are rejected as specified.
**Pass criteria:** Behavior matches the reviewed F-009 profile; no specific certificate hierarchy or TLS mechanism is assumed.
**Status:** Conditional on F-009; not started

### T-40: Owner-approved identity and device credential backup behavior
**Procedure:**
1. After owner approval of R-22 and F-008/F-012, test backup/restore on the supported Android/API/provider matrix.
2. Verify credential inclusion, exportability, new-device provisioning, session replacement and history readability against the approved recovery contract.
3. Verify failure and unavailable-provider cases do not expose secrets or create an unintended identity.
**Pass criteria:** Behavior matches the reviewed key-lifecycle and recovery design; no key role, Android API boundary or history policy is presumed.
**Status:** Conditional on F-008/F-011/F-012 and provider selection; not started

### T-41: Backup restore behavior and rollback limitation
**Procedure:**
1. Create and integrity-validate a backup on Device A.
2. Restore it on Device A according to the owner-approved restore policy.
3. Verify the app does not infer a trusted chronological order from an archive ID or timestamp alone.
4. If the entire database and its metadata are restored from an older backup, verify the product does not claim that this is necessarily detectable.
5. Verify session-state restoration or replacement matches the selected protocol and owner-approved restore policy.
**Pass criteria:** Restore behavior matches the approved policy; any rollback protection claimed has an independently maintained trusted basis and separate evidence. Otherwise, full-backup rollback detection is stated as unsupported.
**Status:** Proposed; owner-approved restore policy required.

### T-41b: New-device restore rollback limitation
**Procedure:**
1. Create backup on Device A.
2. Restore backup on completely new Device B.
3. Verify identity recovery according to the owner-approved backup policy.
4. Verify credential provisioning and session establishment/replacement follow the approved recovery policy.
6. Verify no rollback detection is attempted on new device (no previous generation ID to compare).
**Pass criteria:** Identity/history restore matches the approved product decision; new device keys generated; fresh sessions established; no rollback detection is claimed without an independent trusted value.
**Status:** Not started

### T-42: Message ID and acknowledgement consistency
**Procedure:**
1. After F-001/F-021, send an application message using the approved message-identifier and acknowledgement fields.
2. Send the protocol-defined acknowledgement referencing that message.
3. Verify ACK is matched to the correct message.
4. Verify duplicate ACKs are handled idempotently.
**Pass criteria:** Message IDs match across message and ACK; duplicates handled.
**Status:** Not started

### T-43: Identity rotation and new-key possession verification
**Procedure:**
1. Rotate identity keys.
2. Verify contacts receive the protocol-defined identity-change information and proof of possession.
3. Verify continuity and new-credential validation according to the approved identity lifecycle.
4. Verify new sessions are not accepted until the approved re-verification process completes.
**Pass criteria:** Identity rotation matches the owner-approved credential and revocation design.
**Status:** Conditional on F-008/F-009/F-016; not started

### T-44: Database deletion — supported recovery-path verification
**Procedure:**
1. Delete messages through the application UI.
2. Verify deleted messages are excluded from UI queries (logical deletion).
3. Run the documented logical purge/checkpoint operation and verify the row is absent from supported application queries.
4. Where an approved per-file key-destruction design exists, verify the key is unavailable through supported application recovery paths and the attachment ciphertext cannot be decrypted with remaining available keys.
5. Where testing whole-database key destruction, verify the DEK is unavailable through supported application recovery paths and the database cannot be opened through supported app flows.
6. Do not use forensic-tool recovery or raw-flash impossibility as a pass criterion. Record WAL/journal and flash-remanence limitations.
**Pass criteria:** Logical deletion and supported key/ciphertext behavior match the approved design; no claim is made that ordinary deletion guarantees physical erasure or that arbitrary forensic recovery is impossible. Per-file erasure is not claimed unless its key hierarchy prevents recovery through supported paths.
**Status:** Proposed; key-erasure design and test evidence required.

### T-45: Transport switching — transaction model and deterministic resolution
**Procedure:**
1. After F-001 and F-023, establish an authenticated session using the selected protocol over Wi-Fi.
2. Send a message over Wi-Fi and persist state according to the selected protocol and approved database contract.
3. Initiate transport switch to Bluetooth on both devices simultaneously.
4. Verify deterministic resolution according to the approved transport-switch contract.
5. Verify retry/re-encryption behavior matches the selected protocol and approved delivery contract; do not reuse a message key contrary to that protocol.
6. Verify no duplicate messages after switch (message ID deduplication).
7. Verify session state remains consistent across transport switching as specified by the selected protocol.
8. Verify crash recovery: if crash occurs during switch, on restart the app resends the persisted ciphertext on the new transport.
**Pass criteria:** Switching preserves approved protocol state, message identity and duplicate-handling behavior; recovery matches the approved persistence contract.
**Status:** Conditional on F-001 and F-023; not started

### T-46: Revocation when remote device is offline — eventual delivery
**Procedure:**
1. Establish trusted connection between Device A and Device B.
2. Revoke the connection from Device A while Device B is offline.
3. Verify Device A immediately stops accepting messages/sessions from Device B (local enforcement).
4. Bring Device B back online.
5. Verify Device B receives the revocation message and transitions to REVOKED state.
6. Verify Device B cannot establish new sessions with Device A after receiving revocation.
**Pass criteria:** Local revocation enforced immediately; remote revocation processed after reconnection; revoked device cannot establish new sessions.
**Status:** Not started

### T-47: Lost acknowledgement handling
**Procedure:**
1. Establish connection between Device A and Device B.
2. Device A sends INVITATION_CONFIRM to Device B.
3. Simulate network loss: CONFIRM_RECEIVED from Device B is dropped (never reaches Device A).
4. Verify Device B commits ACCEPTED after sending CONFIRM_RECEIVED (local commit).
5. Verify Device A does NOT commit ACCEPTED (never receives CONFIRM_RECEIVED).
6. Verify Device A does not send application messages.
7. Verify Device B may send application messages after its own local ACCEPTED commit; Device A buffers those messages until it receives CONFIRM_RECEIVED and commits.
8. Device A retries INVITATION_CONFIRM after timeout.
9. Device B receives duplicate INVITATION_CONFIRM and retransmits the cached CONFIRM_RECEIVED response (idempotent).
10. Device A receives CONFIRM_RECEIVED, commits ACCEPTED.
**Pass criteria:** Device B commits ACCEPTED after sending CONFIRM_RECEIVED even if Device A never receives it; Device A waits for CONFIRM_RECEIVED before committing; Device B may send only after its own commit and Device A buffers until its commit; duplicate INVITATION_CONFIRM returns the cached CONFIRM_RECEIVED; both devices eventually reach ACCEPTED.
**Status:** Not started

## Measurable pass/fail criteria

| Metric | Target | Measurement |
|--------|--------|-------------|
| Discovery time | < 30 seconds | Stopwatch |
| Message delivery (online) | < 2 seconds | Timestamp diff |
| Message delivery (offline retry) | < 30 seconds after reconnect | Timestamp diff |
| Duplicate messages | 0 | Count of duplicate message IDs |
| File integrity | SHA-256 match | Hash comparison |
| Encryption overhead | Set after protocol selection; not yet approved | Measure against selected protocol framing and ciphertext size |
| Battery impact (idle) | < 2% per 8 hours | Battery historian |
| Database migration time | < 30 seconds | Stopwatch |

## Security test procedures

### S-01: Impersonation attempt
- Attempt to send message with forged identity key.
- **Expected:** Rejected by the selected protocol and approved identity-authentication mechanism.

### S-02: Replay attack
- Capture and retransmit a valid message.
- **Expected:** Rejected or safely deduplicated according to the selected protocol and approved replay/idempotency contract.

### S-03: Invalid signature
- Send a connection request with an invalid credential/signature according to the selected protocol profile.
- **Expected:** Rejected.

### S-04: Tampered message
- Modify one byte of encrypted message in transit.
- **Expected:** Rejected by the selected protocol's authenticated-encryption or integrity-validation mechanism.

### S-05: Unauthorized connection
- Attempt to message without approval.
- **Expected:** Blocked by trust service.

### S-06: Blocked user
- Block contact; verify new invitations discarded.
- **Expected:** Silent discard; no notification.

### S-07: Revoked identity
- Revoke connection; verify new sessions denied.
- **Expected:** Revoked contact cannot connect.

### S-08: Malformed network packets
- Send invalid data to transport layer.
- **Expected:** Graceful error; no crash.

### S-09: Invitation spam
- Send 100 rapid invitations.
- **Expected:** Rate-limited; only first N accepted.

### S-10: Compromised device
- Simulate credential compromise and follow the owner-approved identity/revocation response.
- **Expected:** Behavior matches the selected protocol and approved key lifecycle; no specific key types or session behavior are presumed.

## Release gates

| Gate | Requirement | Evidence |
|------|-------------|----------|
| G-1 | Architecture review complete | Document 02 approved |
| G-2 | Security review complete | Document 04 reviewed by Security Engineer |
| G-3 | All Level 1-3 tests pass | Test execution report |
| G-4 | All security tests pass | Security test results |
| G-5 | Acceptance checklist complete | 47 distinct scenarios. T-35 is a retired historical duplicate of T-26 and is not counted separately; T-41b is an additional scenario. |
| G-6 | Documentation updated | All docs current |
| G-7 | Human project owner approval | Signed approval |

## Deliverable status

Planning test catalog only; multiple procedures remain conditional on open protocol, architecture, recovery and scope decisions. No test execution is claimed. Execute applicable approved tests during their authorized implementation milestones.
