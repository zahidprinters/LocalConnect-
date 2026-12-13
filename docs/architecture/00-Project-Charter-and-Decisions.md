# 00-Project-Charter-and-Decisions

LocalConnect — Project Charter and Decision Register

## Project charter

**Project:** LocalConnect  
**Purpose:** Android peer-to-peer communication platform without a mandatory central messaging server  
**Core principles:**
1. No mandatory central messaging server — direct device-to-device communication wherever possible
2. Mutual user approval before establishing trusted connections
3. End-to-end encryption
4. Modular, independently maintainable features
5. Local storage and user-controlled data
6. No mandatory registration with a cloud service
7. Future expansion without disrupting existing functionality

**Status:** Planning and architecture — Coding NOT yet authorized  
**Authorized implementation start:** Not yet granted  
**Repo:** https://github.com/zahidprinters/LocalConnect-

## Decision register

Every architectural, security, and product decision is recorded here with context, alternatives, rationale, and approval status.

| ID | Decision | Status | Date | Approver | Related document |
|----|----------|--------|------|----------|------------------|
| D-001 | Local-first P2P; optional internet, never required for local operation | Approved | 8 December 2026 | Project owner | 01, 03 |
| D-002 | Cryptographic LocalConnect ID as real identity; username is alias only | Approved | 10 December 2026 | Nadeem Abbas | 04 |
| D-003 | Phone number optional, never required for local communication | Approved | 10 December 2026 | Nadeem Abbas | 04 |
| D-004 | Mutual approval required; discovery never grants communication | Approved | 10 December 2026 | Nadeem Abbas | 04 |
| D-005 | Local Wi-Fi/hotspot transport; user-mediated QR/manual endpoint exchange in first release; automatic discovery deferred; Bluetooth/internet later | Approved | 8 December 2026 | Project owner | 03 |
| D-006 | Local-first store-and-forward at sender; no relay peers in first release | Approved | 8 December 2026 | Project owner | 05 |
| D-007 | Cryptographic primitive profile; Ed25519/X25519/XChaCha20-Poly1305 are owner preferences only | Owner preference; evidence pending | 10 December 2026 | Nadeem Abbas | 04 |
| D-008 | Protected key storage and provider profile; app-generated software keys are preferred | Owner preference; evidence pending | 10 December 2026 | Nadeem Abbas | 04 |
| D-009 | Established messaging protocol selection; owner selected Signal, subject to independent Stage A and Stage B review | Owner-selected; evidence pending | 10 December 2026 | Nadeem Abbas | 04, 06 |
| D-010 | Clean Architecture + modular MVVM; Gradle feature modules | Approved | 10 December 2026 | Nadeem Abbas | 02 |
| D-011 | Milestone-based roadmap with explicit approval gates | Approved | 8 December 2026 | Project owner | 11 |
| D-012 | Three background modes: Battery Saver / Nearby Availability / Active Communication | Approved | Project owner | 9 Dec 2026 | 07 |
| D-013 | Message states distinct: Queued / Transmitted / Delivered / Read | Approved | 8 December 2026 | Project owner | 05 |
| D-014 | Stable identifiers for later discovery; conflicts with rotating-ID privacy requirements | Approved; interpretation and privacy review pending | 10 December 2026 | Nadeem Abbas | 03, 07, 12 |
| D-015 | Revocation: owner direction says “single action”; target/scope semantics need clarification | Approved; lifecycle evidence pending | 10 December 2026 | Nadeem Abbas | 04a |
| D-016 | SQLite whole-database encryption | Approved; exact provider evidence pending | 10 December 2026 | Nadeem Abbas | 09 |
| D-017 | Android target SDK and local-network permission profile | Proposed | — | — | 07 |
| D-018 | Mutual approval outbox atomicity | Approved; crash-contract evidence pending | 10 December 2026 | Nadeem Abbas | 04a |
| D-019 | Delivery state semantics; covered by D-013 | Excluded | — | — | 05 |
| D-020 | Protocol-to-feature mapping | Deferred until F-001 and review | 10 December 2026 | Nadeem Abbas | 04, 06 |
| D-021 | Kotlin/Gradle/AGP incompatibility finding | Accepted finding; replacement pending | 10 December 2026 | Nadeem Abbas | 11 |
| D-022 | License and toolchain compatibility | Owner preference; evidence pending | 10 December 2026 | Nadeem Abbas | 11 |

## Decision process

1. Propose decision in relevant document (01–12).
2. Record in this register with status "Proposed".
3. Security-sensitive decisions require Security Engineer review + human approval.
4. Architecture changes require human approval (AGENTS.md Rule 7).
5. Approved decisions move to status "Approved" with approver and date.
6. Rejected or superseded decisions keep history; do not delete.

## Approval authority

- **Human project owner:** Final authority on all decisions.
- **Architect:** Proposes architecture decisions.
- **Security Engineer:** Reviews security-sensitive decisions (encryption, identity, trust, key management).
- **No implementation** before a decision is approved and the implementation plan is authorized (Rule 1).

## Decision approval status for M-0

**Owner decisions recorded on 10 December 2026:** Nadeem Abbas approved D-002, D-003, D-004, D-010, D-014, D-015, D-016, D-018 and first-release backup/restore scope. Nadeem Abbas selected Signal as a preference, and indicated Ed25519/X25519/XChaCha20-Poly1305, app-generated software keys and replacement-toolchain preferences. These protocol, key and dependency preferences require neutral review and compatibility evidence and are not implementation approvals. Earlier owner approvals from 8–9 December remain recorded for D-001, D-005, D-006, D-011, D-012 and D-013. Individual approvals do not close Gate A or M-0.

**Decisions pending evidence:**
- D-007: Ed25519/X25519/XChaCha20-Poly1305 are preferences only; no primitive profile is implementation-approved.
- D-008: App-generated software keys are preferred; key roles, wrapping and provider integration remain unapproved.
- D-009: Signal is owner-selected as a preference subject to neutral Stage A evaluation and Stage B independent integration review.
- D-016: SQLite whole-database encryption is approved in principle; exact SQLCipher edition, release, key hierarchy and ABI evidence remain required.
- D-014: Stable discovery-ID direction conflicts with rotating/expiring-ID privacy requirements; automatic discovery and stable IDs remain blocked pending owner clarification and independent privacy review.
- D-015: Clarify whether “single action” means one user flow dispatching a typed, explicit target scope, or one protocol operation; preserve distinct local block, relationship, device and identity effects until resolved.
- D-021/D-022: Replacement-toolchain authority exists, but no compatible tested matrix or dependency approval exists.

## Dependency baseline

The dependency register (`dependency-register.md`) lists candidate versions. Before M-1 implementation, the following must be verified as a coherent, tested compatibility baseline:
- Kotlin and UI, DI, and async dependency versions
- Gradle and Android Gradle Plugin versions
- Database and encryption provider versions
- All license compatibility checks

**Serialization status:** The legacy draft in `03a-Wire-Protocol.md` contains encoding proposals, but no canonical wire encoding is selected. Kotlinx Serialization and Moshi are candidates for non-wire use cases only unless and until the selected protocol defines a compatible role. Do not encode protocol frames until F-001 and the wire contract are approved.

No major dependency is approved solely because it appears in the register.

## Build and quality gates (before coding)

Automated checks to be defined before M-1:
- Documentation link and reference validation
- Requirement-to-test completeness (traceability matrix coverage)
- Dependency version and license validation
- Module dependency rule enforcement (no cross-module database access)
- Code formatting and static analysis
- Security-sensitive code review requirement

## M-0 exit criteria

M-0 is complete only when:
1. All applicable decisions in D-001 onward are reviewed and approved, rejected, deferred or explicitly risk-accepted with rationale and evidence; ambiguous owner directions are not treated as implementation contracts.
2. Security architecture review is completed by a qualified Security Engineer, covering documents 02, 03, 03a, 04, 04a, 09, and 12.
3. All findings whose blocking milestone is M-0 are resolved or rejected with documented rationale; M-1 readiness findings remain tracked for their applicable implementation gate. Consolidated tracking IDs are not counted as separate blockers.
4. Cryptographic implementation selection and key lifecycle are documented and reviewed.
5. Human project owner records M-0 design closure. M-1 implementation authorization is a separate explicit approval that follows Gate A.

Only after M-0 exit criteria are met and the owner separately authorizes M-1 may coding begin.
