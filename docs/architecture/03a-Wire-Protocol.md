# Wire Protocol Specification

LocalConnect — Message Formats, Version Negotiation, and Serialization

## Protocol overview

LocalConnect uses a versioned, binary wire protocol with explicit length-prefixed framing for all device-to-device communication. All multi-byte integers are big-endian (network byte order). **Serialization format is not selected** — the frame format below is a proposal retained for audit context only, not canonical until F-001 is resolved and the wire protocol is redesigned around the owner-approved protocol.

**Status: NON-NORMATIVE HISTORICAL DRAFT — NOT AN IMPLEMENTATION CONTRACT.** F-001 remains open and no protocol, primitive profile, certificate scheme, frame-authentication mechanism or byte-level wire format is selected. The phases, fields, sizes, cryptographic algorithms, X3DH/Double-Ratchet references, HKDF constructions, SESSION_INIT payloads and test assumptions below describe legacy proposals only. Do not implement or treat them as requirements. After F-001, replace or reconcile this draft against the owner-selected, independently reviewed protocol and its integration contract.

## Authentication phases

The protocol operates in distinct phases. Each phase defines its own key source and authentication method. **A zero-filled AuthTag is never used.**

| Phase | Purpose | AuthTag present? | Key source | Authentication method |
|-------|---------|-----------------|------------|----------------------|
| P-0 | Discovery and unauthenticated transport setup | No | None | Discovery data is public; no integrity check |
| P-1 | Transport authentication | No | TLS record layer | Mutual TLS + Device Signing Key certificates; TLS record layer provides integrity |
| P-2 | Identity authentication (pre-session) | Wi-Fi: Yes / Bluetooth: No | Wi-Fi: TLS exporter key; Bluetooth: Ed25519 payload signatures | Wi-Fi: HMAC-SHA256(TLS_exporter_key, header+payload); Bluetooth: Ed25519 signatures in message payloads |
| P-3 | Mutual approval handshake | No | Ed25519 signatures on handshake messages | Ed25519 signatures over message payloads (already present in every control message) |
| P-4 | Cryptographic session establishment | Yes | Session establishment key derived from X3DH shared secret | HMAC-SHA256(session_auth_key, header+payload) |
| P-5 | Authenticated application frames | No | XChaCha20-Poly1305 AEAD | AEAD provides both encryption and authentication; no additional HMAC |

**Rule:** No application data is accepted until Phase P-3 is complete.

**Key separation rule:** AEAD and HMAC never share the same key. XChaCha20-Poly1305 AEAD provides message encryption and authentication at the application layer. The frame AuthTag (HMAC-SHA256) provides transport-layer frame integrity. They use different keys derived from different sources.

**Transport-independent pre-session authentication (P-2):**

| Transport | Authentication method |
|-----------|----------------------|
| Wi-Fi / TCP | TLS record layer (P-1) provides integrity; P-2 HMAC key derived from TLS exporter using label "LocalConnect P-2" |
| Bluetooth (BLE GATT / RFCOMM) | No TLS available. Each control message (INVITATION, INVITATION_ACCEPT, INVITATION_CONFIRM, CONFIRM_RECEIVED, PREKEY_BUNDLE) contains an Ed25519 signature over its payload. No frame AuthTag is used on Bluetooth; message integrity is provided solely by the Ed25519 signature in the payload. |

**Mutual approval authentication (P-3):** Every control message carries an Ed25519 signature over its payload. No frame AuthTag is used; the Ed25519 signatures provide integrity and authentication for the handshake messages.

**Session establishment authentication (P-4):** A session establishment key is derived from the X3DH shared secret: `session_auth_key = HKDF-Expand(PRK, info="LocalConnect session auth key", L=32)`. This key is used for HMAC-SHA256 frame authentication during session establishment, before Double Ratchet keys exist.

**Application frame authentication (P-5):** XChaCha20-Poly1305 AEAD provides both encryption and message authentication. No separate frame AuthTag is used; the AEAD authentication tag is sufficient.

## Frame format

Every frame on the wire has the following structure:

```
+----------------+----------------+----------------+------------------+
| Version (2B)   | Type (1B)      | Flags (1B)     | PayloadLen (4B)  |  <- Big-endian uint32
+----------------+----------------+----------------+------------------+
| Payload (PayloadLen bytes)                                     |
+---------------------------------------------------------------+
| AuthTag (0B or 32B)                                            |  <- Present only in P-2 (Wi-Fi) and P-4
+---------------------------------------------------------------+
```

### Frame fields

| Field | Size | Encoding | Description |
|-------|------|----------|-------------|
| Version | 2 bytes | Big-endian uint16 | Protocol version (current: 1) |
| Type | 1 byte | uint8 | Message type (see below) |
| Flags | 1 byte | bitfield | Bit 0: retransmission; Bit 1: urgent; Bits 2-7: reserved (must be 0) |
| PayloadLen | 4 bytes | Big-endian uint32 | Number of bytes in Payload (0 to 65,535) |
| Payload | PayloadLen bytes | raw | Type-specific payload |
| AuthTag | 0 or 32 bytes | HMAC-SHA256 | Over (Version || Type || Flags || PayloadLen || Payload); present only in P-2 (Wi-Fi) and P-4 |

### Frame size limits

| Parameter | Limit |
|-----------|-------|
| Maximum payload | 65,535 bytes |
| Maximum frame (with AuthTag) | 65,575 bytes (header 8 + payload 65,535 + auth tag 32) |
| Maximum frame (without AuthTag) | 65,543 bytes (header 8 + payload 65,535) |
| Minimum frame | 8 bytes (header 8 + payload 0, no auth tag) |

## Transport bindings

The wire protocol runs over the following transports:

| Transport | Framing | Notes |
|-----------|---------|-------|
| TCP | Length-prefixed frame as above | Stream-oriented; receiver reads 8-byte header, then PayloadLen bytes, then AuthTag (if present) |
| BLE GATT | Length-prefixed frame as above | Each frame sent as one or more GATT notifications; receiver reassembles using PayloadLen |
| Bluetooth RFCOMM | Length-prefixed frame as above | Stream-oriented; same framing as TCP |

### TCP framing

The receiver must:
1. Read exactly 8 bytes for the header.
2. Parse Version, Type, Flags, PayloadLen.
3. Validate PayloadLen ≤ 65,535.
4. Read exactly PayloadLen bytes for the payload.
5. If in P-2 (Wi-Fi) or P-4, read exactly 32 bytes for the AuthTag and verify it.
6. Repeat for the next frame.

### BLE GATT framing

- Each frame is transmitted as one or more GATT notifications.
- The receiver uses PayloadLen to determine frame boundaries.
- MTU negotiation determines maximum notification size; frames larger than MTU are fragmented and reassembled.

### Bluetooth RFCOMM framing

- Same as TCP framing (stream-oriented).

## Protocol version

| Field | Value |
|-------|-------|
| Protocol name | LC-P2P |
| Current version | 1 |
| Minimum supported version | 1 |
| Maximum supported version | 1 |

### Version negotiation (during HELLO exchange)

**Not implementation-ready:** The selected protocol's authenticated transcript must bind both peers' offered version ranges, the selected version and selected cryptographic suite. The current unauthenticated HELLO exchange alone does not prevent downgrade manipulation.

1. Each device sends its supported version range in the HELLO message: `min_version` and `max_version`.
2. Both sides compute the intersection of their ranges.
3. If the intersection is empty, the connection is terminated with ERROR(0x0004, "unsupported version").
4. Otherwise, both sides use the highest version in the intersection.
5. The Version field in every frame must match the negotiated version.

## Message types

| Type | Value | Description | Phase |
|------|-------|-------------|-------|
| HELLO | 0x01 | Connection initiation / discovery response | P-0/P-1 |
| INVITATION | 0x02 | Connection request | P-1/P-2 |
| INVITATION_ACCEPT | 0x03 | Accept connection request | P-3 |
| INVITATION_CONFIRM | 0x04 | Confirm acceptance | P-3 |
| CONFIRM_RECEIVED | 0x05 | Final acknowledgement of confirmation | P-3 |
| INVITATION_REJECT | 0x06 | Reject connection request | P-2 |
| INVITATION_CANCEL | 0x07 | Cancel outgoing invitation | P-2 |
| REVOCATION | 0x08 | Revoke trust / connection | P-2/P-5 |
| PREKEY_BUNDLE | 0x09 | Signed prekey + identity DH key + one-time prekeys | P-2 |
| SESSION_INIT | 0x0A | Double Ratchet session initialization | P-4 |
| MESSAGE | 0x0B | Encrypted application message | P-5 |
| MESSAGE_ACK | 0x0C | Delivery/read acknowledgement | P-5 |
| KEY_CHANGE | 0x0D | Identity/device key change notification | P-2/P-5 |
| HEARTBEAT | 0x0E | Connection keep-alive | P-1/P-5 |
| ERROR | 0x0F | Protocol error | Any |

## Message ID format

Every message has a message ID:

| Property | Specification |
|----------|---------------|
| Format | 8-byte uint64 |
| Uniqueness scope | Per sender per conversation pair |
| Generation | Monotonically increasing per sender-conversation pair |
| Reuse | Never reused within a conversation |
| Included in | MESSAGE header (MessageID field), MESSAGE_ACK (AckMsgID field) |

**Note:** Message IDs are unique per sender-conversation pair, not globally unique. MESSAGE_ACK includes the ConversationID so the acknowledgement can be matched to the exact message.

## Control-message integrity

Every control message (INVITATION, INVITATION_ACCEPT, INVITATION_CONFIRM, CONFIRM_RECEIVED, INVITATION_REJECT, INVITATION_CANCEL, REVOCATION, PREKEY_BUNDLE, SESSION_INIT, KEY_CHANGE, HEARTBEAT) includes:
- A unique MessageID (8-byte uint64)
- An Ed25519 signature over the complete message content

The signature covers all fields of the message payload, providing integrity even when the frame AuthTag is not available (Bluetooth without pairing).

## Draft type-specific payload proposals (not canonical)

The layouts and encoding choices below are proposals retained for review; none are normative until the protocol is selected and approved. Multi-byte integers are currently proposed as big-endian. No serialization format has been selected.

### HELLO (0x01) — proposal, not implementation-ready

The earlier HELLO proposal contained a stable IdentityFingerprint and is superseded. The placeholder field below is a non-normative rotating-ID concept, not a finalized wire schema. Passive discovery MUST NOT disclose a stable identity/device identifier. Define exact encoding, lifetime, privacy properties and authenticated invitation-time identity exchange in the selected protocol. Do not treat HELLO negotiation as authenticated until the negotiated version and suite are bound into the selected protocol's authenticated transcript.

```
+------------------+------------------+---------------------+------------------+------------------+
| DeviceNameLen (1) | DeviceName (N)   | RotatingDiscoveryID (TBD) | MinVer (2)    | MaxVer (2)       |
+------------------+------------------+---------------------+------------------+------------------+
| TransportTypesLen (1) | TransportTypes (M) | Expiry (8)      | Reserved (2)     |                  |
+------------------+------------------+---------------------+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| DeviceNameLen | 1 byte | Length of DeviceName (0-64) |
| DeviceName | N bytes | UTF-8, max 64 bytes |
| RotatingDiscoveryID | TBD | Ephemeral identifier; exact wire length and rotation policy are unresolved; must not be a stable identity fingerprint |
| MinVer | 2 bytes | Minimum supported protocol version |
| MaxVer | 2 bytes | Maximum supported protocol version |
| TransportTypesLen | 1 byte | Number of transport types (0-10) |
| TransportTypes | M bytes | 1 byte each: 0x01=Wi-Fi, 0x02=Bluetooth |
| Expiry | 8 bytes | uint64, Unix milliseconds until HELLO expires |
| Reserved | 2 bytes | Must be 0 |

### INVITATION (0x02)

```
+------------------+------------------+------------------+------------------+
| MessageID (8)    | Nonce (32)       | Expiry (8)       | Signature (64)   |
+------------------+------------------+------------------+------------------+
| DeviceCert (N)   |                  |                  |                  |
+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, message ID for this invitation |
| Nonce | 32 bytes | Random value (replay protection) |
| Expiry | 8 bytes | uint64, Unix milliseconds until invitation expires |
| Signature | 64 bytes | Ed25519 signature over (MessageID + Nonce + Expiry + SenderIdentity + SenderDeviceKey) |
| DeviceCert | N bytes | DER-encoded device certificate (Identity Signing Key signs device keys) |

### INVITATION_ACCEPT (0x03)

```
+------------------+------------------+------------------+
| MessageID (8)    | Nonce (32)       | Signature (64)   |
+------------------+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, message ID for this acceptance |
| Nonce | 32 bytes | Random value |
| Signature | 64 bytes | Ed25519 signature over (MessageID + Nonce + InvitationMsgID + AcceptorIdentity) |

### INVITATION_CONFIRM (0x04)

```
+------------------+------------------+------------------+
| MessageID (8)    | Nonce (32)       | Signature (64)   |
+------------------+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, message ID for this confirmation |
| Nonce | 32 bytes | Random value |
| Signature | 64 bytes | Ed25519 signature over (MessageID + Nonce + AcceptMsgID + ConfirmerIdentity) |

### CONFIRM_RECEIVED (0x05)

```
+------------------+------------------+------------------+
| MessageID (8)    | Nonce (32)       | Signature (64)   |
+------------------+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, message ID for this confirmation receipt |
| Nonce | 32 bytes | Random value |
| Signature | 64 bytes | Ed25519 signature over (MessageID + Nonce + ConfirmMsgID + ReceiverIdentity) |

### INVITATION_REJECT (0x06)

```
+------------------+------------------+
| MessageID (8)    | Nonce (32)       |
+------------------+------------------+
| Reason (1)       | Signature (64)   |
+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, message ID for this rejection |
| Nonce | 32 bytes | Random value |
| Reason | 1 byte | 0x01=user declined, 0x02=unknown identity, 0x03=rate limited |
| Signature | 64 bytes | Ed25519 signature over (MessageID + Nonce + Reason + InvitationMsgID) |

### INVITATION_CANCEL (0x07)

```
+------------------+------------------+
| MessageID (8)    | Nonce (32)       |
+------------------+------------------+
| OriginalInvitationMsgID (8)          |
+--------------------------------------+
| Signature (64)                       |
+--------------------------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, unique ID of this cancellation control message |
| OriginalInvitationMsgID | 8 bytes | uint64, ID of the invitation being cancelled |
| Nonce | 32 bytes | Random value |
| Signature | 64 bytes | Ed25519 signature over (MessageID + Nonce + OriginalInvitationMsgID) |

### REVOCATION (0x08)

```
+------------------+------------------+------------------+
| MessageID (8)    | RevokedIdentity (32) | Signature (64)   |
+------------------+------------------+------------------+
| Reason (1)       |                  |                  |
+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, message ID for this revocation |
| RevokedIdentity | 32 bytes | LocalConnect ID of revoked contact (hash of Identity Signing Key) |
| Signature | 64 bytes | Ed25519 signature by revoking Identity Signing Key |
| Reason | 1 byte | 0x01=user revoked, 0x02=compromise suspected, 0x03=device lost |

### PREKEY_BUNDLE (0x09)

```
+------------------+------------------+------------------+------------------+------------------+
| BundleID (8)     | IdentityDHPublic (32) | SPK_ID (2)   | SPK_Public (32)  | SPK_Sig (64)     |
+------------------+------------------+------------------+------------------+------------------+
| OPK_Count (1)    | OPK entries (OPK_Count × 34 bytes)                              |
+------------------+-----------------------------------------------------------------+
| BundleSignature (64)                                             |
+-----------------------------------------------------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| BundleID | 8 bytes | uint64, unique identifier for this prekey bundle |
| IdentityDHPublic | 32 bytes | X25519 Identity DH Key public key |
| SPK_ID | 2 bytes | uint16, signed prekey identifier |
| SPK_Public | 32 bytes | X25519 signed prekey public key |
| SPK_Sig | 64 bytes | Ed25519 signature over SPK_Public by Identity Signing Key |
| OPK_Count | 1 byte | Number of one-time prekeys (0-100) |
| OPK entries | OPK_Count × 34 | Each: OPK_ID (2 bytes) + OPK_Public (32 bytes) |
| BundleSignature | 64 bytes | Ed25519 signature over the complete bundle (BundleID through last OPK entry) by Identity Signing Key |

**Bundle integrity:** The BundleSignature authenticates every field in the bundle, not just the signed prekey. The receiver must verify BundleSignature before using any prekey in the bundle.

### SESSION_INIT (0x0A)

**Not implementation-ready:** The session authentication HMAC key is not automatically a valid first-message AEAD key. The current text does not define the exact initial AEAD key derivation, canonical transcript bytes, transcript binding in AAD, or consistent signature preimage. These must be resolved against the protocol selected under F-001; do not infer a key from `session_auth_key`.

```
+------------------+------------------+------------------+------------------+
| MessageID (8)    | InitiatorIdentityDHPublic (32) | EPK_Public (32)  | SPK_ID (2)       |
+------------------+------------------+------------------+------------------+
| OPK_ID (2)       | CiphertextLen (4)| Nonce (24)       | Ciphertext (N)   |
+------------------+------------------+------------------+------------------+
| Signature (64)   |                                                |
+------------------+--------------------------------------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, message ID for this session init |
| InitiatorIdentityDHPublic | 32 bytes | X25519 Identity DH Key public key of the initiator |
| EPK_Public | 32 bytes | Ephemeral X25519 public key |
| SPK_ID | 2 bytes | uint16, signed prekey ID used (0xFFFF if none) |
| OPK_ID | 2 bytes | uint16, one-time prekey ID used (0xFFFF if none) |
| CiphertextLen | 4 bytes | uint32, length of ciphertext |
| Nonce | 24 bytes | XChaCha20-Poly1305 nonce for ciphertext decryption |
| Ciphertext | N bytes | XChaCha20-Poly1305 encrypted first application message |
| Signature | 64 bytes | Ed25519 signature over (MessageID + InitiatorIdentityDHPublic + EPK_Public + SPK_ID + OPK_ID + CiphertextLen + Nonce + Ciphertext) by Identity Signing Key |

**Session init ciphertext:** The ciphertext contains ONLY the first application message. Ratchet state is NOT transmitted in the ciphertext — it is derived locally by both parties from the DH exchanges.

**SESSION_INIT signature:** The Ed25519 signature authenticates the entire SESSION_INIT message including the ciphertext, ensuring integrity of the session initiation before any Double Ratchet keys exist.

### Double Ratchet message header (outside MESSAGE ciphertext)

The MESSAGE frame contains an outer header and an encrypted payload. The Double Ratchet header fields are in the outer header (outside the ciphertext) and are authenticated as AAD:

```
+------------------+------------------+------------------+
| HeaderLen (2)    | Header (H)       | Ciphertext (M)   |
+------------------+------------------+------------------+
```

**Outer header canonical format:**

```
+------------------+------------------+------------------+
| SenderID (32)    | ConversationID (8) | Timestamp (8)   |
+------------------+------------------+------------------+
| MsgType (1)      | ReplyToMsgID (8) | AttachmentsLen (2)|
+------------------+------------------+------------------+
| Attachments (A)  |                  |                  |
+------------------+------------------+
| MessageID (8)    | RatchetPublicKey (32) | PN (2)         |
+------------------+------------------+------------------+
| N (2)            | Nonce (24)       |                  |
+------------------+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| HeaderLen | 2 bytes | uint16, length of outer message header (variable) |
| Header | H bytes | Outer message metadata header (all fields below) |
| SenderID | 32 bytes | SHA-256 of sender Identity Signing Key public key |
| ConversationID | 8 bytes | uint64, conversation identifier |
| Timestamp | 8 bytes | uint64, Unix milliseconds |
| MsgType | 1 byte | 0x01=text, 0x02=file, 0x03=voice |
| ReplyToMsgID | 8 bytes | uint64, 0 if not a reply |
| AttachmentsLen | 2 bytes | uint16, total attachment metadata length |
| Attachments | A bytes | Attachment metadata (file ID, name, size, hash) |
| MessageID | 8 bytes | uint64, per-sender-per-conversation message ID |
| RatchetPublicKey | 32 bytes | X25519 current DH ratchet public key |
| PN | 2 bytes | uint16, previous sending-chain length |
| N | 2 bytes | uint16, current message number in chain |
| Nonce | 24 bytes | XChaCha20-Poly1305 nonce (192-bit) |
| Ciphertext | M bytes | XChaCha20-Poly1305 encrypted application payload |

**AEAD construction:**
- Plaintext = application payload (text, file metadata, etc.)
- Associated Data (AAD) = SenderID || ConversationID || Timestamp || MsgType || ReplyToMsgID || AttachmentsLen || Attachments || MessageID || RatchetPublicKey || PN || N
- Ciphertext = XChaCha20-Poly1305-Encrypt(MessageKey, Nonce, Plaintext, AAD)

**Nonce generation:** Each message uses a fresh 24-byte nonce generated from a CSPRNG. Nonces are never reused for the same MessageKey. The nonce is transmitted in the outer header alongside the ciphertext (not derived).

**Header placement:** The Double Ratchet header fields (MessageID, RatchetPublicKey, PN, N, Nonce) are in the outer message header, OUTSIDE the XChaCha20-Poly1305 ciphertext. Only the application payload is encrypted. The header fields are authenticated via AEAD associated data.

### MESSAGE (0x0B)

The MESSAGE frame reuses the canonical Double Ratchet message header defined in the previous section (outer header: SenderID, ConversationID, Timestamp, MsgType, ReplyToMsgID, AttachmentsLen, Attachments, MessageID, RatchetPublicKey, PN, N, Nonce) followed by the XChaCha20-Poly1305 ciphertext:

```
+------------------+------------------+------------------+
| HeaderLen (2)    | Header (H)       | Ciphertext (M)   |
+------------------+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| HeaderLen | 2 bytes | uint16, length of outer message header (variable) |
| Header | H bytes | Canonical Double Ratchet outer header (SenderID, ConversationID, Timestamp, MsgType, ReplyToMsgID, AttachmentsLen, Attachments, MessageID, RatchetPublicKey, PN, N, Nonce) |
| Ciphertext | M bytes | XChaCha20-Poly1305 encrypted application payload |

**AEAD construction proposal:** Plaintext = application payload. The current draft AAD is all outer header fields (SenderID || ConversationID || Timestamp || MsgType || ReplyToMsgID || AttachmentsLen || Attachments || MessageID || RatchetPublicKey || PN || N). The security document additionally requires a session transcript hash in message AAD, but that value and its canonical encoding are absent here. This conflict must be reconciled against the selected protocol under F-001; this draft is not implementation-ready.

### MESSAGE_ACK (0x0C)

```
+------------------+------------------+------------------+
| AckMsgID (8)     | AckConversationID (8) | AckType (1)    |
+------------------+------------------+------------------+
| Signature (64)   |                  |                  |
+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| AckMsgID | 8 bytes | uint64, MessageID of the message being acknowledged |
| AckConversationID | 8 bytes | uint64, ConversationID of the message being acknowledged |
| AckType | 1 byte | 0x01=delivered, 0x02=read |
| Signature | 64 bytes | Ed25519 signature over (AckMsgID + AckConversationID + AckType + AckSenderIdentity) |

**ACK context:** AckMsgID + AckConversationID uniquely identifies the message being acknowledged. The Signature provides integrity and non-repudiation.

### KEY_CHANGE (0x0D)

```
+------------------+------------------+------------------+------------------+------------------+
| MessageID (8)    | NewIdentityHash (32) | NewIdentitySigningPublic (32) | NewIdentityDHPublic (32) |
+------------------+------------------+------------------+------------------+
| NewDeviceSigningPublic (32) | NewDeviceDHPublic (32) | Signature (64)   | ProofOfPossession (64) |
+------------------+------------------+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, message ID for this key change |
| NewIdentityHash | 32 bytes | SHA-256 of new Identity Signing Key public key |
| NewIdentitySigningPublic | 32 bytes | New Identity Signing Key public key (Ed25519) |
| NewIdentityDHPublic | 32 bytes | New Identity DH Key public key (X25519) |
| NewDeviceSigningPublic | 32 bytes | New Device Signing Key public key (Ed25519) |
| NewDeviceDHPublic | 32 bytes | New Device DH Key public key (X25519) |
| Signature | 64 bytes | Ed25519 by OLD Identity Signing Key over all new public keys |
| ProofOfPossession | 64 bytes | Ed25519 by NEW Identity Signing Key over challenge (timestamp + sender identity + NewIdentitySigningPublic) |

### HEARTBEAT (0x0E)

```
+------------------+------------------+
| MessageID (8)    | Timestamp (8)    |
+------------------+------------------+
| Signature (64)   |                  |
+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| MessageID | 8 bytes | uint64, message ID for this heartbeat |
| Timestamp | 8 bytes | uint64, Unix milliseconds |
| Signature | 64 bytes | Ed25519 signature over (MessageID + Timestamp + SenderIdentity) |

### ERROR (0x0F)

```
+------------------+------------------+
| ErrorCode (2)    | MessageLen (2)   | Message (N)     |
+------------------+------------------+------------------+
```

| Field | Size | Description |
|-------|------|-------------|
| ErrorCode | 2 bytes | uint16: 0x0001=protocol violation, 0x0002=authentication failed, 0x0003=rate limited, 0x0004=unsupported version, 0x0005=malformed frame |
| MessageLen | 2 bytes | uint16, length of error message (0-256) |
| Message | N bytes | UTF-8 human-readable error |

## Authentication and integrity

### AuthTag computation

Every frame in P-2 (Wi-Fi only) and P-4 includes a 32-byte HMAC-SHA256 AuthTag computed over:
```
AuthTag = HMAC-SHA256(auth_key, Version || Type || Flags || PayloadLen || Payload)
```

**Auth key per phase:**
- P-0 (discovery): No AuthTag field (frame ends after payload)
- P-1 (TLS): No AuthTag field (TLS record layer provides integrity)
- P-2 (Wi-Fi only): Temporary key derived from TLS exporter using label "LocalConnect P-2"
- P-2 (Bluetooth): No AuthTag field (Ed25519 payload signatures provide integrity)
- P-3 (mutual approval): No AuthTag field (Ed25519 payload signatures provide integrity)
- P-4 (session establishment): Session establishment key = `HKDF-Expand(PRK, info="LocalConnect session auth key", L=32)`
- P-5 (application frames): No AuthTag field (XChaCha20-Poly1305 AEAD provides authentication)

**Send/receive keys:** For P-2 Wi-Fi, separate HMAC keys are derived for sending and receiving using TLS exporter context "LocalConnect P-2 client" and "LocalConnect P-2 server" respectively.

**AEAD and HMAC separation:** XChaCha20-Poly1305 AEAD provides message encryption and authentication at the application layer. The frame AuthTag (HMAC-SHA256) provides transport-layer frame integrity. They use different keys. AEAD never uses the same key as the frame HMAC.

### Malformed input policy

1. If PayloadLen > 65,535, the frame is rejected and the connection is terminated.
2. If the AuthTag does not match (in P-2 Wi-Fi or P-4), the frame is silently dropped and the connection is terminated.
3. If the Version is outside the negotiated range, ERROR(0x0004) is sent and the connection is terminated.
4. If the Type is unknown, ERROR(0x0001) is sent.
5. If the payload is malformed (wrong size, invalid encoding), ERROR(0x0005) is sent.
6. All error conditions must not crash the application — the connection is closed gracefully.

## Version-range negotiation

1. During HELLO exchange, each side sends MinVer and MaxVer.
2. Both sides compute: `common_min = max(A.MinVer, B.MinVer)`, `common_max = min(A.MaxVer, B.MaxVer)`.
3. If `common_min > common_max`, connection is terminated with ERROR(0x0004).
4. The negotiated version is `common_max`.
5. All subsequent frames use Version = negotiated version.

## Field limits

| Field | Maximum |
|-------|---------|
| Device name | 64 bytes (UTF-8) |
| Error message | 256 bytes (UTF-8) |
| Message payload | 65,535 bytes |
| One-time prekeys per batch | 100 |
| Skip message window | 100 messages |
| Outgoing queue retention | 30 days |
| Invitation expiry | 24 hours (default) |

## Protocol extension and feature ownership

The wire protocol defines the base transport and authentication layer. Later features have defined ownership:

| Feature | Protocol owner | Design document | Milestone |
|---------|---------------|-----------------|-----------|
| File transfer initiation, chunks, resume, cancel | services/transfer-engine | 06-Calls-Files-and-Groups.md | M-7 |
| Voice/video call invitation, answer, termination, media negotiation | features/calling | 06-Calls-Files-and-Groups.md | M-9 |
| Group membership events, group key distribution | features/groups | 06-Calls-Files-and-Groups.md | M-10 |
| Message editing, replies, reactions, forwarding | features/messaging | 05-Messaging-and-Offline-Delivery.md | Later release |

All later features use the same wire protocol frame format (version, type, flags, payload, auth tag). New message types are allocated from the type registry (0x10-0xFF reserved for future features).

Protocol extensions must:
1. Use the same framing format (8-byte header + payload + optional 32-byte auth tag).
2. Define a new message type value (0x10+).
3. Specify canonical binary payload encoding.
4. Define authentication and integrity requirements for the new type.
5. Be version-gated: new types are only used when both sides negotiate a protocol version that supports them.

## Deliverable status

Wire protocol framing and authentication phases are specified as a draft proposal. The wire protocol is NOT fully specified until F-001 selects a cryptographic protocol and the message formats are redesigned accordingly. Serialization format, canonical payload encoding, and session transcript binding in AAD remain unresolved. The owner directed that first-release connection setup use QR/manual endpoint exchange while local Wi-Fi/hotspot transport remains in scope; automatic local discovery is deferred. Implementation during Milestones M-3 (authenticated local transport) and M-4 (mutual approval) requires protocol selection and owner approval first. Protocol version and wire format must be frozen before M-3 exit to ensure interoperability.
