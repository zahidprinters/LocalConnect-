# 12-Threat-Model-and-Security-Review

LocalConnect — Threat Model and Security Review

## Threat model

### Assets to protect
- User identity and LocalConnect ID
- Private keys (device and identity)
- Message content (end-to-end encrypted)
- Connection/trust relationships
- File transfers
- User profile information

### Threat actors
- Local network attacker (same Wi-Fi/hotspot)
- Malicious app on same device
- Physical device access (lost/stolen phone)
- Rooted device attacker (full OS compromise)
- Supply-chain attacker (compromised build/dependency)
- Traffic analysis attacker (metadata observation)
- Denial-of-service attacker (resource exhaustion)
- Compromised trusted contact
- Replay / impersonation attacker

### Threats and mitigations

| Threat | Attack surface | Mitigation |
|--------|---------------|------------|
| Impersonation | Identity spoofing | Cryptographic identity + public-key fingerprints + QR verification |
| Replay attacks | Network messages | Nonces + timestamps + message deduplication + authenticated encryption |
| Invalid signatures | Connection requests | Signature verification over the selected, canonical identity-claim format; exact algorithm and library remain pending approval |
| Tampered messages | Message transport | Authenticated encryption selected and reviewed under F-001; exact primitive construction remains pending approval |
| Unauthorized connection | Discovery → messaging | Mutual approval gate; no communication before approval |
| Rejected/blocked users | Trust service | Block/revocation invalidates trust; prevents new sessions |
| Revoked identities | Device replacement | Key rotation + identity verification on new device |
| Malformed network packets | Transport layer | Input validation on all incoming network data |
| Invitation spam | Connection service | Rate-limit invitations; expire old pending requests |
| Compromised device | Key storage and process memory | Use the owner-approved platform key-protection design; never log private material. No storage design protects secrets from a fully compromised running OS. |
| Rooted device | Full OS compromise | Treat device compromise as a loss of local trust; detection may be incomplete and is not a security guarantee. Define response and recovery behavior under the approved identity/key lifecycle. |
| Supply-chain compromise | Build dependencies | Pin dependency versions; verify signatures; dependency-auditing skill review before adoption |
| Traffic analysis | Network metadata | Timing, size, frequency and some routing metadata may remain observable. End-to-end content protection is a required property but is not yet validated for a selected protocol. |
| Discovery correlation | Passive advertisements, display labels and timing | Do not advertise stable LocalConnect IDs, device IDs, identity fingerprints or public identity keys; use rotating/expiring discovery identifiers; minimize optional display metadata; treat timing and labels as residual correlation signals; expose identity only during explicit invitation/verification |
| Denial-of-service | Connection/service | Rate limiting; connection timeouts; invitation expiry; message queue limits; battery-aware background modes |
| Group member removal | Group encryption | The selected, reviewed group protocol must prevent removed members from decrypting future group messages; MLS is not assumed until selected |

## Security review requirements

All security-sensitive changes require Security Engineer review + human approval:
- Encryption protocol and library selection
- Identity and key management
- Connection approval and trust
- Credential/key storage
- Network data validation
- Group key management
## Cryptographic review status

**Not finalized.** No cryptographic primitive, protocol, or implementation library has been selected. Signal, MLS and other established protocols may be evaluated as candidates; there is no assumption that Signal is the one-to-one protocol or MLS is the group protocol. Primitive choices depend on the selected, independently reviewed protocol and its Android implementation.

A qualified cryptography specialist must review the actual protocol construction, key lifecycle, and security properties before implementation. The protocol must not be implemented based solely on this document.

## Additional security considerations

| ID | Area | Requirement |
|----|------|-------------|
| S-01 | Protocol selection | Select and review an actual maintained protocol implementation before implementation. |
| S-02 | Prekey consumption | Define atomic prekey reservation, consumption, duplicate handling and replenishment. |
| S-03 | Forward secrecy review | Have a cryptography specialist review the actual protocol construction and its security properties. |
| S-04 | Anti-rollback | State only guarantees supported by an independently maintained trusted mechanism; an ordinary backup generation ID is not an anti-rollback anchor. Document session recovery limits. |
| S-05 | Identity rotation | Define identity rotation with old-key continuity, new-key possession proof and out-of-band verification. |
| S-06 | Memory zeroization | Document realistic limitations of managed-runtime memory, garbage collection and native-library buffers (see 04-Identity-Trust-and-Security-Protocol.md). |

## Key lifecycle review points

- Key generation
- Protected key storage (provider and Android API behavior pending F-008)
- Authenticated key establishment using the owner-selected, independently reviewed protocol (F-001 open)
- Key rotation (on compromise or device replacement)
- Key backup (encrypted, user-controlled, identity keys only)
- Key revocation
- Any verified anti-rollback mechanism; backup generation IDs and database sequence numbers alone are not trusted rollback anchors

## Additional threats

| Threat | Attack surface | Mitigation |
|--------|---------------|------------|
| Database rollback | Restoring older backup | No complete anti-rollback guarantee is currently established; transactions protect atomicity, and backup generation metadata is not an independent trusted anchor |
| Memory scraping | Managed runtime limitations | Apply the owner-approved key-protection design; best-effort memory clearing is not a guarantee. Provider and hardware-backed behavior remain unselected. |
| WAL file remnants | Deleted data in database journals | Regular WAL checkpoint; physical purge; zeroized temporary files |
| Attachment key exposure | Per-file key storage | Wrapped by DEK in encrypted database; deleted with message |
| Lock-screen change | Keystore key invalidation | Re-wrap DEK after user re-authentication; fallback to software-wrapped key |
| Corrupted database | Checksum mismatch | Quarantine corrupted files; restore from backup; empty database fallback |
| Discovery correlation | Repeated stable identifiers, display names or timing | Rotating and expiring identifiers; minimal optional labels; user-controlled visibility; rate limits; residual correlation risk documented |
