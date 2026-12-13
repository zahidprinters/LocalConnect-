# Decision Register — Complete Detailed Entries (D-001 to D-032)

Each decision includes context, alternatives considered, rationale, consequences, status, and approver. Record owner approval per decision; approval of individual entries does not by itself close Gate A or M-0.

## D-001 — Local-first P2P; optional internet, never required for local operation

**Context:** LocalConnect must remain useful without internet access. Internet connectivity is a future extension.

**Alternatives considered:**
- Central server for all messaging — Rejected (violates core principle 1: no mandatory central server)
- Hybrid server + P2P — Rejected for first release (adds complexity not needed locally)
- Local-first P2P with optional internet later — Selected

**Rationale:** Preserves serverless operation; keeps first release simple and testable.

**Consequences:** Offline delivery limited to when devices are in range; internet P2P requires STUN/TURN/NAT traversal investigation later.

**Dependencies:** Affects D-006, D-005

**Owner approval:** Approved by the project owner on 8 December 2026. No additional rationale was supplied; the rationale above remains the register's proposed rationale.

- **Status:** Approved
- **Approver:** Project owner
- **Date:** 8 December 2026
**Decision revision:** 1

---

## D-002 — Cryptographic LocalConnect ID as real identity; username is alias only

**Context:** Usernames cannot be globally unique without a central naming authority.

**Alternatives considered:**
- Phone number as identity — Rejected (requires external verification, not serverless)
- Username as identity — Rejected (no uniqueness guarantee)
- Cryptographic LocalConnect ID derived from public identity key — Selected

**Rationale:** Provides verifiable, serverless identity. Username is a user-friendly alias only; not proof of identity.

**Consequences:** Users must manage identity backup/recovery; username collisions possible but non-security-relevant.

**Dependencies:** Affects D-003, D-008

**Owner approval:** Approved by Nadeem Abbas on 10 December 2026.
- **Status:** Approved
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-003 — Phone number optional; never required for local communication

**Context:** Phone verification normally requires an external provider, conflicting with serverless operation.

**Alternatives considered:**
- Phone number required — Rejected (violates serverless principle)
- Phone number optional with optional verification — Selected
- Phone number not supported at all — Considered but deferred for future UX

**Rationale:** Preserves serverless operation while allowing optional verification when user chooses.

**Consequences:** No phone-based lookup in first release; users discover via LocalConnect ID or QR code.

**Dependencies:** Depends on D-002

**Owner approval:** Approved by Nadeem Abbas on 10 December 2026.
- **Status:** Approved
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-004 — Mutual approval required; discovery never grants communication

**Context:** Neither user can establish trusted connection without the other's explicit approval.

**Alternatives considered:**
- Auto-trust on discovery — Rejected (security risk)
- One-way approval — Rejected (violates mutual consent)
- Bilateral handshake with both parties confirming — Selected

**Rationale:** Core security principle; unapproved users limited to connection invitations only.

**Consequences:** Adds onboarding steps; discovery data must be minimal (no private info broadcast).

**Dependencies:** Depends on D-002

**Owner approval:** Approved by Nadeem Abbas on 10 December 2026.
- **Status:** Approved
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-005 — Local Wi-Fi/hotspot transport; Bluetooth and internet P2P later

**Context:** Transport and connection-setup strategy. Automatic local discovery is distinct from local Wi-Fi/hotspot communication.

**Alternatives considered:**
- Wi-Fi-only local transport (not approved)
- Bluetooth-primary transport (not approved)
- Local Wi-Fi/hotspot communication after user-mediated QR/manual endpoint exchange; automatic local discovery deferred from first release; Bluetooth fallback and internet P2P later — selected

**Owner direction (OD-12, 8 December 2026):** First-release discovery is manual/QR only; local Wi-Fi/hotspot communication remains in scope. Automatic NSD/mDNS discovery is deferred. Rationale for the owner direction was not provided and remains pending.

**Owner approval (8 December 2026):** Approved by the project owner. The supplied rationale was "yes"; no substantive rationale was provided. The product-scope direction is approved, while platform/permission evidence and transport behavior remain open.

**Proposed rationale:** Local Wi-Fi supports messaging/media; Bluetooth fallback and internet P2P remain proposed later scopes. The reason for deferring automatic discovery awaits substantive owner rationale.

**Consequences:** Bluetooth not guaranteed for video calling in first release.

**Dependencies:** Depends on D-001

- **Status:** Approved
- **Approver:** Project owner
- **Date:** 8 December 2026
**Decision revision:** 1

---

## D-006 — Local-first store-and-forward at sender; no relay peers in first release

**Context:** Offline message delivery without central server.

**Alternatives considered:**
- Encrypted store-and-forward relay peers — Rejected for first release (trust/privacy complexity)
- Sender-side queue with retry on reconnection — Selected

**Rationale:** Simple, testable, no third-party trust. Relay peers deferred.

**Consequences:** Message not delivered until devices meet again; no promise of delivery while recipient unreachable.

**Dependencies:** Depends on D-001

- **Owner approval:** Approved by the project owner on 8 December 2026. No additional rationale was supplied; the rationale above remains the register's proposed rationale.
- **Status:** Approved
- **Approver:** Project owner
- **Date:** 8 December 2026
**Decision revision:** 1

---

## D-007 — Candidate cryptographic algorithms (not finalized)

**Context:** Must not invent custom cryptography per Rule 4.

**Alternatives considered:**
- Custom algorithm — Rejected
- Established libraries only — Selected
- Ed25519 signatures, X25519 key agreement, XChaCha20-Poly1305 encryption — Candidates only

**Rationale:** Modern, well-reviewed constructions. Final protocol selection pending security architecture review.

**Consequences:** Primitive choices remain unapproved until an established protocol is selected and its exact implementation is independently reviewed.

**Dependencies:** Depends on D-002, D-008

**Owner direction:** Nadeem Abbas identified Ed25519/X25519/XChaCha20-Poly1305 as preferred candidates on 10 December 2026.
- **Status:** Owner preference; not approved as a protocol primitive profile
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-008 — Protected key storage and provider profile (proposed)

**Context:** Private keys must be protected at rest.

**Alternatives considered:**
- SharedPreferences / plaintext — Rejected
- Encrypted file with app-derived key — Weaker (key derivable from app)
- Android Keystore — Candidate

**Rationale:** Hardware-backed protection may be available on supported devices; actual provider capabilities and key roles require verification.

**Consequences:** No provider or fallback is approved. Verify API support, hardware backing, exportability and recovery behavior before implementation.

**Dependencies:** Depends on D-002, D-007

**Owner direction:** Nadeem Abbas approved app-generated software keys as the preferred key-provider model on 10 December 2026.
- **Status:** Owner preference; independent key lifecycle review and D-002/D-007 evidence pending
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-009 — Established messaging protocol selection (candidates not selected; Signal indicated as owner preference only)

**Context:** Need established protocols for asynchronous messaging and group key establishment.

**Alternatives considered:**
- Custom protocol — Rejected
- Signal X3DH + Double Ratchet — candidate for evaluation, NOT selected
- MLS RFC 9420 — candidate for evaluation
- Other established protocol — may be considered if Stage A identifies a suitable candidate
- PGP-style — Rejected (not suitable for asynchronous mobile messaging)

**Rationale:** Forward secrecy and post-compromise security properties are requirements to evaluate; no protocol or protocol-to-feature mapping is selected. Owner preference does not constitute selection.

**Consequences:** Candidate compatibility, license, Android integration and independent review evidence must be assessed before owner selection. Custom protocol construction and the historical custom X3DH-derived design are not selectable options.

**Dependencies:** Depends on D-007

**Owner direction:** Nadeem Abbas indicated Signal as owner preference for first release on 10 December 2026, subject to independent Stage A and Stage B review — NOT yet selected or approved.
- **Status:** Owner-selected; evidence and independent review pending
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-010 — Clean Architecture + modular MVVM; Gradle feature modules

**Context:** Module independence is mandatory per project principles.

**Alternatives considered:**
- Monolithic single module — Rejected (violates modularity)
- Three layers: Core / Shared Services / Independent Features — Selected

**Rationale:** Strict layering prevents cross-module coupling; features independent and replaceable.

**Consequences:** More initial setup; interfaces must be stable and versioned.

**Owner approval:** Approved by Nadeem Abbas on 10 December 2026.
- **Status:** Approved
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-011 — Milestone-based roadmap with explicit approval gates

**Context:** Reduce risk of building features on unstable foundation.

**Alternatives considered:**
- Continuous feature development — Rejected (no quality gates)
- 15-phase linear roadmap (original) — Superseded by gated milestones
- Gated milestones M-0 to M-13 — Selected

**Rationale:** Each milestone requires tests passing + human approval before next begins.

**Consequences:** Slower initial start; higher quality assurance.

- **Owner approval:** Approved by the project owner on 8 December 2026. No additional rationale was supplied; the rationale above remains the register's proposed rationale.
- **Status:** Approved
- **Approver:** Project owner
- **Date:** 8 December 2026
**Decision revision:** 1

---

## D-012 — Three background modes: Battery Saver / Nearby Availability / Active Communication

**Context:** Android background execution restrictions require explicit design.

**Alternatives considered:**
- Permanent background discovery — Rejected (battery drain, Android restrictions)
- User-selectable modes — Selected

**Rationale:** Balances functionality with battery and Android compliance.

**Consequences:** Users must choose mode; default is Battery Saver (no continuous discovery).

**Dependencies:** Depends on D-001

**Owner approval:** Approved by the project owner on 9 December 2026. No additional rationale was supplied; the rationale above remains the recorded rationale. Nearby Availability remains a later/optional mode and this approval does not authorize automatic discovery or select Android implementation details.
- **Status:** Approved
- **Approver:** Project owner
- **Date:** 9 December 2026
**Decision revision:** 1

---

## D-013 — Message states distinct: Queued / Transmitted / Delivered / Read

**Context:** Delivery guarantees must be honest; local write must not be reported as delivery.

**Alternatives considered:**
- Single "sent" state — not preferred; it can misrepresent local persistence as recipient delivery
- Four user-visible delivery states (Queued / Transmitted / Delivered / Read); an internal Created persistence state, if used, is not a user-visible delivery state

**Rationale:** Clear distinction between local persistence and actual recipient delivery. The user-visible delivery lifecycle has four states; Created is an internal persistence state only and is not counted as a fifth delivery state.

**Owner approval (8 December 2026):** The project owner approved four user-visible states (Queued, Transmitted, Delivered and Read); Created is internal only. No additional rationale was supplied; the rationale above remains the recorded rationale.

**Consequences:** UI must reflect correct state; more states to manage.

**Dependencies:** Depends on D-006

- **Status:** Approved
- **Approver:** Project owner
- **Date:** 8 December 2026
**Decision revision:** 1

---

## D-014 — Discovery privacy / rotating discovery identifiers (F-031, OD-17)

**Context:** Passive discovery must not broadcast stable LocalConnect IDs, device IDs, identity fingerprints or public identity keys (12-Threat-Model, discovery-correlation threat).

**Alternatives considered:**
- Rotating, expiring discovery identifiers with minimal public profile — Earlier privacy-preserving proposal and existing threat-model control.
- Stable identifier advertisement — Approved by Nadeem Abbas on 10 December 2026 for later discovery; first release remains manual/QR-only.
- No discovery (manual/QR only) — First-release scope (OD-12).

**Rationale:** First release uses manual/QR endpoint exchange with automatic discovery deferred. The owner's later-discovery direction conflicts with the existing rotating-ID privacy control. This conflict is not resolved by the approval itself; stable identifiers and automatic discovery must not be implemented until the owner clarifies the intended scope and independent privacy review accepts the design.

**Consequences:** Discovery data minimal; identity disclosure only during explicit invitation/verification.

**Dependencies:** Depends on D-002, D-004; relates to F-031, OD-17.

**Owner direction:** Nadeem Abbas approved stable discovery identifiers for later discovery on 10 December 2026. This does not change the first-release manual/QR-only discovery scope.
- **Status:** Owner-approved; privacy and abuse-control evidence pending
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2
**Clarification status:** Open — reconcile stable-ID direction with rotating/expiring-ID privacy requirements before any discovery implementation.

---

## D-015 — Revocation scope distinctness (block / relationship / device / identity) (F-016, OD-11)

**Context:** Revocation must not be encoded as one ambiguous "revoked identity" action; four distinct scopes are required.

**Alternatives considered:**
- Four distinct user-facing commands — Earlier OD-11A direction; owner later requested a single revocation action.
- One untyped action with implicit target/scope — Not safe to implement; scope cannot be inferred.
- One user flow requiring an explicit typed target (relationship/device/identity), with local block separate — Candidate interpretation, not yet confirmed.

**Rationale:** Each revocation scope has distinct local enforcement and remote propagation semantics; any protocol action must be typed and target-bound. The owner's phrase "single action" does not yet establish whether this means a unified UI flow or one protocol operation.

**Consequences:** No revocation implementation until target/scope semantics, ordering, signatures, propagation and offline behavior are clarified and reviewed. Local block, relationship revocation, device revocation and identity revocation must not be collapsed into ambiguous state.

**Dependencies:** Depends on D-002, D-004; relates to F-016, OD-11.

**Owner approval:** Nadeem Abbas approved a "single revocation action" on 10 December 2026, overriding the earlier OD-11A user-facing command structure. Scope/target semantics remain an open clarification and security-contract gate.
- **Status:** Owner-approved; lifecycle and security-contract evidence pending
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2
**Clarification status:** Open — determine whether "single action" denotes a unified user flow with an explicit typed target or a single protocol operation; no untyped/implicit target is allowed.

---

## D-016 — Database provider and encryption-at-rest scope (F-024)

**Context:** Local message and relationship persistence requires an encrypted database; provider and key hierarchy unselected.

**Alternatives considered:**
- SQLite with SQLCipher whole-file encryption — Candidate for v1 design (09-Database-and-Data-Lifecycle.md).
- Plaintext SQLite — Rejected (private key/message data at rest).
- Third-party encrypted store — Candidate pending license/CVE review under F-019.

**Rationale:** Coherent v1 design proposed; provider and final scope pending F-024 and owner approval. No implementation authorized.

**Consequences:** Database implementation blocked until F-001 selects a protocol, D-010/F-023 approve architecture, and F-024 is closed.

**Dependencies:** Depends on D-002, D-007, D-008, D-010; relates to F-024.

**Owner direction:** Nadeem Abbas approved SQLite with whole-database encryption on 10 December 2026.
- **Status:** Owner-approved; exact provider, key hierarchy and independent review pending
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-017 — Local-network permission and target SDK (F-018, OD-12)

**Context:** First-release manual/QR Wi-Fi/hotspot transport must work within Android local-network permission restrictions; target SDK not yet fixed.

**Alternatives considered:**
- Target API 36 with `NEARBY_WIFI_DEVICES` / location-permission model — Candidate.
- Target API 37+ with `ACCESS_LOCAL_NETWORK` — Candidate pending target-SDK decision.
- Declare local-network permission without target-SDK decision — Rejected (behavior differs by target SDK).

**Rationale:** Target-SDK decision must be recorded before implementation because it determines the applicable local-network permission and denial UX (07-Android-Permissions-Background-and-Battery.md).

**Consequences:** First-release transport behavior (F-018) remains open until target SDK and permission evidence are complete.

**Dependencies:** Depends on D-001, D-005; relates to F-018, OD-12.

**Status:** Proposed
**Approver:** Pending owner decision
**Date:** Pending
**Decision revision:** 1

---

## D-018 — Mutual approval outbox atomicity (F-015, OD-10)

**Context:** Device B's ACCEPTED trust state and signed CONFIRM_RECEIVED outbox record must persist atomically before transmission (OD-10A direction).

**Alternatives considered:**
- Atomic persist of ACCEPTED + signed CONFIRM_RECEIVED outbox in one durable transaction — Selected (OD-10A).
- Persist trust state only, send confirmation separately — Rejected (risk of lost acknowledgement / inconsistent state).

**Rationale:** Guarantees trust state and response outbox survive crashes atomically; retries are idempotent; pre-acceptance content is quarantined.

**Consequences:** Requires transaction support and outbox retention/acknowledgement conditions (specified in 04a-Mutual-Approval-State-Machine.md).

**Dependencies:** Depends on D-002, D-004; relates to F-015, OD-10.

**Owner approval:** Nadeem Abbas approved atomic ACCEPTED plus signed CONFIRM_RECEIVED outbox persistence on 10 December 2026.
- **Status:** Owner-approved; crash, retry and security-contract evidence pending
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-019 — Delivery state semantics

**Context:** Delivery guarantees must be honest; local write must not be reported as recipient delivery.

**Alternatives considered:**
- Four user-visible delivery states (Queued / Transmitted / Delivered / Read) with internal Created persistence state — Selected (D-013 Approved).
- Single "sent" state — Rejected (misrepresents persistence as delivery).

**Rationale:** Covered by Approved D-013; no separate decision needed.

**Consequences:** None beyond D-013.

**Dependencies:** Depends on D-006; covered by D-013.

**Status:** Excluded — covered by Approved D-013
**Approver:** N/A
**Date:** N/A
**Decision revision:** 1

---

## D-020 — Protocol-to-feature mapping (one-to-one vs group)

**Context:** Selected protocol under F-001 determines one-to-one establishment and (future) group messaging; no mapping is pre-selected.

**Alternatives considered:**
- Protocol-to-feature mapping decided after F-001/OD-1 — Selected.
- Pre-select Signal for one-to-one and MLS for groups — Rejected (candidates only, not approved).

**Rationale:** MLS and Signal remain candidates for Stage A evaluation; no protocol-to-feature commitment until F-001 decides and independent review completes.

**Consequences:** Group messaging (future release) and one-to-one establishment remain pending F-001.

**Dependencies:** Depends on D-009, D-001; relates to F-001, OD-1.

**Status:** Proposed
**Approver:** Pending owner decision at M-0 (pending F-001/OD-1)
**Date:** Pending
**Decision revision:** 1

---

## D-021 — Dependency/Toolchain Compatibility Decision

**Context:** Dependency/toolchain compatibility (Kotlin/Gradle/AGP, library licenses) must be verified before M-1 setup; D-021 incompatibility finding accepted but full decision pending.

**Alternatives considered:**
- Defer full toolchain/license decision until after F-001 and protocol/library selection — Selected.
- Select toolchain now — Rejected (depends on selected protocol under F-001).

**Rationale:** D-021 incompatibility finding is accepted; full D-021 decision, toolchain selection and dependency review remain pending (OD-19). No replacement toolchain approved.

**Consequences:** No Gradle/Kotlin/AGP adoption or dependency adoption until D-021/F-019 compatibility evidence is reviewed and approved.

**Dependencies:** Depends on D-021; relates to F-019, OD-19.

**Owner direction:** Nadeem Abbas authorized selection of a replacement toolchain on 10 December 2026.
- **Status:** Owner preference; exact replacement, compatibility, license and security evidence pending
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## D-022 — License and toolchain compatibility (D-021, F-019)

**Context:** Dependency/toolchain compatibility (Kotlin/Gradle/AGP, library licenses) must be verified before M-1 setup; D-021 incompatibility finding accepted but full decision pending.

**Alternatives considered:**
- Defer full toolchain/license decision until after F-001 and protocol/library selection — Selected.
- Select toolchain now — Rejected (depends on selected protocol under F-001).

**Rationale:** D-021 incompatibility finding is accepted; full D-021 decision, toolchain selection and dependency review remain pending (OD-19). No replacement toolchain approved.

**Consequences:** No Gradle/Kotlin/AGP adoption or dependency adoption until D-021/F-019 compatibility evidence is reviewed and approved.

**Dependencies:** Depends on D-021; relates to F-019, OD-19.

**Owner direction:** Nadeem Abbas authorized selection of a replacement toolchain on 10 December 2026.
- **Status:** Owner preference; exact replacement, compatibility, license and security evidence pending
- **Approver:** Nadeem Abbas
- **Date:** 10 December 2026
**Decision revision:** 2

---

## Decision approval process

1. Decision proposed in relevant document (00–12).
2. Recorded here with status "Proposed".
3. Security-sensitive decisions (D-002, D-007, D-008, D-009) require Security Engineer review + human approval.
4. Architecture decisions (D-001, D-005, D-010) require human approval (Rule 7).
5. Approved decisions move to "Approved" with approver name and date.
6. Rejected/superseded decisions keep history; never deleted.

## Register completeness

| Decision ID | Detailed entry present | Status | Security review needed |
|-------------|----------------------|--------|------------------------|
| D-001 | Yes | Approved | No |
| D-002 | Yes | Owner-approved; security evidence pending | Yes |
| D-003 | Yes | Owner-approved | No |
| D-004 | Yes | Owner-approved; security evidence pending | Yes |
| D-005 | Yes | Approved | No |
| D-006 | Yes | Approved | No |
| D-007 | Yes | Proposed | Yes |
| D-008 | Yes | Proposed | Yes |
| D-009 | Yes | Proposed | Yes |
| D-010 | Yes | Owner-approved; detailed contracts open | No |
| D-011 | Yes | Approved | No |
| D-012 | Yes | Approved | No |
| D-013 | Yes | Approved | No |
| D-014 | Yes | Owner-approved; clarification/privacy review pending | Yes |
| D-015 | Yes | Owner-approved; scope/lifecycle clarification pending | Yes |
| D-016 | Yes | Owner-approved direction; provider evidence pending | Yes |
| D-017 | Yes | Proposed | No |
| D-018 | Yes | Owner-approved; crash/retry evidence pending | Yes |
| D-019 | Yes | Excluded — covered by D-013 | No |
| D-020 | Yes | Proposed | No |
| D-021 | Yes (in dependency-register.md) | Proposed | No |
| D-022 | Yes | Proposed | No |

D-001 through D-022 have detailed entries or explicit exclusions as of this version. Owner approvals and preferences remain distinct from implementation readiness. D-014 and D-015 have approved high-level directions but unresolved scope/security clarifications; D-007/D-008 and D-016 provider details remain evidence-gated; D-009 is owner-selected subject to Stage A/B independent review; D-022 remains evidence-gated. D-019 is explicitly excluded as covered by Approved D-013. None of these states closes Gate A or M-0.

## Cross-register decision references

D-021 (dependency/toolchain compatibility) is defined in `dependency-register.md` as a dependency/toolchain decision, not an architecture or security decision. It is tracked there only (Status: Proposed) and is not duplicated in this register. Approval authority: human project owner; Security Engineer review is not required for D-021. Listing D-021 in A7 does not constitute approval — owner approval with rationale and date must be recorded before Gate A.

---

## D-023 — Programming Language: Kotlin 2.5.0

**Context:** Android application language selection.

**Alternatives considered:**
- Kotlin 2.5.0 — Selected (Google-recommended, modern features, 18-month support)
- Java 17/21 — Rejected (verbose, no new Android APIs, maintenance mode)

**Rationale:** Kotlin is Google's primary Android language since 2019. Kotlin 2.5.0 (Dec 2026) adds stable Wasm support and requires JDK 17+.

**Consequences:** 
- Requires Gradle 8.14–9.8.1, AGP 8.8.2–9.4.1, JDK 17+
- `kotlin-android` plugin deprecated in AGP 9+; use built-in Kotlin support
- KSP preferred over KAPT

**Dependencies:** Affects D-024 (build system), D-008 (key storage)

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved; provisional pending ADR formalization
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## D-024 — UI Framework: Jetpack Compose

**Context:** UI toolkit selection.

**Alternatives considered:**
- Jetpack Compose — Selected (Google "Compose First" strategy, declarative UI)
- XML/Views — Rejected (maintenance mode, no new features)

**Rationale:** Aligns with Google direction; ~50% less code; Live Preview/Live Edit; Material 3 built-in. Accept ~30-50% larger APK and +30-40% build time.

**Consequences:**
- Compose 1.13+ requires compileSdk 37.1
- Interop with Views via `ComposeView`/`AndroidView`
- All new AndroidX libraries target Compose

**Dependencies:** Affects D-024 (build), D-010 (architecture)

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved; provisional pending ADR formalization
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## D-025 — Build System: Gradle 9.8.1 + Kotlin DSL + Version Catalogs

**Context:** Build system and configuration format.

**Alternatives considered:**
- Gradle 9.8.1 + Kotlin DSL (`build.gradle.kts`) + Version Catalogs (`libs.versions.toml`) — Selected
- Groovy DSL (`build.gradle`) — Rejected (no type safety, deprecated in Google templates)

**Rationale:** Required for Kotlin 2.5.0 (Gradle 8.14+ minimum). Type-safe scripts, IDE autocomplete, centralized dependency versions.

**Consequences:**
- KSP adds 8-15s clean build; only enable when a library requires it
- Version catalogs standard for dependency management

**Dependencies:** Affects D-021, D-023

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved; provisional pending ADR formalization
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## D-026 — Cryptographic Protocol Direction: MLS (RFC 9420)

**Context:** End-to-end encryption protocol for messaging and groups.

**Alternatives considered:**
- Signal Protocol (libsignal) — Rejected (AGPLv3, viral copyleft incompatible with Apache 2.0)
- MLS (RFC 9420) — Selected as direction (Apache 2.0 / MIT, IETF standard, efficient group key management via TreeKEM)
- Noise Protocol Framework — Rejected for groups (no built-in group messaging)

**Rationale:** MLS is the only modern group protocol with permissive licensing. One-to-one session and identity model must be defined alongside MLS. Final implementation library (OpenMLS vs mls-rs) pending Android integration spike and security audit review.

**Consequences:**
- Signal's AGPLv3 blocks adoption
- OpenMLS (MIT) and mls-rs (Apache-2.0/MIT) both require JNI/Rust integration
- Independent security review required before implementation

**Dependencies:** Affects D-007, D-008, D-009, D-016, F-001

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved direction; implementation library pending spike + review
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## D-027 — Database: Room + SQLCipher Community Edition 4.21.0

**Context:** Local encrypted persistence.

**Alternatives considered:**
- Room 2.6.1/3.x + SQLCipher 4.21.0 Community — Selected (Google ORM, AES-256, Keystore integration)
- AndroidX Security (EncryptedSharedPreferences/MasterKey) — Rejected (deprecated, not for full DB)
- Realm / ObjectBox — Rejected (proprietary licensing)

**Rationale:** Room provides compile-time verified queries; SQLCipher is drop-in SQLite replacement with AES-256. Key management via Android Keystore (AES-256-GCM, non-exportable, hardware-backed where available). WAL mode for performance.

**Consequences:**
- Native `.so` libraries add ~2-3MB APK
- Must verify Room 3.x + SQLCipher 4.21.0 integration
- Keystore-wrapped raw key pattern required (skip PBKDF2 for fast open)

**Dependencies:** Affects D-008, D-016, F-024

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved; provisional pending integration verification
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## D-028 — Dependency Injection: Manual Initially

**Context:** DI framework selection.

**Alternatives considered:**
- Manual DI — Selected for initial foundation (zero overhead, zero dependencies)
- Hilt 2.60+ (KSP) — Deferred (compile-time safety, but +8-15s build, +200-400KB APK)
- Koin 4.2+ — Deferred (runtime crashes if missing deps, KMP support not needed yet)

**Rationale:** Avoid framework complexity in initial skeleton. Adopt Hilt when >30 bindings, need `@HiltViewModel`/WorkManager/Navigation integration.

**Consequences:**
- Zero build overhead, zero runtime overhead
- Explicit wiring, full control
- Boilerplate grows with app size

**Dependencies:** Affects D-024, D-010

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved; provisional pending ADR formalization
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## D-029 — Network Discovery: NSD/mDNS Primary (System Picker)

**Context:** Device discovery on local network.

**Alternatives considered:**
- NSD/mDNS (NsdManager) with system picker — Selected (standard DNS-SD, avoids broad permission)
- Wi-Fi Direct — Deferred (no-AP fallback, not required for first release)
- BLE Advertising — Deferred (proximity trigger only)
- UDP Broadcast — Rejected (unreliable, blocked by APs)

**Rationale:** First release targets same-LAN devices. NSD system picker (API 34+) avoids `ACCESS_LOCAL_NETWORK` permission required at targetSdk 37+.

**Consequences:**
- Multicast may be filtered by Wi-Fi AP client isolation
- Requires `CHANGE_WIFI_MULTICAST_STATE` + `MulticastLock` (pre-Android 13)
- Stop discovery when UI hidden to save battery

**Dependencies:** Affects D-005, D-018, F-018, F-031

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved; provisional pending ADR formalization
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## D-030 — Transport: TCP + TLS 1.3 Only (Initial Release)

**Context:** Network transport protocol.

**Alternatives considered:**
- TCP + TLS 1.3 — Selected (universal, kernel-optimized, lower CPU)
- QUIC — Deferred (3-5x standby battery claim needs measurement; LAN-only design doesn't justify complexity)

**Rationale:** LAN-only initial design doesn't require connection migration. TCP + TLS 1.3 is universal, mature, and CPU-efficient. QUIC reserved for future multi-network handoff scenarios.

**Consequences:**
- No 0-RTT resumption initially
- No connection migration on IP change
- Head-of-line blocking (mitigate with application-level framing)

**Dependencies:** Affects D-005, F-006, F-009

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved; provisional pending ADR formalization
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## D-031 — Background Execution: WorkManager + Foreground Services Split

**Context:** Background work strategy.

**Alternatives considered:**
- WorkManager (deferrable) + Foreground Services (active) — Selected (Google-recommended split)
- Foreground Services only — Rejected (severe restrictions, quotas, user-stoppable)
- WorkManager only — Rejected (not immediate enough for calls/P2P keepalive)

**Rationale:** Match mechanism to urgency. WorkManager for retry/sync/maintenance; Foreground Services for user-visible active communication.

**Consequences:**
- API 34+: FG service types mandatory
- API 35+: `dataSync`/`mediaProcessing` capped 6hrs/24hr
- API 36+: Job runtime quotas; user-initiated data transfer jobs exempt

**Dependencies:** Affects D-012, F-020

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved; provisional pending ADR formalization
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## D-032 — SDK Versions: minSdk 29, targetSdk 36, compileSdk 37

**Context:** Android API level targets.

**Alternatives considered:**
- minSdk 29, targetSdk 36, compileSdk 37 — Selected
- Higher minSdk — Rejected (reduces device coverage)
- targetSdk 37 — Rejected (triggers mandatory `ACCESS_LOCAL_NETWORK` permission)

**Rationale:** 
- minSdk 29 = Android 10 (99%+ devices, modern API baseline)
- targetSdk 36 = Android 16 (Google Play required from Aug 31, 2026)
- compileSdk 37 = Android 17 (access latest APIs, Compose BOM 2026.11+ requires it)
- Must design for API 37 `ACCESS_LOCAL_NETWORK` migration

**Consequences:**
- Target SDK 36 avoids API 37 local-network permission mandate
- compileSdk 37 (integer, not 37.1) — minor levels only in compileSdk
- AGP 9.1.1+ minimum for compileSdk 37; AGP 9.5.3 recommended

**Dependencies:** Affects D-017, D-018, F-018

**Owner approval:** Approved by Nadeem Abbas on 13 December 2026.
- **Status:** Owner-approved; provisional pending ADR formalization
- **Approver:** Nadeem Abbas
- **Date:** 13 December 2026
**Decision revision:** 1

---

## Updated Register Completeness

| Decision ID | Detailed entry present | Status | Security review needed |
|-------------|----------------------|--------|------------------------|
| D-001 through D-022 | Yes | As previously recorded | As previously recorded |
| D-023 | Yes | Owner-approved; provisional | No |
| D-024 | Yes | Owner-approved; provisional | No |
| D-025 | Yes | Owner-approved; provisional | No |
| D-026 | Yes | Owner-approved direction; library pending | **Yes** (crypto protocol) |
| D-027 | Yes | Owner-approved; integration pending | **Yes** (key management) |
| D-028 | Yes | Owner-approved; provisional | No |
| D-029 | Yes | Owner-approved; provisional | No |
| D-030 | Yes | Owner-approved; provisional | No |
| D-031 | Yes | Owner-approved; provisional | No |
| D-032 | Yes | Owner-approved; provisional | No |

**Note:** All D-023 through D-032 are PROVISIONAL — pending ADR formalization and M-1 authorization. Owner approval records the technology direction; implementation requires separate explicit M-1 authorization per AGENTS.md Rule 7.