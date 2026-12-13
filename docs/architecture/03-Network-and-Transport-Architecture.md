# 03-Network-and-Transport-Architecture (Expanded Contracts)

LocalConnect — Network and Transport Architecture — Interface Contracts

**Status:** Planning proposal only. The transport and certificate details below are not approved implementation contracts. F-009 (certificate/TLS profile), F-018 (Android local-network permission behavior), F-023 (architecture/contracts) and F-031 (discovery privacy/wire consistency) remain open. Platform/API and provider claims must be verified against current Android documentation and real devices before approval.

**Owner direction (OD-12, 8 December 2026):** First-release setup uses manual/QR endpoint exchange; automatic NSD/mDNS discovery is deferred. Local Wi-Fi/hotspot communication remains in scope. This does not resolve F-018 permission behavior, select endpoint payloads, or approve any transport/authentication contract.

**D-014 conflict:** The owner approved stable identifiers for later discovery, while the existing privacy requirements call for rotating/expiring discovery identifiers and prohibit continuous stable identity advertisements. Keep automatic discovery and stable identifiers out of implementation until the requirement conflict is resolved and independently reviewed.

Transport choices, numeric timeouts, frame limits and fallback behavior below are planning placeholders, not approved requirements. In particular, the wire-size/reassembly contract remains open under F-006/F-013.

## Transport interface (formal contract)

**Security boundary warning:** This pseudocode is not an approved API contract. `connect()` must not expose an application-send-capable channel before peer authentication. The final API must distinguish unauthenticated transport establishment from an authenticated channel and expose application `send` only after authentication succeeds. Define cancellation, errors, lifecycle and backpressure before implementation.

```
interface Transport {
    // Discovery
    Future<DiscoveryResult> discover(DiscoveryParams params);
    Future<AdvertisementResult> advertise(AdvertisementParams params);
    
    // Connection: returns an unauthenticated channel only
    Future<UnauthenticatedChannel> connect(DeviceEndpoint endpoint);
    Stream<UnauthenticatedChannel> listen(ListenParams params);
}

// This type has no application send/receive methods.
interface UnauthenticatedChannel {
    Future<void> close();
    ConnectionQuality getConnectionQuality();
    String getTransportType(); // "wifi", "bluetooth", "internet-p2p"
}

// Only NetworkAuthenticator may produce this type after peer authentication.
interface AuthenticatedChannel {
    Future<void> send(WireFrame frame);
    Stream<WireFrame> receive();
    Future<void> disconnect();
    ConnectionQuality getConnectionQuality();
    String getTransportType(); // "wifi", "bluetooth", "internet-p2p"
    int getNegotiatedMTU();
}
```

## Transport implementations

### Wi-Fi transport (transport/wifi)

- First-release endpoint setup: user-mediated QR/manual exchange. NSD / mDNS / DNS-SD discovery is deferred and not part of the first-release transport.
- Connection: TCP sockets with TLS 1.3.
- Authentication: Mutual TLS using the certificate and key profile approved under F-009. Signature, key-agreement, certificate-chain and device-identity roles are pending the selected protocol.
- Timeout: Connection 10s; discovery 30s; retry with exponential backoff (1s, 2s, 4s, 8s, max 30s).
- Multiple interfaces: Prefer Wi-Fi over mobile data; avoid metered connections when possible.
- Hotspot multicast fallback: If multicast unavailable, use NSD service picker (user selects device).

### TLS authentication certificate-chain proposal (NOT APPROVED — F-009 OPEN)

The following certificate/key profile is retained as a proposal for review only. It is not a verified Android provider profile or implementation instruction. In particular, certificate constraints, CA/keyCertSign semantics, Ed25519/RSA support, SAN/EKU, TLS provider behavior, hardware-backed key support and API-level claims require standards review and device/provider verification. Do not generate or accept certificates from this table as a normative profile.

Certificate chain: the exact identity-certificate, device-certificate and TLS-certificate roles are pending F-009.

The approved profile must define issuer relationships, public-key types, BasicConstraints, keyUsage, EKU, SAN, validity and Android provider support. Ed25519, X25519, RSA and keyCertSign roles must not be inferred from this planning section.

**Certificate verification procedure:**
1. Verify the TLS certificate chain using the approved F-009 profile.
2. Verify the approved identity credential fingerprint matches the expected LocalConnect identity (via QR code or manual comparison during mutual approval).
3. Verify the approved device credential and device-certificate binding.
4. Check certificate revocation status (locally maintained revocation list).
5. Bind the TLS-authenticated peer to the LocalConnect identity verified during mutual approval.

**Key usage constraints (provisional — F-009 OPEN):**

These constraints are draft proposals pending F-009 certificate profile review. Do not implement any keyUsage or EKU profile until the selected protocol and certificate profile are approved.

- Define whether device credentials may sign certificate chains.
- Define whether TLS uses direct or delegated keys.
- Define whether transport authentication has a separate wire-level signature/MAC context.

**TLS provider and key management by Android version (provisional — F-009 OPEN):**

These values are draft proposals pending F-009 certificate profile review. Do not implement from this table until the selected protocol and certificate profile are approved.

| Android version | TLS provider | Key storage | Client cert key type | Fallback |
|-----------------|-------------|-------------|---------------------|----------|
| API 29–32 (Android 10–12) | Pending F-009 | Pending F-009 | Pending F-009 | Pending F-009 |
| API 33+ (Android 13+) | Pending F-009 | Pending F-009 | Pending F-009 | Pending F-009 |
| API 37+ (Android 17+) | Pending F-009 | Pending F-009 | Pending F-009 | Account for approved ACCESS_LOCAL_NETWORK behavior via the approved discovery/picker design |

### Bluetooth transport (transport/bluetooth)

- Discovery: BLE scan + advertise.
- Connection: GATT or RFCOMM.
- Authentication: Use the protocol-specific device identity and authentication mechanism approved under F-001/F-009.
- Packet segmentation: Negotiated MTU via BLE ATT_MTU exchange; dynamic fragmentation and reassembly.
- Fragment identifiers and reassembly timeouts for fragmented messages.
- Duplicate and missing fragment detection and handling.
- Size limit: 16 MB max file transfer over Bluetooth.
- Reconnection: Automatic reconnect on signal loss; resume interrupted transfers.
- Timeout: Scan 30s; connect 15s.

### Bluetooth fragmentation (corrected)

BLE MTU is negotiated during connection via ATT_MTU exchange:

| Parameter | Value |
|-----------|-------|
| Default MTU assumption | 23 bytes (BLE 4.0 minimum) |
| Android 14 initial request | 517 bytes (per Android BluetoothGatt documentation) |
| Negotiated MTU | Determined by ATT_MTU exchange (device-dependent, typically 23-517 bytes) |
| Maximum frame payload | Unselected; 65,535 bytes is a historical draft value, not a wire limit |
| Fragmentation | Frames larger than MTU are fragmented with sequence numbers |
| Fragment reassembly timeout | 30 seconds |
| Duplicate fragment detection | By fragment sequence number |
| Missing fragment handling | Request retransmission or abort frame |

**Important:** The negotiated MTU is determined at connection time and may be as low as 23 bytes. The implementation must not assume any specific MTU value and must handle fragmentation dynamically based on the negotiated MTU minus ATT protocol overhead (3 bytes for ATT header).

### Internet P2P transport (candidate only; later release scope unapproved)

- Candidate protocol: WebRTC with ICE/STUN/TURN; not selected.
- Signaling: Direct device-to-device exchange (no central server).
- NAT traversal: STUN + optional TURN relay.
- Timeout: ICE gathering 10s; connection 30s.

## Network authentication contract

```
interface NetworkAuthenticator {
    // Authenticate peer before any application data
    Future<AuthenticatedChannel> authenticate(UnauthenticatedChannel channel, PeerIdentity expected);
    
    // Verify the approved TLS certificate chain and device credential binding
    Future<boolean> verifyDeviceCertificate(DeviceCertificate cert, ApprovedDeviceCredential credential);
    
    // Verify QR fingerprint out-of-band
    Future<boolean> verifyFingerprint(String displayedFingerprint, String scannedFingerprint);
    
    // Verify wire protocol authentication using the selected protocol context
    Future<boolean> verifyWireAuthentication(WireFrame frame, AuthenticatedSessionKey sessionKey);
}
```

Authentication steps:
1. Transport layer establishes an encrypted channel using the approved TLS certificate profile.
2. Exchange the credentials required by the approved identity and protocol design.
3. Verify certificate and device-identity bindings according to F-009.
4. Verify identity fingerprint (QR or manual comparison).
5. Verify wire protocol AuthTag on each frame.
6. Mark channel authenticated; only then allow application messages.

## Secure transport contract (provisional)

```
interface SecureTransport {
    // All messages encrypted and authenticated before leaving device
    Future<void> sendSecured(PlaintextMessage message, PeerIdentity recipient);
    
    // All incoming messages decrypted and authenticated before delivery
    Stream<PlaintextMessage> receiveSecured();
    
    // Rotate session keys (post-compromise recovery)
    Future<void> rotateKeys();
    
    // Detect tampering
    boolean verifyIntegrity(ReceivedMessage message);
}
```

**Status:** Provisional interface proposal pending protocol selection (F-001). Not an approved implementation contract.

## Transport switching contract

```
interface NetworkManager {
    // Detect available transports
    List<TransportType> getAvailableTransports();
    
    // Select best transport for given endpoint
    TransportType selectBestTransport(DeviceEndpoint endpoint);
    
    // Switch transport mid-connection (no duplicate messages, trust preserved)
    Future<void> switchTransport(AuthenticatedChannel current, TransportType target);
    
    // Monitor connection quality
    ConnectionQuality monitorQuality(AuthenticatedChannel channel);
    
    // Recover after network change
    Future<void> recoverAfterNetworkChange();
}
```

### Transport switching rules

- Trust state (ACCEPTED) is independent of transport state. Transport switching does not affect trust.
- No duplicate messages during switch.
- **Transaction model:** Before switching transports, the sender persists the encrypted outbound frame and current ratchet state atomically in the database. The exact same ciphertext is retried on the new transport — the message key is never reused to encrypt a different plaintext.
- In-flight messages complete on original transport or are re-sent once on new transport using the persisted ciphertext.
- Message deduplication by message ID prevents duplicates.
- Ratchet session persists across transport switches — session keys are transport-independent.
- If both devices initiate switching simultaneously, the device with the lexicographically smaller LocalConnect ID wins; the other device follows.
- User notified of transport change (optional).
- A ratchet session can be active over one transport and continue over another after switch.


## Discovery contract (minimal data)

```
data class DiscoveryInfo(
    val rotatingDiscoveryId: ByteArray, // Ephemeral identifier; not a stable account/device ID
    val displayLabel: String?,          // Optional user-visible metadata; may enable correlation
    val transportTypes: List<String>,   // Available transport classes only
    val expiryTimestamp: Long           // Bounded advertisement expiry
)
```

This is a conceptual discovery model, not a frozen wire encoding. Field sizes, rotation period, expiry bounds and the invitation-time identity exchange must be specified in the reviewed wire protocol before implementation.

**Never advertise:** stable LocalConnect ID, stable device identifier, identity fingerprint, public identity keys, phone number, private keys, message content, location or unnecessary profile information. Optional display labels and advertisement timing can still enable correlation and must be treated as metadata.

### Discovery privacy and identifier rotation

- Discovery advertisements must not continuously expose a stable LocalConnect ID or stable device fingerprint.
- Use cryptographically random, rotating, expiring, locally scoped discovery identifiers. Do not derive the advertised identifier directly from a stable identity or device key. The mapping to the cryptographic identity may be retained only in application state and revealed only during an authenticated invitation/identity exchange.
- Advertise the minimum fields needed for discovery and transport selection: rotating identifier, short display name, transport availability, and bounded expiry.
- Identity public keys and full identity fingerprints are disclosed only during invitation, explicit identity exchange, or mutual verification.
- Visibility is user-controlled. Nearby discovery is off unless the user explicitly enables a discovery mode.
- Discovery spam is bounded by a per-identifier and per-time-window rate limit, plus a maximum pending-invitation count.
- System-mediated NSD picker disclosure and Android 17 local-network restrictions take precedence over broad background scanning.
- Threat model 12 must treat stable identifiers, advertisement timing and display names as metadata that may enable correlation.

## Connection timeout and retry policies

| Operation | Initial timeout | Max retries | Backoff strategy |
|-----------|----------------|-------------|------------------|
| Discovery | 30s | 3 | Fixed 10s |
| Connection | 10s | 5 | Exponential (1s→30s) |
| Message send | 5s | 3 | Exponential (1s→10s) |
| Authentication | 10s | 3 | Fixed 5s |
| Fragment reassembly | 30s | N/A | Abort frame |

## Connection ownership and lifecycle

- Connection Manager (shared service) owns all connections.
- Features request connections via Network Manager; do not manage sockets directly.
- Transport lifecycle: Disconnected → Connecting → Authenticated → Connected → Idle → Disconnecting → Disconnected.
- Idle connections closed after 5 minutes of inactivity.
- Duplicate connections to same peer prevented (one active connection per peer).
- Trust state (Pending/Accepted/Blocked/Revoked) is independent of transport state.

## Multiple network interfaces

- Wi-Fi preferred over Bluetooth for messaging/media.
- Bluetooth used when Wi-Fi unavailable.
- Mobile data used only if Wi-Fi unavailable and user permits.
- No simultaneous active connections to same peer over multiple transports.
- Transport switching preserves ratchet session and trust state.

## Deliverable status

Interface contracts are planning proposals only. Interface contracts remain incomplete pending F-009 (certificate/TLS profile), F-018 (Android local-network permission behavior), F-023 (architecture/contracts) and F-031 (discovery privacy/wire consistency). No implementation date or milestone is assigned until those findings are accepted and the protocol is selected under F-001.
