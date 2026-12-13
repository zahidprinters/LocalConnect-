# 01-Requirements-and-Product-Specification (Expanded)

LocalConnect — Requirements and Product Specification

## Requirement categories

| Category | Meaning | Example |
|----------|---------|---------|
| Mandatory | Must exist in the product | Mutual connection approval |
| Initial release | Required for first usable version | Local encrypted messaging |
| Later release | Planned but not required initially | Internet P2P |
| Optional | User can enable or disable | Phone-number verification |

## Scope reconciliation (master plan vs architecture)

The original master plan and architecture package must share **one authoritative feature list**. Reconciliation:

| Feature | Master plan status | Architecture status | First release? |
|---------|-------------------|---------------------|----------------|
| Identity creation | Mandatory | Mandatory | Yes |
| Automatic Wi-Fi discovery | Initial acceptance | M-3 | No — first release uses manual/QR endpoint exchange; automatic discovery deferred |
| Hotspot communication | Initial acceptance | M-3 | Yes |
| Bluetooth discovery | Initial acceptance | M-8 (later) | No |
| Mutual approval | Mandatory | M-4 | Yes |
| Encrypted messaging | Initial acceptance | M-5 | Yes |
| Offline queue | Initial acceptance | M-6 | Yes |
| Local persistence | Mandatory | M-5/M-6 | Yes |
| File sharing | Later | M-7 | No |
| Voice calling | Later | M-9 | No |
| Video calling | Later | M-9 | No |
| Groups | Later | M-10 | No |
| Message editing/deletion | Master plan feature | Not yet assigned | No |
| Replies/reactions | Master plan feature | Not yet assigned | No |
| Voice messages | Master plan feature | Not yet assigned | No |
| Conversation search | Master plan feature | Not yet assigned | No |
| Message forwarding | Master plan feature | Not yet assigned | No |
| Pinned/starred messages | Master plan feature | Not yet assigned | No |
| User reporting/abuse | Master plan feature | Not yet assigned | No |
| Backup/restore | APP-043 / R-22 | First-release scope under consideration; implementation details and independent review remain gated |
| Internet P2P | Future | M-13 | No |

**Owner direction (OD-12, 8 December 2026):** First-release connection setup uses user-mediated QR/manual endpoint exchange. Local Wi-Fi/hotspot communication remains in scope after endpoint exchange; automatic NSD/mDNS discovery is deferred. The owner rationale was not supplied. This direction does not select endpoint payloads, wire encoding, authentication or permission behavior.

**First-release scope direction:** Identity, manual/QR endpoint exchange, local Wi-Fi/hotspot communication, mutual approval, encrypted messaging, offline queue, local persistence are approved. Backup/restore scope under consideration; R-22 archive contents, key hierarchy, recovery promises, UX and mechanism remain unresolved and must pass independent review before implementation. Automatic discovery is deferred. Advanced editing, reactions, voice messages, search and reporting remain later-release or optional.

**M-1 shell scope:** The initial authorized implementation, if later separately approved, is a minimal splash/startup and navigation shell with safe core/database initialization, module registry, universal hooks, redacted diagnostics and Debug-only feature controls. No messaging, calls, discovery or file feature is activated by the shell. Feature order and APP IDs are tracked in [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md); the roadmap remains authoritative for milestone gates.

---

## Product direction and evidence state

| Question | Recommendation |
|----------|----------------|
| Initial platform | Android phones first; tablets supported |
| Minimum Android version | Android 10 (API 29) minimum; API 36 target |
| User identity | Cryptographic LocalConnect ID as real identity |
| Username | User-friendly alias, not security identity |
| Phone number | Optional, never required for local communication |
| Account recovery | First-release backup/restore scope under consideration; identity recovery and history recovery are distinct; exact archive/key/UX policy remains deferred under R-22 and independent review |
| Internet infrastructure | Optional; local operation never depends on it |
| Offline delivery | Local outgoing queue; no delivery promise while recipient unreachable |
| Message history | Stored locally; backup/restore scope under consideration for first release on 10 December 2026; readable-history promise, archive format, key hierarchy and recovery UX remain unapproved |
| Groups | After reliable one-to-one messaging |
| Calls | Local one-to-one voice first, then video |
| Multiple devices per user | Design identity model to support; defer implementation |
| Message deletion | Define separately for local vs remote deletion |
| User blocking | Mandatory; prevents new requests and communication |
| User reporting / abuse | Local report export; no central reporting service in first release |
| Internet P2P rendezvous | Direct peer exchange of connection info; STUN/TURN/relay requirements remain an owner and architecture decision; no guaranteed connectivity across NAT |
| Bluetooth fallback scope | Later release (M-8); first release uses Wi-Fi/hotspot only. Bluetooth discovery and fallback communication implemented after core messaging is proven. |
| Android 17 local network | If targeting API 37+, prefer the NSD service picker for user-selected discovery; this is a privacy-preserving design choice, not a requirement for apps targeting API 36 |
| Target SDK strategy | Proposed target SDK: API 36; compile SDK: API 37. Android 17 local-network protections are enforced for apps targeting API 37 or higher; compiling against API 37 alone does not activate the restriction. Reconfirm platform policy before release. |

---

## Unresolved questions (decision register entries)

- Can users have several devices under one identity?
- Can an accepted connection be revoked from either side?
- Can users communicate with someone discovered but not yet trusted? (Recommendation: only restricted connection invitation, never ordinary messages or calls)
- Should connection requests expire?
- Can group administrators remove members, and how are removed members excluded from future messages?
- How will users back up private keys without making account recovery insecure?
- Should users be able to operate LocalConnect without a username?
- How much message history should be retained?
- Should internet connectivity be completely optional, or should users enable external relay services?
- How does user reporting work without a central server? (Recommendation: local report export; user shares report externally)
- How do peers exchange connection information for internet P2P? (Recommendation: direct exchange via QR code or local network; STUN/TURN optional; no guaranteed connectivity across NAT)

---

## User journeys (first release)

### J-01: Create identity
1. User installs LocalConnect.
2. The app creates identity and device credential material according to the protocol and key-lifecycle design approved under F-001/F-008.
3. Identity credential roles, provider support, wrapping, export and recovery behavior remain unselected and must not be inferred from Ed25519/X25519 or Android Keystore candidate text.
4. Device credential roles and hardware backing remain protocol- and API-dependent; a new device provisions its own device credentials.
5. User chooses optional username and display name.
6. QR code generated for identity invitation.

### J-02: Discover nearby user
1. User initiates a connection by scanning a QR code or entering endpoint information manually.
2. The app displays only the identity and endpoint information allowed by the later owner-approved protocol and UX.
3. Automatic NSD/mDNS discovery is not part of the first release.
4. No private information is passively broadcast; exact QR/manual payloads remain protocol-dependent.

### J-03: Send connection request
1. User reviews the peer information obtained through the user-mediated QR/manual exchange.
2. User sends signed connection request (identity, nonce, expiry).
3. Request pending until recipient acts.

### J-04: Accept connection request
1. Recipient reviews sender identity and public fingerprint.
2. Recipient accepts or rejects.
3. If accepted, both verify approval and identity signatures.
4. Trusted connection established.

### J-05: Send encrypted message (online)
1. Sender composes message.
2. Message encrypted with session key.
3. Message sent over secure transport.
4. Recipient receives, decrypts, stores.
5. Delivery receipt sent back.

### J-06: Send encrypted message (offline recipient)
1. Sender composes message.
2. Message saved to local database with state Queued.
3. Sender retries delivery with exponential backoff when recipient reachable.
4. Deduplication prevents duplicate delivery.
5. State transitions Queued → Transmitted → Delivered → Read.

### J-07: Block user
1. User blocks trusted contact.
2. Trust relationship invalidated.
3. New sessions and communication denied.
4. Existing messages retained locally.

---

## Acceptance criteria rule

A requirement is complete only when it has a measurable acceptance test that passes. Document appearance alone is not completion.

## Requirement register (traceable IDs)

| ID | Category | Requirement | Acceptance test (measurable) | Status |
|----|----------|-------------|------------------------------|--------|
| R-01 | Mandatory | Mutual connection approval before trusted connection | Two devices cannot message before both approve; test passes on real devices | Proposed |
| R-02 | Mandatory | End-to-end encryption for private conversations | Messages decrypt only by intended recipient; third-party cannot decrypt captured traffic | Proposed |
| R-03 | Mandatory | No mandatory central server | App functions fully offline on LAN; no server dependency in code | Proposed |
| R-04 | Initial release | Local encrypted messaging | Two devices exchange encrypted text over Wi-Fi; message content verified end-to-end | Proposed |
| R-05 | Initial release | Offline message queue | Sender queues message; delivers on reconnection without duplication; message ID unique | Proposed |
| R-06 | Initial release | Local database persistence | Messages survive app restart; database migration preserves existing conversations | Proposed |
| R-07 | Later release | Automatic Wi-Fi discovery | After explicit scope approval, two phones on the same Wi-Fi discover each other via an approved user-controlled mechanism | Proposed — deferred by owner direction |
| R-08 | Initial release | Mobile hotspot communication | Two phones establish communication via user-mediated QR/manual endpoint exchange over a hotspot in both directions | Proposed |
| R-09 | Later release | Bluetooth fallback | Small messages transfer over Bluetooth; clearly indicated as fallback | Proposed |
| R-10 | Later release | Voice calling | Local one-to-one voice call between trusted devices; audio bidirectional | Proposed |
| R-11 | Later release | File sharing | Resumable, integrity-verified file transfer; SHA-256 match after transfer | Proposed |
| R-12 | Later release | Groups | Group messaging with membership key rotation; removed member cannot decrypt future messages | Proposed |
| R-13 | Optional | Phone number verification | Optional; never required for local use | Proposed |
| R-14 | Optional | Internet P2P | Cross-network connectivity has no mandatory relay or central-server promise; the owner must approve whether STUN, TURN or manual endpoint exchange is required for the supported topology | Proposed |
| R-15 | Later release | Message editing/deletion | Edited message shows edit indicator; deleted message removed from local DB | Proposed |
| R-16 | Later release | Replies/reactions | Reply links to parent message; reaction appears on message | Proposed |
| R-17 | Later release | Voice messages | Voice message recorded and played back; duration displayed | Proposed |
| R-18 | Later release | Conversation search | Search returns matching messages within conversation | Proposed |
| R-19 | Later release | Message forwarding | Forwarded message retains original sender attribution | Proposed |
| R-20 | Later release | Pinned/starred messages | Pinned message appears at top of conversation; starred accessible from list | Proposed |
| R-21 | Later release | User reporting/abuse | Report submitted; reported user can be blocked | Proposed |
| R-22 | First release | Backup/restore | Nadeem Abbas approved backup/restore scope on 10 December 2026; identity recovery and history recovery remain separate. Archive contents, key hierarchy, KDF/archive format, recovery UX and independent security review remain required. | Owner scope approved; detailed mechanism pending |
