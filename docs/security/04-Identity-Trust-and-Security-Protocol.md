# Security Architecture Specification — Planning Draft

LocalConnect — Detailed Security Protocol Design

**Global status:** This document contains historical protocol constructions and unapproved key-lifecycle, provider and recovery proposals. Except for the requirement not to invent cryptography and the requirement for independent review, its algorithm-specific, protocol-specific and provider-specific details are non-normative. F-001, F-008, F-009, F-011 and F-012 remain open. Do not implement from this document.

## 1. Cryptographic foundations

### Unapproved primitive candidates (not protocol selections)

The values below are historical planning candidates only. None is approved, and no protocol has been selected. Do not combine these primitives into a custom protocol. The selected established protocol and its implementation determine which primitives are appropriate.

| Purpose | Algorithm | Construction | Library candidate |
|---------|-----------|--------------|-------------------|
| Identity signatures | Ed25519 | EdDSA | Libsodium / BouncyCastle |
| Identity key agreement | X25519 | Elliptic Curve Diffie-Hellman | Libsodium / BouncyCastle |
| Device signatures | Ed25519 | EdDSA | Libsodium / BouncyCastle |
| Device key agreement | X25519 | Elliptic Curve Diffie-Hellman | Libsodium / BouncyCastle |
| Message encryption | XChaCha20-Poly1305 | AEAD | Libsodium / BouncyCastle |
| Key derivation | HKDF | SHA-512 | Libsodium / BouncyCastle |
| Random generation | CSPRNG | Android SecureRandom | Android platform |
| Hashing | SHA-256 / SHA-512 | Digest | Libsodium / BouncyCastle |
| Password hashing | Argon2id | Memory-hard KDF | Libsodium |

**Rule:** Never implement custom cryptographic algorithms. All crypto uses established, maintained libraries.

**⚠️ CRITICAL: Custom protocol requires independent expert review**

The session establishment protocol described in section 2 is a **custom X3DH-derived construction**. It has NOT been reviewed by an independent cryptographer and is NOT Signal-compatible.

**M-0 gate:** The current custom protocol text is a non-normative proposal, not an implementation contract. Do not implement it. First obtain an owner-approved protocol decision and a written review from a qualified independent cryptography specialist of the selected protocol and its integration.

**License note:** Exact library and license compatibility remain unverified. Primitive libraries do not provide a complete messaging protocol.

### Historical protocol material (not selected)

The current custom X3DH-derived key establishment and Double Ratchet-derived message encryption text is retained for audit context only. Protocol selection is pending; it is **NOT an approved implementation contract** and is **NOT Signal-compatible**.

The historical proposal below mentions Ed25519 signing keys, X25519 DH keys, HKDF-SHA512 and XChaCha20-Poly1305. These are not approved primitive choices or an approved construction.

```
Historical identity-signing-key proposal (algorithm not selected)
    │
    ├─ binds → Identity credential            [profile not selected]
    ├─ binds → Device credential              [profile not selected]
    ├─ binds → Session-establishment material [protocol not selected]
    └─ signs → QR Code (identity invitation)
```

```
Historical device-credential proposal (algorithm not selected)
    │
    └─ authenticates → Transport credential (profile not selected)
```

### Historical X3DH-derived session establishment (non-normative; do not implement)

This section is retained for audit context only. F-001 is unresolved; none of the algorithms or state transitions below is approved for implementation. In particular, the currently described DH ratchet root-key derivation is incomplete and must not be used. Replace this section with the selected protocol's authoritative behavior and integration contract after owner approval and independent review.

LocalConnect uses a custom X3DH-derived key establishment protocol. It is NOT Signal-compatible. The following specification is retained for audit context only. It is NOT complete, NOT self-contained, and NOT an implementation contract. F-001 is unresolved; none of the algorithms or state transitions below is approved for implementation.

**Key derivation function:** HKDF-SHA512.
- Extract: HKDF-Extract(salt, IKM) → PRK
- Expand: HKDF-Expand(PRK, info, L) → OKM of length L bytes
- Domain separation: Different info strings for root key vs chain keys vs message keys
- Salt: All zeros (32 bytes of 0x00) for the initial extract; random salt for session resumption

**Session establishment protocol:**

**Step 1 — Fetch prekey bundle**
Device A fetches Device B's signed prekey bundle over an authenticated transport (TLS or signed wire frame). The bundle contains:
- Identity DH Key public key (IDK_B)
- Signed Prekey public key (SPK_B) with Ed25519 signature by Identity Signing Key (ISK_B)
- One-time Prekey public key(s) (OPK_B) [optional]
- Bundle signature authenticating all bundle fields by ISK_B

**Step 2 — Generate ephemeral key**
Device A generates ephemeral X25519 key pair (EK_A).

**Step 3 — Perform Diffie-Hellman exchanges**
All DH operations use X25519:
- DH1 = X25519(EK_A_private, IDK_B_public) → ephemeral vs identity DH
- DH2 = X25519(IDK_A_private, SPK_B_public) → identity DH vs signed prekey
- DH3 = X25519(EK_A_private, SPK_B_public) → ephemeral vs signed prekey
- DH4 = X25519(EK_A_private, OPK_B_public) → ephemeral vs one-time prekey [optional, only if OPK available]

**Step 4 — Key derivation**
Z = DH1 || DH2 || DH3 || [DH4 if available]
PRK = HKDF-Extract(salt=0x00*32, IKM=Z)

Root key derivation:
- RK = HKDF-Expand(PRK, info="LocalConnect X3DH root key", L=32)

Chain key derivation:
- CK_AB_send = HKDF-Expand(PRK, info="LocalConnect X3DH chain key sender=A receiver=B", L=32)
- CK_AB_recv = HKDF-Expand(PRK, info="LocalConnect X3DH chain key sender=B receiver=A", L=32)

Device A (initiator) sends using CK_AB_send and receives using CK_AB_recv.
Device B (responder) sends using CK_AB_recv and receives using CK_AB_send.

Both devices derive CK_AB_send and CK_AB_recv identically from the same PRK. Device A encrypts outgoing messages with CK_AB_send; Device B decrypts them using CK_AB_send. Device B encrypts outgoing messages with CK_AB_recv; Device A decrypts them using CK_AB_recv.

Session ID derivation:
- SID = HKDF-Expand(PRK, info="LocalConnect X3DH session ID", L=32)

Session binding:
- Session transcript hash: STH = SHA-256(IDK_A || IDK_B || EK_A_public || SPK_B_public || [OPK_B_public if used])
**Note on F-004:** STH references EK_A_public, which IS exchanged in the initial handshake (line 111). EK_B_public is NOT in STH at line 104. EK_B_public does not exist in the initial handshake per line 111; it is generated by Device B during session establishment initiation and included in SESSION_INIT if Device B initiates. If EK_B_public binding is required for B-initiated sessions, that requires protocol selection under F-001 and separate definition. Do not implement session binding until F-001 is resolved.
- Device A binds: SID || STH || "LocalConnect initiator" || Protocol version 1
- Device B binds: SID || STH || "LocalConnect responder" || Protocol version 1
- Both devices must compute identical SID and STH before accepting the session
- The session transcript hash is included in the AAD of every Double Ratchet message

**Note:** EK_A_public is the only ephemeral public key exchanged in this handshake. EK_B_public does not exist in the initial handshake; EK_B_public is generated by Device B during session establishment initiation and is included in SESSION_INIT if Device B initiates. During Double Ratchet steps, each device generates its own fresh ephemeral DH key pair.

**Step 5 — Send session initiation**
Device A sends SESSION_INIT containing:
- Initiator's Identity DH Key public key (IDK_A)
- Ephemeral public key (EK_A_public)
- SPK_ID used (0xFFFF if none)
- OPK_ID used (0xFFFF if none)
- Ciphertext: XChaCha20-Poly1305-encrypted first application message, authenticated with AAD containing both identities and SID

The ciphertext does NOT contain any private key material or ratchet state — only the encrypted first message.

**Step 6 — Receive session initiation**
Device B receives SESSION_INIT, retrieves its private keys, performs matching DH exchanges:
- DH1' = X25519(IDK_B_private, EK_A_public)
- DH2' = X25519(SPK_B_private, IDK_A_public)
- DH3' = X25519(SPK_B_private, EK_A_public)
- DH4' = X25519(OPK_B_private, EK_A_public) [optional, OPK consumed and deleted]

Device B derives identical RK, CK_AB_send, CK_AB_recv, SID using the same HKDF-SHA512 construction:
- RK = HKDF-Extract(salt=0x00*32, IKM=Z)
- CK_AB_send = HKDF-Expand(PRK, info="LocalConnect X3DH chain key sender=A receiver=B", L=32)
- CK_AB_recv = HKDF-Expand(PRK, info="LocalConnect X3DH chain key sender=B receiver=A", L=32)
- SID = HKDF-Expand(PRK, info="LocalConnect X3DH session ID", L=32)

**Step 7 — Initialize Double Ratchet**
Both sides initialize Double Ratchet with their respective chain keys:
- Device A (initiator): sending chain key = CK_AB_send, receiving chain key = CK_AB_recv, message counter = 0
- Device B (responder): sending chain key = CK_AB_recv, receiving chain key = CK_AB_send, message counter = 0
- Root key = RK
- Session ID = SID

**Step 8 — Message processing**
Each message: derive message key from sending chain key using HKDF-Expand(CK_send, info="LocalConnect message key", L=32), encrypt with XChaCha20-Poly1305, ratchet chain forward (CK_send = HKDF-Expand(CK_send, info="LocalConnect chain ratchet", L=32)).

On receiving message with new DH public key from the peer: perform DH ratchet:
1. Generate a fresh ephemeral DH key pair (EK_new_private, EK_new_public).
2. Compute DH shared secret: DH_result = DH(EK_new_private, peer_ratchet_public_key)
   - peer_ratchet_public_key is the RatchetPublicKey field from the received message header
   - When Device A receives: EK_new_private is Device A's new ephemeral private key, peer_ratchet_public_key is Device B's latest ephemeral public key
   - When Device B receives: EK_new_private is Device B's new ephemeral private key, peer_ratchet_public_key is Device A's latest ephemeral public key
3. Derive new root key: RK_new = HKDF-Expand(RK_current || DH_result, info="LocalConnect DH ratchet root key", L=32)
   **⚠️ F-005 UNRESOLVED:** This root-key derivation combines the previous root key with the new DH output, which is non-standard for X3DH/Double Ratchet and is incomplete/unspecified. The selected protocol under F-001 defines the authoritative root-key derivation. Do not implement this ratchet step until F-001 is resolved and F-005 is addressed.
   - Incorporates both previous root key and new DH output
   - RK_current is the current root key before this ratchet step
4. Derive new chain keys:
   - CK_send_new = HKDF-Expand(RK_new, info="LocalConnect sending chain key", L=32)
   - CK_recv_new = HKDF-Expand(RK_new, info="LocalConnect receiving chain key", L=32)
5. Replace current root key, sending chain key, and receiving chain key:
   - RK = RK_new
   - CK_send = CK_send_new
   - CK_recv = CK_recv_new
6. Publish EK_new_public in the next message's RatchetPublicKey field.
7. Store the previous receiving chain key in a skip-message key list keyed by (peer_ratchet_public_key, message_number), max 100 entries, for out-of-order message handling.
8. Delete the old chain keys after the new ones are in place.

**Important:** The X3DH identity DH keys (IDK_A, IDK_B) are used ONLY for initial session establishment in Step 3. They are NOT reused for subsequent ratchet steps. Each ratchet step generates a fresh ephemeral DH key pair.

Skipped-message handling:
- When a message arrives with a new ratchet public key, first derive new chain keys using Steps 1-3, then decrypt using CK_recv_new.
- If a message arrives with a previously seen ratchet public key but a higher message number, derive keys by advancing CK_recv (without a new DH ratchet step) and decrypt.
- Skip message keys are retained for up to 100 messages or until overwritten by a new DH ratchet step.

### Prekey bundle authentication

The PREKEY_BUNDLE message includes a BundleSignature (Ed25519 by ISK) that authenticates every field in the bundle: BundleID, IdentityDHPublic, SPK_ID, SPK_Public, OPK_Count, and all OPK entries. The receiver must verify BundleSignature before trusting any prekey in the bundle.

The SPK_Sig (Ed25519 by ISK over SPK_Public) provides additional binding between the signed prekey and the identity key.

### Prekey management

| Prekey type | Purpose | Lifecycle | Consumption |
|-------------|---------|-----------|-------------|
| Identity DH Key (IDK) | Long-term X3DH identity | Permanent | Never consumed |
| Signed Prekey (SPK) | Medium-term session bootstrap | Rotated every 7 days | Not consumed (reusable) |
| One-time Prekey (OPK) | Single-use forward secrecy | Single-use | Consumed and deleted after use |
| Ephemeral Key (EK) | Per-session DH contribution | Per session | Discarded after session init |

**Prekey replenishment:** Device publishes a batch of one-time prekeys on registration and replenishes when count falls below threshold (e.g., 25 remaining). If no OPK available, session proceeds with SPK-only DH (reduced forward secrecy for that session, logged for security review).

**Prekey replay protection:** Each OPK is consumed exactly once. The device tracks consumed OPK IDs and rejects reuse. Concurrent requests for the same OPK are resolved atomically (first writer wins).

### Session initialization authentication

1. Device B's signed prekey is signed by Identity Signing Key — Device A verifies this signature before trusting SPK_B.
2. Device A's ephemeral public key is included in SESSION_INIT — Device B binds it to the session.
3. Both sides verify identity fingerprints (QR code or manual comparison) before marking session as trusted.
4. Session ID = HKDF-Expand(PRK, info="LocalConnect X3DH session ID", L=32) — both sides must compute identical Session ID.

### Ratchet-state persistence and survival

**Persistent ratchet state (stored encrypted at rest):**

| State field | Purpose | Encryption | Survives |
|-------------|---------|------------|----------|
| Root key | DH ratchet root | AES-256-GCM (DEK) | Process termination, phone restart |
| Sending chain key + counter | Outgoing message key derivation | AES-256-GCM (DEK) | Process termination, phone restart |
| Receiving chain key + counter | Incoming message key derivation | AES-256-GCM (DEK) | Process termination, phone restart |
| Previous receiving chain key | Out-of-order message handling (limited window) | AES-256-GCM (DEK) | Process termination, phone restart; retained up to the skip-message window (max 100 messages) then deleted |
| Latest DH public/private key pair | Ratchet step DH contribution | AES-256-GCM (DEK) | Process termination, phone restart |
| Session ID + peer identity | Session binding | AES-256-GCM (DEK) | Process termination, phone restart |
| Max skip message window | Out-of-order message dedup | AES-256-GCM (DEK) | Process termination, phone restart |

**Message keys (NOT persisted):**

| State field | Purpose | Storage | Lifetime |
|-------------|---------|---------|----------|
| Message Key (XChaCha20-Poly1305) | Encrypt individual message | Memory only | Deleted after use |
| Chain key intermediate | Derive next message key | Memory only | Deleted after ratchet step |

**Survival scenarios:**

| Scenario | Behavior |
|----------|----------|
| Process termination | Ratchet state restored from encrypted database on restart |
| Phone restart | Same as process termination; state restored from encrypted database |
| Failed message delivery | Message stays in outgoing queue with its ratchet chain position; retry uses same chain state |
| Database migration | Ratchet state tables migrated with versioned schema; no data loss |
| Backup and restore | See section 8 — ratchet state backup policy |
| Historical message decryption after restart | Persisted current chain state supports decrypting new incoming messages from the current position forward. Messages from earlier chain positions cannot be re-derived (chains advance forward); same-device historical decryption after restart is limited to messages within the skip-message window (previous receiving chain keys retained). Older historical messages whose message keys were deleted become undecryptable after restart. |

### Chain-key checkpoint retention (same-device history limit)

- The previous receiving chain key is persisted encrypted at rest under the DEK and survives process termination and phone restart.
- It is retained up to the skip-message window (max 100 messages) as defined in the data-retention table.
- When the window is exceeded, or a new DH ratchet step replaces the chain, the previous receiving chain key is deleted.
- Once a previous receiving chain key is deleted, any stored ciphertext whose message key could only be derived from that checkpoint becomes undecryptable. Ordinary deletion does not make ciphertext unreadable; destroying the relevant chain-key checkpoint does.
- A checkpoint is not a message key: it lets message keys be re-derived for a limited range only. It does not provide indefinite historical decryption.

### Forward secrecy and post-compromise security

- Compromise of current message keys does not expose past messages (chain keys ratcheted forward; old keys deleted).
- Compromise of long-term Identity DH Key does not expose past session keys (ephemeral DH in session init).
- Compromise of ratchet state is healed on next DH ratchet step (new ephemeral key exchange).
- Old message keys are erased immediately after use (symmetric ratchet deletion).

## 3. Identity and device authentication (requirements and proposals; F-008/F-009 open)

### Identity key generation

Proposed key roles only; algorithms, provider support and wrapping/recovery flow require protocol selection and owner/security approval.

1. Generate identity signing and key-agreement keys using the selected, reviewed cryptographic provider; identity private-key export is permitted only through an explicitly approved protected recovery flow.
2. Generate device-bound keys using an approved provider and hardware-backed storage only where the platform actually supports the selected algorithm and required operation.
3. Bind device credentials to the identity using the selected protocol's reviewed authentication mechanism.
4. Discovery and contact identifiers must not expose stable identity material before the approved identity-exchange step.
5. Store no private keys in SharedPreferences or logs.

### Device-to-device authentication

1. Exchange peer credentials only through the approved protocol and authenticated-channel boundary.
2. Verify credential validity and identity/device binding under the owner-approved F-009 profile.
3. Use only the owner-approved user-mediated identity-verification method; QR and manual comparison remain options, not a selected flow.
4. Do not enable trusted messaging before authenticated identity validation and mutual user approval.

## 4. Secure session establishment

**Historical custom-protocol draft only — not normative and not for implementation.** F-001 is open; no session-establishment flow, key schedule or ratchet is selected. The X3DH-derived/Double-Ratchet-derived content that follows is retained only to preserve audit findings. Replace it with the selected protocol's authoritative contract after owner selection and independent review.

### Retired placeholder vectors (not valid test evidence)

The entries below are placeholders for the historical custom construction. They are invalid, retired and must not be computed or used as implementation vectors. T-26 uses the selected protocol's authoritative vectors only after F-001.

**Identity keys (Device A):**
- ISK_A private: `<64 hex chars>` (32-byte Ed25519 private key)
- ISK_A public: `<64 hex chars>` (32-byte Ed25519 public key, computed from ISK_A private)
- IDK_A private: `<64 hex chars>` (32-byte X25519 private key)
- IDK_A public: `<64 hex chars>` (32-byte X25519 public key, computed from IDK_A private)

**Identity keys (Device B):**
- ISK_B private: `<64 hex chars>` (32-byte Ed25519 private key)
- ISK_B public: `<64 hex chars>` (32-byte Ed25519 public key, computed from ISK_B private)
- IDK_B private: `<64 hex chars>` (32-byte X25519 private key)
- IDK_B public: `<64 hex chars>` (32-byte X25519 public key, computed from IDK_B private)

**Ephemeral key (Device A):**
- EK_A private: `<64 hex chars>` (32-byte X25519 private key)
- EK_A public: `<64 hex chars>` (32-byte X25519 public key, computed from EK_A private)

**Shared secret (Z):**
- Concatenation of DH outputs in order: DH1 || DH2 || DH3 || [DH4 if available]
- Total length: 96 bytes (3 DH outputs) or 128 bytes (4 DH outputs)

**Derived keys:**
- PRK: `<128 hex chars>` (HKDF-Extract(SHA-512) output = 64 bytes)
- RK: `<64 hex chars>` (HKDF-Expand output = 32 bytes)
- CK_AB_send: `<64 hex chars>`
- CK_AB_recv: `<64 hex chars>`
- SID: `<64 hex chars>`

**Session transcript hash (STH):**
- `<64 hex chars>` (SHA-256 output)

This material is retained for audit traceability only; it is not acceptance evidence.

## 5. Replay, downgrade, and impersonation prevention

| Attack | Prevention |
|--------|------------|
| Replay | Define replay and deduplication controls in the selected protocol and approved application contract; do not assume nonce or timestamp fields |
| Downgrade | Define protocol/version negotiation and failure behavior after protocol selection |
| Impersonation | Verify peer credentials and identity binding using the selected, reviewed protocol and F-009 profile |
| MITM | Enforce the approved authenticated-channel boundary; do not presume a certificate hierarchy or QR exchange mechanism |
| Prekey replay | If the selected protocol uses prekeys, define atomic reservation, consumption and replay handling from its authoritative contract |

## 6. Key rotation and compromise recovery (proposals; F-008/F-016 open)

### Rotation triggers

- User manually rotates identity.
- Suspected device compromise.
- Periodic rotation and new-device enrollment remain owner decisions; no schedule or multi-device model is selected.

### Rotation procedure

1. Generate replacement credentials according to the owner-approved key lifecycle.
2. Authenticate credential changes using the selected protocol and approved identity profile.
3. Notify trusted contacts using the approved credential-change message, including the previous-credential reference, replacement credential and protocol-defined proof of possession.
4. Contacts verify continuity and replacement-credential possession using the approved identity lifecycle; any user-mediated re-verification method remains to be decided.
5. Old keys retained for decrypting existing messages; new keys for new sessions.

## 7. Device replacement and revocation

### Device replacement (proposal; F-008/F-011/F-016 open)

1. User installs app on new device.
2. New-device credential provisioning follows the owner-approved key-role and provider profile; neither the key types nor provider are selected.
3. Restores identity keys from encrypted backup (see section 8).
4. Trusted contacts are notified and re-verify the new device according to the owner-approved identity policy.
5. Session termination/replacement behavior follows the selected protocol and approved recovery/revocation policy.

### Revocation (historical proposal; F-016 open)

1. User revokes a device or connection.
2. Authenticate revocation according to the selected protocol and approved revocation profile.
3. All sessions from revoked connection terminated.
4. Revoked contact cannot establish new sessions.
5. Contacts validate the revocation according to the approved profile before applying it.

### Anti-rollback protection — limitations and design

**Anti-rollback protection has limited scope and must not be overclaimed.**

**Same-device rollback:** No independent monotonic trusted counter has been selected. Restoring a complete older database/backup may roll back its own state and metadata. No same-device rollback-detection guarantee is currently claimed.

**New-device restore:** A new device has no previous trusted generation ID against which to compare the restored backup. Rollback detection is not possible on first restore.

**Design approach:**

1. **Proposed ratchet policy:** Do not restore or resume old cryptographic sessions on a new device; establish fresh sessions using new device keys, subject to protocol selection and owner approval. This does not by itself provide general rollback protection.

2. **Message-history recovery design is deferred:** On 10 December 2026 Nadeem Abbas approved first-release backup/restore scope. The exact readable-history promise, history contents, key lifecycle and mechanism remain undecided; do not treat a recovery mechanism or guarantee as approved.

3. **Backup identifier:** A unique archive identifier or creation time may be included for archive integrity and user identification only. It is not a trusted monotonic counter and must not be used to claim rollback detection.

4. **No anti-rollback guarantee:** A database sequence, archive ID or log stored with the database/backup does not independently prevent a complete old-state restore. Any stronger mechanism requires a separately reviewed, supported implementation and explicit limitations.

5. **Preferred recovery model:** After device replacement, establish fresh sessions with all contacts. Do not attempt to resume old ratchet sessions. Contacts must re-verify the new device key.


### Memory zeroization limitations (managed runtime)

The application runs on Android (managed runtime with garbage collection). Memory zeroization has the following limitations:

1. **Garbage collection:** Objects may be moved in memory by the GC, leaving copies of sensitive data in old memory locations.
2. **Native libraries:** Cryptographic libraries may retain sensitive material in native heap memory that is not accessible from Java/Kotlin code.
3. **Compiler optimizations:** The compiler may eliminate or reorder memory zeroization writes.
4. **Swap and hibernation:** Memory pages containing sensitive data may be written to swap or hibernation files.

### Mitigations for memory limitations

1. Use `ByteArray.zeroFill()` or equivalent to overwrite sensitive byte arrays after use.
2. Perform cryptographic operations in native code (JNI) where possible, and zeroize native buffers explicitly.
3. Use only the protected key-storage design approved under F-008; Android Keystore is a candidate, not an approved provider.
4. Minimize the time sensitive data resides in memory.
5. Document that memory zeroization is best-effort on Android; the approved key-protection design and its limits remain to be determined.

## 8. Encrypted backup and recovery (proposal; not approved)

### Key distinction: identity vs device keys

Identity credential recovery and exportability are unresolved and require owner and security approval; ISK/IDK labels below refer only to the historical proposal.

The historical proposal treated some credentials as device-specific. Credential roles, provider, exportability and new-device behavior are not selected.

| Key type | Recoverable across devices | Storage | Recovery behavior |
|----------|---------------------------|---------|-------------------|
| Identity credential | Unselected | Provider and protection model unselected | Recovery behavior requires an owner decision |
| Device credential | Unselected | Provider and exportability unselected | New-device behavior requires an owner decision |
| Session state | Protocol-dependent | Storage and recovery unselected | Follow selected protocol and approved recovery policy |
| Message history | Future readable-history goal; final R-22 policy deferred | At-rest design unselected | No backup/restore in first release; no recovery mechanism or guarantee approved |

### Backup format — proposal pending approval

- Archive encryption must use an established, reviewed construction; protocol, library and format are not selected.
- Password-based key derivation is a candidate only; Argon2id version/parameters and archive format are not selected.
- Archive contains: identity keys, message history, contacts, settings.
- Archive does NOT contain device-specific private keys.
- Backup stored in user-selected location.

### Recovery procedure (new device)

The sequence, archive contents, password derivation, identity-key import, device-key provisioning, contact notification, session re-establishment and old-device invalidation require decisions under F-001, F-011, F-012 and F-016. The previous step-by-step flow and ratchet-state exclusion are proposals only, not an approved recovery policy.

### Recovery security

- Backup key custody, password-loss behavior and archive encryption are unresolved; no recovery guarantee is approved.

## 9. Security review requirements

All security-sensitive changes require Security Engineer review + human approval:
- Encryption protocol and library selection
- Identity and key management
- Connection approval and trust
- Credential/key storage
- Network data validation
- Group key management
- Backup and recovery

## 10. Known unresolved decisions (not implementation choices)

- Established protocol selection is not finalized; custom protocol construction and the historical LocalConnect protocol are not selectable options.
- Library/provider selection must follow the selected protocol; no specific library is approved.
- First-release multi-device scope and device-per-identity behavior are not approved.
- Backup password recovery and reset behavior require an owner decision.
- Cross-device session-state recovery is undefined until protocol and final R-22 policy decisions are made.

## 11. Open cryptographic questions — for independent review

The following items are unresolved and must be addressed by a qualified independent cryptography specialist before M-0 closure. They are preserved here as open questions; no implementation decision is made.

1. **Protocol selection (F-001):** Compare established protocol candidates only, based on verified primary-source evidence, implementation support, license and Android integration. Primitive libraries alone and the historical custom construction are not selectable protocol options.
2. **Test vectors (F-002):** All vectors in section 4 (lines 274–302) are placeholders (`<64 hex chars>`). Computed values must be generated from real key pairs and DH exchanges after protocol selection.
3. **EK_B_public in session transcript hash (F-004):** STH at line 104 references EK_A_public (exchanged in the initial handshake per line 111), not EK_B_public. EK_B_public is not present in STH. If EK_B_public binding is required for B-initiated sessions, that requires protocol selection under F-001 and separate definition.
4. **Double Ratchet root-key derivation (F-005):** `RK_new = HKDF-Expand(RK_current || DH_result, ...)` combines previous root key with DH output; non-standard and incomplete. Must be replaced with the selected protocol's authoritative derivation.
5. **DEK/KEK wrapping format:** DEK/KEK wrapping format, KDF parameters, salt, nonce, AAD are not specified (see section 8).
6. **Anti-rollback:** No independent monotonic trusted counter selected; rollback resistance not guaranteed (see section 5).
7. **Key exportability:** Distinction between exportable identity keys (ISK/IDK) and non-exportable device keys (DSK/DDK) requires protocol selection and owner/security approval (see section 3).

## Deliverable status

Draft security protocol material retained for audit context only. F-001 (protocol selection) is unresolved; independent cryptographic review is pending; no implementation approval has been granted. The X3DH-derived specification in section 2 is NOT complete, NOT self-contained, and NOT an implementation contract. All algorithm selections and state transitions require owner approval and written independent cryptographer review before M-0 closure.
