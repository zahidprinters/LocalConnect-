# M-0 Closure Remediation Plan

**Consolidated plan for resolving all audit findings before M-0 closure.**

**Repository:** https://github.com/zahidprinters/LocalConnect-  
**Original audit baseline commit:** `c6ef98dca68d71c00bb2477b79147790834e9fe6` on `main` (5 December 2026); retained as the historical starting point for the consolidated findings.
**Follow-up audit snapshot:** remote `main` HEAD was `e94f9fe7b6f4b1ec00c311c91cac20bd11c1257c` at the start of the 5 December 2026 pre-coding review. This is a later repository snapshot, not a replacement for the original finding-origin baseline.
**10 December 2026 re-audit state:** the local feature branch `feature/complete-plan-remediation` HEAD is `3ea389ab1bd8f45e20c42c5624863b4580ac5fdd` (3ea389a); `origin/main` is independently synchronized at `cbe197cf8923bee80b0a5b6cebb18ca517a6318a` (cbe197c). The local branch has 13 commits ahead of the merge base and a clean worktree. Historical audit baselines (superseded): `fca9861ecaa46ec2ea93e5c4f307e00598693243`, `b5b16b4c98915bb0c6bbc0119da992d5ebd907b2`, `35d229475696a5adcf43b97aed325c8b602d7c68`, `38804700ea5158631d3f6eb437bf7a774b4a24ea`, `32a9a17d81df8cbaf2d88af1836da82145d8bc86`, `dc3bbd9`, `bcfe9d9`, `3e54eaf`, `2d1e6f1`, `45cb2ec`, `f49e568`, `c6ef98dca68d71c00bb2477b79147790834e9fe6`, and `e94f9fe7b6f4b1ec00c311c91cac20bd11c1257c`.
**Working tree state:** Documentation-only, no application code  
**M-0 status:** OPEN — coding NOT authorized  
**Canonical findings register:** This document (`M-0-CLOSURE-PLAN.md`)  
**Archived findings register:** `findings-register.md` (superseded)

**Audit update:** The 5 December 2026 follow-up audit reviewed remote `main` HEAD `e94f9fe7b6f4b1ec00c311c91cac20bd11c1257c` and identified further gaps. See `M0-REMEDIATION-STATUS.md` for the authoritative remediation constraints and entry gates. This register is not evidence that findings are accepted. M-0 remains OPEN and coding remains unauthorized.

**Re-audit correction:** commit `e54a9b9` was recorded on `origin/feature/complete-plan-remediation` with a false closure message; local commit `937cca7` explicitly reverted that closure change. The reverted approval text is not accepted, is not evidence, and does not alter D-001–D-022 statuses or M-0/M-1 gates.

**10 December 2026 owner record:** Nadeem Abbas approved D-002, D-003, D-004, D-010, D-014, D-015, D-016, D-018 and first-release backup/restore scope. D-014's stable-ID direction conflicts with rotating-ID privacy controls; D-015's “single action” needs typed-target semantics clarified. Neither direction is an implementation contract. Signal, Ed25519/X25519/XChaCha20-Poly1305, app-generated software keys and replacement-toolchain preferences remain evidence-gated; none is Gate-A approved without independent review and compatibility evidence.

---

## 1. Purpose

This document is the canonical register for M-0 design blockers and M-1 implementation-readiness work. M-0 design acceptance and M-1 implementation acceptance are separate gates; a test that requires application code cannot be a precondition for authorizing that code.

The current documentation remediation record is [M0-01.26-POST-U01-CONSISTENCY-REMEDIATION.md](M0-01.26-POST-U01-CONSISTENCY-REMEDIATION.md). The earlier M0-01.25 audit plan is historical and does not add findings, close findings, approve decisions or authorize implementation.

**No application code, Gradle modules, or implementation work may begin until Gate A is satisfied and the human project owner grants explicit M-1 implementation authorization. M-1 readiness items remain tracked and must be satisfied before the affected implementation work begins.**

---

## 2. Findings Register (F-001 to F-031)

### Phase 1: Critical Cryptographic and Protocol Findings (Must resolve before M-0)

| ID | Severity | Blocking Milestone | File | Current Problem | Required Correction | Acceptance Criteria | Status |
|----|----------|-------------------|------|----------------|---------------------|---------------------|--------|
| F-001 | Critical | M-0 | `04-Identity-Trust-and-Security-Protocol.md`, `03a-Wire-Protocol.md`, `dependency-register.md`, `F-001-Cryptographic-Protocol-Decision.md` | Protocol is not selected; current custom X3DH/Double-Ratchet-derived design is unreviewed and not implementation-ready | Compare protocol options using verified upstream evidence; obtain owner decision; document the selected protocol/integration boundary and remove incompatible normative custom assumptions. | Protocol decision recorded and owner-approved; compatibility/licensing evidence recorded; qualified independent cryptographic review completed in writing; affected specs reconciled. Scheduling a review alone is insufficient. | Open |
| F-002 | Critical | M-0 Gate A (disposition); Class B (implementation only after reviewed protocol selection) | `04-Identity-Trust-and-Security-Protocol.md` | Placeholder key lengths and test vectors belong to the retired custom construction | At Gate A, record an independent, reviewed disposition that the legacy construction is retired and its vectors are non-normative; remove or archive all implementation assumptions | One written disposition identifies F-002 as retired or otherwise resolved; no placeholder vectors remain normative; affected protocol-specific vectors come from the selected implementation | Open |
| F-003 | Critical | M-0 Gate A (disposition); Class B (implementation only after reviewed protocol selection) | `04-Identity-Trust-and-Security-Protocol.md` | Directional chain-key text belongs to the retired custom construction | Record the reviewed retirement disposition; do not attempt to repair this construction piecemeal | Selected protocol's actual directional-state behavior is specified and reviewed, or the legacy text is explicitly retired; no custom chain-key design remains normative | Open |
| F-004 | Critical | M-0 Gate A (disposition); Class B (implementation only after reviewed protocol selection) | `04-Identity-Trust-and-Security-Protocol.md` | The EK_B_public transcript defect belongs to the retired custom handshake | Record the reviewed retirement disposition and remove EK_B_public assumptions from normative documents | Legacy handshake defect is explicitly retired or replaced by the selected protocol's actual transcript; no missing field remains normative | Open |
| F-005 | Critical | M-0 Gate A (disposition); Class B (implementation only after reviewed protocol selection) | `04-Identity-Trust-and-Security-Protocol.md` | The custom ratchet procedure is incomplete and must not be repaired independently | Retire the legacy ratchet; select and integrate only an established, independently reviewed protocol | Reviewed disposition and selected protocol-specific state, counter, replay, exhaustion and persistence contracts are complete | Open |
| F-006 | Critical | M-0 | `03a-Wire-Protocol.md` | Frame authentication rules still depend on legacy custom X3DH/ratchet assumptions | After protocol selection, define exactly one authentication rule per phase and transport using the selected implementation's verified primitives | Canonical frame table and malformed-input policy are protocol-specific and independently reviewed; T-38 uses the approved contract | Open |
| F-007 | Critical | M-0 | `03a-Wire-Protocol.md` | Legacy SESSION_INIT placement and key derivation assumptions are incomplete | Remove legacy SESSION_INIT assumptions; replace the control flow with the selected protocol's normative establishment and encoding | Selected protocol establishment flow is complete and independently reviewed; T-26 uses approved vectors, while T-35 remains a retired duplicate | Open |
| F-008 | Critical | M-0 | `04-Identity-Trust-and-Security-Protocol.md` | Identity key generation says Ed25519/X25519 generated in Android Keystore, but security model says ISK/IDK are software-generated and exportable; Android Keystore private keys are non-exportable | Distinguish software-generated identity keys from device-bound non-exportable keys; specify protected wrapping and export only through an owner-approved recovery flow. Do not select a crypto library before F-001. [Provisional: key-generation algorithm, wrapping format, recovery flow, and API-compatibility remain pending F-001 protocol selection and independent review.] | Key-lifecycle design is internally consistent and independently reviewed; implementation tests and skill consistency are tracked for their applicable M-1 gate. | Open |
| F-009 | Critical | M-0 | `03-Network-and-Transport-Architecture.md` | TLS certificate profile and key-usage constraints are not fully verified across supported Android/API profiles | After identity/TLS design review, define certificate constraints, SAN, key usage, signature algorithm, provider, key possession and API-level behavior; do not assign `keyAgreement` to an Ed25519 signing key. | One internally consistent, standards-verified certificate profile and review evidence; T-39 plan matches it. | Open |
| F-010 | Critical | M-0 Gate A (document no current guarantee); Class B (decide/verify mechanism before any recovery/restore feature) | `09-Database-and-Data-Lifecycle.md`, `08-Testing-and-Release-Acceptance.md` | No supported independent monotonic counter is selected; backup/database generation metadata cannot establish rollback resistance by itself; earlier test wording assumed unsupported rollback detection | Owner direction recorded 8 December 2026: defer mechanism selection until the recovery/restore feature is planned. Until a real, independently maintained mechanism is selected and reviewed, claim no anti-rollback protection. Define same-device/new-device and interrupted-restore guarantees without overclaiming. | Current specifications and T-33/T-41 state only demonstrated guarantees; before a future recovery feature, the mechanism is verified or anti-rollback remains unsupported; no fictional Keystore counter or full-backup guarantee | Open — decision deferred until recovery feature |
| F-011 | Critical | M-0 Gate A (owner disposition of recovery promise); Class B (detailed design/implementation before implementation) | `01-Requirements-and-Product-Specification.md`, `09-Database-and-Data-Lifecycle.md`, `08-Testing-and-Release-Acceptance.md` | R-22 requires an exact readable-history and backup/restore promise; no reviewed mechanism exists | Nadeem Abbas approved first-release backup/restore scope on 10 December 2026. Archive contents, identity/history separation, key lifecycle, UX and mechanism remain deferred for independent review and detailed owner approval. | Gate A records the approved scope without promising a mechanism; before implementation, owner-approved requirements, reviewed key hierarchy and matching T-22/T-40/T-41b plans exist | Open — owner scope approved; detailed R-22 design pending |
| F-012 | Critical | M-0 Gate A (record owner scope disposition); Class B (detailed design/implementation before implementation) | `09-Database-and-Data-Lifecycle.md`, `04-Identity-Trust-and-Security-Protocol.md` | Recovery password, protected DEK-copy format, KDF parameters/version, salt/nonce/AAD, enrollment and recovery UX are unspecified; fallback paths conflict | Nadeem Abbas approved first-release backup/restore scope on 10 December 2026. Defer archive/wrapper format, key lifecycle, UX and failure semantics to independent review and implementation-gate approval. | Scope is explicit; before implementation, key hierarchy and archive format are reviewed, failure paths are testable, and no undefined device-secret fallback remains | Open — owner scope approved; detailed design pending |

### Phase 2: Protocol and Network Findings (Must resolve before M-0)

| ID | Severity | Blocking Milestone | File | Current Problem | Required Correction | Acceptance Criteria | Status |
|----|----------|-------------------|------|----------------|---------------------|---------------------|--------|
| F-013 | Critical | M-0 | `03a-Wire-Protocol.md` | Wire payload semantics are incomplete/inconsistent: stable HELLO identity; message/control ID rules; conversation/reply/ACK context; counter overflow; cleartext attachment metadata; BLE fragmentation; replay/resource bounds; revocation target | After F-001 protocol selection, define every control/data message's unique ID and context, attachment confidentiality decision, bounded fragmentation/reassembly and replay/resource policy, counter width/exhaustion, and typed revocation target. Keep stable identity out of passive discovery. | Complete, bounded, internally consistent wire schema and threat disclosure; test plans updated; independent protocol review completed. | Open |
| F-014 | Critical | M-0 | `03a-Wire-Protocol.md` | SESSION_INIT signature preimage and canonical field encoding are incomplete (phase assignment and encryption-key derivation are tracked under F-007) | Define canonical byte encoding, field lengths/order, domain separation, signature preimage, and authenticated transcript binding after protocol selection. | Wire-format specification is unambiguous and independently reviewable; protocol-specific vectors are supplied after F-001. | Open |
| F-015 | Critical | M-0 | `04a-Mutual-Approval-State-Machine.md`, `08-Testing-and-Release-Acceptance.md` | Local commit semantics are defined, but durable outbox atomicity, crash recovery, cached response retention, pre-acceptance quarantine limits and failure points remain incomplete | Atomically persist B's ACCEPTED state with its signed CONFIRM_RECEIVED outbox record; specify retry/retention, restart, quarantine confidentiality, bounds and overflow; update crash tests. | Design defines exactly-once logical state/idempotent retransmission and bounded buffering; crash-test plan covers transaction/send boundaries; no content is processed before A commits. | Open |
| F-016 | Critical | M-0 | `04a-Mutual-Approval-State-Machine.md`, `03a-Wire-Protocol.md` | Local blocking, relationship revocation, device revocation and identity revocation are not distinct operations; queued traffic, existing sessions, replay and re-establishment behavior are incomplete | Define target type/identifier, issuer and signature context for each operation; define immediate local enforcement, offline propagation, treatment of queued/in-flight messages, replay handling, existing-session termination and new-session rejection. | State machine and wire contract distinguish all revocation scopes and define local/remote timing; tests cover offline, duplicate, queued and reconnect cases. | Open |
| F-017 | Critical | M-0 | `03-Network-and-Transport-Architecture.md` | Duplicate tracking reference for the certificate-profile issue in F-009; no independent acceptance criterion | Consolidated into F-009. Retain F-017 only as a historical cross-reference; do not track or count it as a separate unresolved requirement. | F-009 carries the sole acceptance evidence for this certificate-profile issue. | Consolidated into F-009 |
| F-018 | Critical | Class B before first-release local Wi-Fi/hotspot transport and permission implementation; automatic discovery is deferred | `01-Requirements-and-Product-Specification.md`, `07-Android-Permissions-Background-and-Battery.md` | Android 17 local-network enforcement is conflated with compile SDK/API runtime; restriction is target-SDK gated. Owner selected manual/QR connection setup but retained local-network transport. | Distinguish minimum/target/compile SDK. Verify Android 17 local-network behavior for the selected target and connection APIs; do not assume manual QR endpoint exchange bypasses local-network access rules. Keep automatic NSD/mDNS discovery deferred unless separately approved. | Official platform behavior is cited; requirements, permission UX, README and test matrix match manual/QR setup plus local Wi-Fi/hotspot transport; denial/failure behavior is specified before M-3. | Open — scope direction recorded; platform/permission evidence pending |

### Phase 3: Testing, Dependencies, and Documentation (Must resolve before M-1)

| ID | Severity | Blocking Milestone | File | Current Problem | Required Correction | Acceptance Criteria | Status |
|----|----------|-------------------|------|----------------|---------------------|---------------------|--------|
| F-019 | High | M-1 | `dependency-register.md` | 23 dependencies, 0 approved; official Kotlin KGP 2.5.0 table lists fully supported Gradle 8.14–9.8.1 / AGP 8.8.2–9.4.1, so registered Gradle 8.5 / AGP 8.2.0 are incompatible; versions unverified | Verify every dependency version for 2026 compatibility; record license, maintenance, CVEs, Android compatibility; produce tested compatibility matrix | dependency-register.md complete with Approved/Rejected status for every entry | Open |
| F-020 | High | M-1 | `08-Testing-and-Release-Acceptance.md` | Test procedures are not yet executable implementation plans; some are protocol-dependent or require refinements such as crash points and measurable deletion claims | Before the relevant M-1 feature starts, give each test an owner, fixtures, device/API matrix, network conditions, reproducible steps and evidence format. Reconcile/defer tests invalidated by the final protocol or security design. | Plans are execution-ready; protocols/features selected by Gate A are reflected; executable results are recorded during the implementing milestone, not required to authorize that milestone. | Open |
| F-021 | High | M-0 | `05-Messaging-and-Offline-Delivery.md`, `03a-Wire-Protocol.md` | Application message IDs are described as per-sender/per-conversation, but control-message IDs and reply/ACK sender context remain incompletely specified; older finding text incorrectly treats the application-ID scope itself as undecided | Preserve the application-ID scope only if both specs agree; separately define pre-session/control ID scope, original sender context, reply context and ACK replay/idempotency rules in the selected canonical wire format | All application and control message ID scopes are explicit, collision-safe and consistent; ACK/reply references resolve to one originating message; traceability updated | Open |
| F-022 | High | M-0 Gate A (four-state terminology decision); Class B (verification before delivery-state implementation) | `05-Messaging-and-Offline-Delivery.md`, `skills/secure-messaging/SKILL.md`, `skills/offline-first-engineering/SKILL.md`, `decision-register.md` | Owner approved D-013 on 8 December 2026: four user-visible states Queued/Transmitted/Delivered/Read; Created internal only. Repository-wide scan found consistent terminology in current normative docs and skills; "Sent" appears only in the superseded historical master plan. | Keep four user-visible states; Created, if used, is internal and not user-visible. Preserve historical/non-normative status of the legacy master plan. | D-013 owner approval recorded; repository-wide terminology scan and cross-reference review passed 8 December 2026. | Accepted |
| F-023 | High | M-0 design / M-1 implementation | `02-System-Architecture.md`, `PROJECT-MAP.md`, `03-Network-and-Transport-Architecture.md` | D-010 architecture style is approved and `02-System-Architecture.md` is the selected source map; dependency directions, authenticated-channel boundary, public contracts, cancellation, errors and backpressure still need evidence/acceptance | Complete the selected module map and dependency graph; define the security boundary so application-facing callers cannot send over an unauthenticated channel; specify implementation APIs, lifecycle/error/backpressure contracts before affected M-1 work. | Gate A records the accepted architecture boundary and remaining contracts; M-1 contracts are sufficiently specified before modules are created; build validation belongs after authorization. | Open |
| F-024 | High | M-1 | `09-Database-and-Data-Lifecycle.md` | Database schema missing: no version 1 schema, entity definitions, keys, indices or migration policy; message-history encryption and recovery are underspecified | Define schema version 1, entity ownership, keys, indices, migration policy, encryption boundaries and recovery behavior after provider and R-22 decisions; do not assume a database engine or session-state schema | Provider-neutral schema contract approved; implementation-specific entities/migrations defined only after provider approval; migration tests pass during the authorized milestone | Open |
| F-025 | High | M-1 | `traceability-matrix.md`, `08-Testing-and-Release-Acceptance.md` | Traceability does not consistently link each requirement/test to implementation ownership and reproducible evidence | Keep F-020 for executable test-plan detail; use this finding only for requirement-to-test-to-evidence traceability and evidence retention. | Each applicable requirement maps to a valid test ID and each execution result has a reproducible evidence reference; no duplicate test-plan criterion. | Open |

### Phase 3: Documentation and Project Hygiene (Must resolve before M-1)

| ID | Severity | Blocking Milestone | File | Current Problem | Required Correction | Acceptance Criteria | Status |
|----|----------|-------------------|------|----------------|---------------------|---------------------|--------|
| F-026 | Medium | M-1 | `skills/project-planner/SKILL.md` and all skills | Historical audit reported an invalid connection-workflow rule reference; current project-planner rule reference is Rule 1, and a 31-skill scan found no current Rule 5 connection-workflow reference | Preserve valid rule references and retain repository-wide rule-number verification evidence; the archived register records the earlier state only | All 31 skill files are checked against current AGENTS.md rules; owner records acceptance of scan evidence | Open — verification evidence/owner acceptance pending |
| F-027 | Medium | M-1 | `skills/performance-optimization/SKILL.md` and all skills | Historical audit reported Rule 17; current guidance cites Rule 2, and the 31-skill scan found no current Rule 17 reference | Preserve valid rule references; archived register records the earlier state only | All 31 skill files are checked against AGENTS.md; owner acceptance of scan evidence recorded | Open — verification evidence/owner acceptance pending |
| F-028 | Medium | M-1 | `skills/identity-management/SKILL.md` | Key-provider/role wording implied Android Keystore was selected; identity/device key roles, exportability, recovery and provider remain unresolved | Keep the skill provider-neutral until F-001/F-008 and the owner-approved key lifecycle are complete | Skill agrees with the approved identity/key lifecycle; no specific provider or exportability model is presumed | Open |
| F-029 | Medium | M-1 | `skills/secure-messaging/SKILL.md`, `skills/offline-first-engineering/SKILL.md` | Historical audit reported "Sent" terminology; current normative specs and skills use Queued/Transmitted/Delivered/Read. The superseded master plan retains "Sent" only as historical text. | Preserve four user-visible states; distinguish internal Created; retain historical/non-normative label on the master plan. | Repository-wide scan on 8 December 2026 confirmed current normative specs and skills use the owner-approved terms; no conflicting active state label found. | Accepted |
| F-030 | Medium | M-0 | `DOCUMENTATION-MAP.md`, `M-0-CLOSURE-PLAN.md`, `traceability-matrix.md` | Cross-references and M-0 evidence mapping need reconciliation | Reconcile active/archive register references, test counts, test IDs, and findings-to-work-package mappings. | Cross-references resolve and all current tests/findings appear once in the canonical mappings. | Open |
| F-031 | Medium | M-0 | `03-Network-and-Transport-Architecture.md`, `03a-Wire-Protocol.md`, `07-Android-Permissions-Background-and-Battery.md`, `12-Threat-Model-and-Security-Review.md` | Discovery privacy requirements are documented, but the rotating identifier's encoding, lifetime, privacy properties and authenticated invitation-time identity exchange are unresolved | Keep stable identity/device identifiers and fingerprints out of passive discovery; specify a rotating identifier, its exact wire encoding/lifetime, minimal metadata, invitation-time identity exchange, user visibility and abuse limits in the approved protocol. | No stable identifier in passive discovery; complete protocol encoding and limits reviewed; display-name/timing correlation documented as residual risk. | Open |

---

## 3. M-0 Closure Checklist

### Gate A — M-0 design acceptance (before implementation authorization)

**Evidence status key:** "Open" means no Gate A work package has formal evidence recorded in this register. Audit reports and proposed decisions exist as documentation (see M0-REMEDIATION-STATUS.md and individual audit reports), but they have not been formally registered as Gate A evidence, accepted against acceptance criteria, or approved by the project owner. Evidence preparation and evidence acceptance are separate steps.

| Work package | Required result | Related findings | Status |
|---|---|---|---|
| A1 | Select and approve the protocol; reconcile protocol-specific identity, session, and wire requirements | F-001–F-007, F-013–F-014 | Open |
| A2 | Complete identity, trust, revocation, key recovery, backup/history and deletion product decisions | F-008, F-010–F-012, F-015–F-016, F-021 | Open |
| A3 | Approve transport/security boundaries, network privacy, and Android target behavior | F-009, F-018, F-031 | Open |
| A4 | Accept the selected module architecture/contracts and complete threat model | F-023 (design acceptance), F-031 | Open |
| A5 | Reconcile requirements, decision register, traceability and active documentation references (documentation completion); approve any substantive policy changes identified during reconciliation (owner acceptance) | F-030 | Open |
| A6 | Obtain written review from a qualified independent cryptography/security specialist; AI review is not a substitute | F-001 and security review gate | Open |
| A7 | Project owner reviews every applicable decision in the current `decision-register.md` (D-001 onward) and `dependency-register.md`; records individual approval/rejection/deferral/risk acceptance with rationale and evidence; resolves D-014/D-015 clarifications; formally approves M-0 closure only after A1–A6 are satisfied. | All M-0 blockers | Open |

Gate A evidence consists of approved design documents, owner decisions and written independent review. It does not require Gradle modules, executable application tests, or real-device implementation evidence.

### Gate B — M-1 implementation readiness and acceptance

| Work package | Required result | Related findings | Status |
|---|---|---|---|
| B1 | Verify dependency/toolchain versions, licenses, maintenance and security evidence before adoption | F-019 | Open |
| B2 | Finalize module APIs, database schema/migrations and execution-ready test plans before affected implementation | F-020, F-023–F-025 | Open |
| B3 | Implement build/CI, executable tests, API/device matrix, and collect reproducible results after authorization | F-020, F-024–F-025; CI | Open |
| B4 | Obtain explicit human M-1 implementation authorization after Gate A | Authorization | Not authorized |

M-1 readiness findings do not block M-0 closure unless explicitly reclassified by the owner. They do block the corresponding implementation task until its prerequisite design is ready. Implementation results are assessed after authorization.

---

## 4. Findings Dependency Order

Work must proceed in this order due to dependencies:

1. **F-001 protocol decision** precedes protocol-specific resolution of F-002–F-007 and F-013–F-014. Do not invent vectors or finalize the custom ratchet while the protocol remains undecided.
2. **Product/owner decisions** precede finalization of message-history recovery, identity recovery, revocation semantics and backup behavior (F-008, F-011–F-012, F-016, F-021).
3. **F-009 certificate profile** is the sole active certificate-profile finding; F-017 is a consolidated cross-reference only.
4. **F-020 test plan detail** and **F-025 evidence traceability** are distinct; implementation test results are collected after authorization.
5. **F-019 dependency verification** is an M-1 prerequisite; it does not block unrelated M-0 protocol analysis.
6. Gate A design acceptance and written review precede owner-approved M-0 closure; Gate B implementation acceptance follows explicit M-1 authorization.

---

## 5. Workflow Rules During Remediation

1. **No implementation code** may be written until M-0 closes
2. **No source files** may be modified except documentation files listed in this register
3. **No Gradle wrapper** or Android source may be created until M-1 authorization
4. **All changes must be committed** to Git after each work package is resolved
5. **No finding may be marked Accepted** without evidence in the affected source file(s)
6. **Human project owner** must approve M-0 closure and separately grant M-1 implementation authorization

---

## 6. Evidence Required for Each Finding

For each Gate A finding marked Accepted, evidence must match its design-level acceptance criterion:

- [ ] Affected specification and cross-references updated consistently
- [ ] Decision approver and date recorded where owner approval is required
- [ ] Qualified independent review attached for crypto/security acceptance where specified
- [ ] Test plan updated where applicable; do not claim execution before implementation
- [ ] Evidence reference and acceptance rationale recorded here

For Gate B findings, retain implementation/test evidence after M-1 authorization; do not mark them Accepted based only on a design document.

---

## 7. Next Review Point

When all Gate A work packages are Accepted with evidence, the human project owner reviews this register and records M-0 closure separately from explicit M-1 implementation authorization.

---

## 8. Work-Package to Finding Mapping

| Gate | Finding/work item mapping |
|---|---|
| A1 | F-001–F-007, F-013–F-014 |
| A2 | F-008, F-010–F-012, F-015–F-016, F-021 |
| A3 | F-009, F-018, F-031 |
| A4 | F-023 design contract |
| A5 | F-030 |
| A6 | Independent human review; required evidence for F-001 and security-sensitive design. WP-7 prepares the cryptographic protocol decision evidence (F-001 section 7). WP-8 prepares the independent security review readiness evidence package (F-001 section 8). WP-13 prepares the technical requirements, reviewer commissioning, and evidence package for F-001 protocol selection (F-001 section 9). WP-14 performs protocol-neutral candidate due diligence (F-001 section 10). WP-15 prepares the independent cryptographer engagement package (F-001 section 11). WP-16 documents the independent reviewer outreach and engagement recording procedure (F-001 section 12). |
| A7 | Owner review/decision; not a finding status |
| B1 | F-019 |
| B2 | F-020, F-023–F-025 |
| B3 | Implementation evidence after authorization |
| B4 | Explicit owner authorization; currently not granted |

F-026–F-029 are M-1 documentation hygiene items and remain tracked in the findings table; they are not M-0 protocol blockers.

---

## 9. WP-9 Gate A Final Owner-Decision Readiness Audit

Historical WP-9 note: this section was previously documented against snapshot `232696a`, retained only as audit history. The 10 December 2026 re-audit baselines are `937cca7` for the local feature branch and `cbe197c` for `origin/main`.

### 9.1 Deliverable 1 — Complete Findings Audit

All 31 findings (F-001–F-031) rechecked against WP-5 classification and WP-6 gate consistency:

**Class A — Must clear before first code (15 findings):**
| Finding | Blocking milestone | Status | Summary |
|---------|-------------------|--------|---------|
| F-001 | M-0 Gate A | Open | Protocol not selected; independent review pending |
| F-006 | M-0 Gate A | Open | Wire frame authentication contradictory |
| F-007 | M-0 Gate A | Open | SESSION_INIT phase/encoding incomplete |
| F-008 | M-0 Gate A | Open | Identity vs device key roles conflict |
| F-009 | M-0 Gate A | Open | TLS certificate profile unverified |
| F-011 | M-0 Gate A | Open | Owner direction recorded; detailed future recovery policy deferred |
| F-012 | M-0 Gate A disposition | Open | Owner direction excludes first-release backup/restore; detailed recovery design is deferred |
| F-013 | M-0 Gate A | Open | Wire payload semantics incomplete |
| F-014 | M-0 Gate A | Open | Canonical field encoding/signature preimage incomplete |
| F-015 | M-0 Gate A | Open | Mutual approval outbox atomicity incomplete |
| F-016 | M-0 Gate A | Open | Revocation scopes not distinct |
| F-021 | M-0 Gate A | Open | Message/control ID semantics incomplete |
| F-023 | M-0 Gate A | Open | Selected map exists; module/security contracts remain unaccepted |
| F-030 | M-0 Gate A | Open | Cross-reference reconciliation incomplete |
| F-031 | M-0 Gate A | Open | Discovery privacy/rotating identifier unresolved |

**Class B — Must clear before relevant feature (10 findings):**
| Finding | Blocking milestone | Status | Summary |
|---------|-------------------|--------|---------|
| F-002 | Class B after F-001 | Open | Test vectors placeholder; disposition pending after F-001 |
| F-003 | Class B after F-001 | Open | Directional chain key mismatch; disposition pending after F-001 |
| F-004 | Class B after F-001 | Open | EK_B_public in STH; disposition pending after F-001 |
| F-005 | Class B after F-001 | Open | Custom ratchet incomplete; disposition pending after F-001 |
| F-010 | M-0 Gate A (document: record that no anti-rollback protection is claimed); Class B (implement: select and verify a mechanism only before a recovery/restore feature) | Open | Gate A: document unsupported-anti-rollback position. Class B: mechanism decision deferred until before any recovery/restore feature. |
| F-018 | M-0 Gate A (document: Android local-network permission behavior, denial UX, connection behavior, API/target-SDK matrix for first-release manual/QR Wi-Fi/hotspot); Class B (implement: resolve local-transport permission implementation before Wi-Fi/hotspot transport; automatic discovery deferred) | Open | Gate A: platform/permission evidence for A3. Class B: permission implementation before first-release local transport; automatic discovery remains deferred. |
| F-019 | M-1 (Gate B) | Open | Dependency/toolchain verification |
| F-020 | M-1 (Gate B) | Open | Executable test plans |
| F-022 | Class B before delivery-state implementation | Accepted | D-013 approved; normative docs/skills terminology scan passed 8 December 2026 |
| F-024 | M-1 (Gate B) | Open | Database schema v1 |

**Class C — Incremental/later (6 findings):**
| Finding | Status | Summary |
|---------|--------|---------|
| F-017 | Consolidated into F-009 | Not independently open |
| F-025 | Open | Traceability/evidence maintenance |
| F-026 | Open | Skill rule references |
| F-027 | C | Skill rule references — incremental | Open |
| F-028 | C | Key-provider-neutral terminology — incremental | Open |
| F-029 | C | Delivery terminology — current normative wording verified | Accepted |

**Gate A vs Class B split:** A finding may carry both a Gate A documentation obligation and a deferred Class B implementation obligation. F-010 and F-018 are Class B findings that also require documented evidence at Gate A (F-010: record that no anti-rollback protection is claimed; F-018: document Android local-network permission behavior, denial UX, connection behavior, and the API/target-SDK matrix). The Class B component (mechanism selection for F-010; permission implementation for F-018) is deferred to its relevant feature/milestone and must not be treated as satisfied by the Gate A documentation alone.

**Audit conclusion:** 15 Class A findings are Open and must be cleared before Gate A. All Gate A work packages (A1–A7) are Open with no formal evidence recorded.

### 9.2 Deliverable 2 — Owner Decision Register

The following decisions require explicit human project owner approval before Gate A can be accepted:

| Decision ID | Finding(s) | Required owner decision | Current status |
|-------------|------------|------------------------|----------------|
| OD-1 | F-001 | Select an established cryptographic protocol and a verified implementation after Stage A independent candidate evaluation is complete; selection remains subject to Stage B (OD-20) integration review | Pending — review procedure documented in M0-INDEPENDENT-REVIEW-COMMISSION.md; owner to execute §12.2 Step 2 (6 actions) → Stage A → Stage B → OD-1 |
| Stage A | F-001 | Independent candidate evaluation (commissioning/evidence milestone) | Reviewer commissioned; independence declaration signed and recorded; written candidate comparison obtained | Pending — owner to complete §12.2 Step 1–2, then reviewer evaluates candidates neutrally without selected implementation |
| OD-2 | F-002–F-005 | Record that the legacy custom construction is retired and removed from normative requirements | Pending |
| OD-3 | F-008 | Approve identity vs device key roles, exportability, wrapping, recovery flow | Pending |
| OD-4 | F-009 | Approve TLS certificate profile and key usage constraints | Pending |
| OD-5 | F-010 | Owner direction recorded: defer mechanism decision until before a recovery/restore feature; claim no anti-rollback protection until a reviewed mechanism exists. | Direction recorded; mechanism decision deferred |
| OD-6 | F-011 | Approve recovery promise. Nadeem Abbas approved first-release backup/restore scope on 10 December 2026; detailed promise/mechanism remains pending. | Scope approved; final mechanism pending |
| OD-7 | F-012 | Nadeem Abbas approved first-release backup/restore scope on 10 December 2026; detailed archive/key/UX design remains pending. | Scope approved; detailed design pending |
| OD-8 | F-013 | Approve minimum secure first-release wire contract after OD-1 | Pending |
| OD-9 | F-014 | Approve canonical field encoding/signature preimage after OD-1 | Pending |
| OD-10 | F-015 | Owner selected OD-10A: atomically persist B's ACCEPTED state and signed CONFIRM_RECEIVED outbox record before transmission. Rationale not supplied; detailed contract and evidence pending. | Direction recorded; approval pending |
| OD-11 | F-016 | Nadeem Abbas approved a “single revocation action” on 10 December 2026; clarify whether this is one user flow with explicit typed target or a single protocol operation. Target, issuer, signature, propagation and evidence remain pending. | Direction recorded; scope clarification and contract evidence pending |
| OD-12 | F-018 | Owner selected OD-12B on 8 December 2026: manual/QR endpoint exchange; automatic discovery deferred; local Wi-Fi/hotspot transport remains in scope. Rationale not supplied. | Selection recorded; rationale/evidence pending |
| OD-13 | F-021 | Approve message/control ID semantics after OD-1 | Pending |
| OD-14 | F-022 | Owner approved OD-14A/D-013 on 8 December 2026: four user-visible states; Created internal only. No additional rationale supplied; terminology scan passed. | Approved; evidence recorded |
| OD-15 | F-023 | `02-System-Architecture.md` is the selected source map; D-010 architecture style is owner-approved. F-023 dependency graph, authenticated-channel boundary and detailed M-1 contracts remain open. | Architecture direction approved; contract evidence pending |
| OD-16 | F-030 | Approve register reconciliation and evidence mapping | Pending |
| OD-17 | F-031 | Approve discovery privacy/rotating identifier design | Pending |
| OD-18 | Current decision register D-001 onward | Individual approvals and evidence-gated decisions are recorded in `00-Project-Charter-and-Decisions.md` and `decision-register.md`; resolve remaining evidence/clarification gaps without treating individual approvals as M-0 closure. | Partially complete; review evidence and clarifications pending |
| OD-19 | D-021 | Owner accepted only the verified incompatibility finding; rationale not supplied. Full D-021 decision, toolchain selection and dependency review remain pending. | Finding accepted; decision open |
| OD-20 | A6 | Stage B: independent cryptographer integration review of the selected protocol (dependent on OD-1) | Pending — review procedure documented in M0-INDEPENDENT-REVIEW-COMMISSION.md; owner to complete Stage A → commissioned reviewer evaluates selected protocol's actual LocalConnect identity, key lifecycle, wire format and application integration → OD-20 recorded |
| OD-21 | M-0 closure | Formally approve M-0 closure after OD-1 through OD-20 complete | Pending |

Total: 21 owner decisions pending (OD-1 through OD-21).

### 9.3 Deliverable 3 — Contradiction Audit (historical snapshot — rerun against current branch)

Cross-document consistency check completed at baseline `cbe197c`. No contradictions found between:

| Document | Check result |
|----------|-------------|
| PROJECT-OVERVIEW.md | Historical baseline `232696a` is superseded. Re-audit baselines are `937cca7` locally and `cbe197c` on `origin/main`. |
| M0-REMEDIATION-STATUS.md | Historical baseline `232696a` is superseded. Re-audit baselines are `937cca7` locally and `cbe197c` on `origin/main`. |
| M-0-CLOSURE-PLAN.md | Classifications remain consistent with WP-5/6. Historical baseline `232696a` is superseded by the 10 December 2026 re-audit. |
| 04-Identity-Trust-and-Security-Protocol.md | Marked NOT complete, NOT self-contained. F-004/F-005 corrected. Section 11 open questions preserved. |
| 03a-Wire-Protocol.md | Serialization format marked NOT selected. Wire protocol marked NOT fully specified. |
| traceability-matrix.md | T-35 marked as a retired historical duplicate of T-26. Protocol-dependent tests are conditional on their relevant open findings. |
| 08-Testing-and-Release-Acceptance.md | G-5 counting rule explicit (47 − 1 merged + 1 T-41b = 47). |
| F-001-Cryptographic-Protocol-Decision.md | WP-7 candidates evaluation and WP-8 evidence package added. All options NOT approved. |
| decision-register.md | D-021 cross-reference with approval authority documented. |
| dependency-register.md | D-021 decision documented. Toolchain incompatibility flagged. |
| 11-Development-Roadmap.md | Historical baseline `232696a` is superseded. Finding crosswalk remains consistent after the 10 December 2026 re-audit. |

No remaining contradictions between Gate A / Gate B / feature-entry statements. No finding accidentally marked resolved or silently removed.

### 9.4 Deliverable 4 — Acceptance Evidence Matrix

Evidence required to close each Gate A finding:

| Finding | Acceptance evidence required | Current status |
|---------|------------------------------|----------------|
| F-001 | Protocol decision recorded + owner-approved + compatibility/licensing evidence + qualified independent review completed in writing + specs reconciled | Open — missing all evidence |
| F-006 | Frame format table shows AuthTag only in P-2 (Wi-Fi) and P-4; malformed-input policy corrected; T-38 passes | Open — missing |
| F-007 | SESSION_INIT section complete; T-26/T-35 verify encoded bytes | Open — missing |
| F-008 | Key-lifecycle design internally consistent and independently reviewed | Open — missing |
| F-009 | One internally consistent, standards-verified certificate profile + review evidence | Open — missing |
| F-011 | Owner-approved requirement and UX wording; backup contents/key lifecycle consistent | Open — owner decision pending |
| F-012 | First-release exclusion and future recovery scope recorded; detailed key hierarchy and archive/wrapper design deferred until before a later recovery feature | Open — design deferred |
| F-013 | Complete bounded wire schema and threat disclosure; test plans updated; independent protocol review completed | Open — missing |
| F-014 | Wire-format specification unambiguous and independently reviewable | Open — missing |
| F-015 | Exactly-once logical state/idempotent retransmission + bounded buffering + crash-test plan | Open — missing |
| F-016 | State machine distinguishes all revocation scopes + local/remote timing + tests | Open — missing |
| F-021 | All application/control message ID scopes explicit and consistent | Open — missing |
| F-022 | D-013 owner-approved; repository-wide terminology scan passed. Only non-normative historical master plan retains "Sent". | Accepted — evidence recorded |
| F-023 | Accepted selected module map and dependency graph; authenticated-channel boundary | Open — detailed contracts/evidence missing |
| F-030 | Cross-references resolve; all current tests/findings appear once in canonical mappings | Open — missing |
| F-031 | No stable identifier in passive discovery; rotating identifier reviewed | Open — missing |

**Gate A work package evidence summary:**
| Work package | Required result | Status | Evidence needed |
|--------------|----------------|--------|----------------|
| A1 | Protocol selected + protocol-specific identity/session/wire reconciled | Open | OD-1, OD-2, OD-8, OD-9, OD-13 |
| A2 | Identity/trust/revocation/recovery/backup/history/deletion decisions | Open | OD-3, OD-5, OD-6, OD-7, OD-10, OD-11 |
| A3 | Transport/security boundaries + network privacy + Android target behavior | Open | OD-4, OD-12, OD-17 |
| A4 | One module architecture + threat model | Open | OD-15 |
| A5 | Requirements/decisions/traceability/documentation reconciled | Open | OD-16 |
| A6 | Written independent cryptography/security specialist review | Open | OD-20 |
| A7 | Owner reviews all applicable current decisions, resolves clarifications, and formally approves M-0 closure | Open | OD-18, OD-19, OD-21 |

### 9.5 Deliverable 5 — Gate A Readiness Report

**Gate A readiness: NOT READY for owner approval.**

**Summary:** 15 Class A findings are Open with zero Gate A work packages having formal evidence recorded. F-001 remains the foundational blocker: Nadeem Abbas indicated Signal as a preference, but no neutral Stage A evaluation, exact library/pin, Stage B integration review or independent report exists; a preference is not a completed protocol selection.

**Blockers preventing Gate A acceptance:**
1. **F-001:** Cryptographic protocol not selected; independent reviewer not commissioned; owner decision not recorded.
2. **A6:** Independent human review not completed (AI review is not a substitute).
3. **A7:** Individual approvals are recorded through the current decision register, but D-014 discovery-ID privacy and D-015 revocation scope remain ambiguous; D-007–D-009 and D-021/D-022 evidence/compatibility work remains incomplete. M-0 closure is not formally approved.
4. **A1–A5:** All Open, dependent on F-001 and other pending decisions.

**Gate A is not ready for owner approval.** The owner should not be asked to approve M-0 closure until F-001 is decided with independent review evidence, and all Class A findings have documented acceptance evidence.

**Prerequisite chain for Gate A readiness:**
1. Independent reviewer commissioned and Stage A candidate evaluation completed (Stage A commissioning/evidence milestone) → 2. Owner selects protocol based on independent Stage A evaluation (OD-1) → 3. Independent reviewer examines selected protocol integration (Stage B = OD-20) → 4. Protocol-specific findings resolved (OD-2 through OD-17) → 5. Owner approves decisions register (OD-18, OD-19) → 6. Owner formally approves M-0 closure (OD-21).

---

## 11. WP-10 Owner Decision Execution Preparation

Historical WP-10 note: this section was previously documented against snapshot `4ddd414`, retained only as audit history. The 10 December 2026 re-audit baselines are `937cca7` for the local feature branch and `cbe197c` for `origin/main`.

**Important:** Preparing a decision package is not the same as making a decision. No protocol is selected, no finding is resolved, and M-0 is not closed by this section.

### 11.1 Decision Package Overview

| Decision ID | Finding(s) | Readiness | Dependency | Expert review required? |
|-------------|------------|-----------|------------|-------------------------|
| OD-1 | F-001 | Not ready — expert review needed | None (root decision) | Yes — independent cryptographer |
| OD-2 | F-002–F-005 | Not ready — depends on OD-1 | OD-1 | Yes — after protocol selection |
| OD-3 | F-008 | Not ready — depends on OD-1 | OD-1 | Yes — independent cryptographer |
| OD-4 | F-009 | Not ready — depends on OD-1 | OD-1 | Recommended — security specialist |
| OD-5 | F-010 | Owner direction recorded; mechanism decision deferred until before recovery/restore | OD-1 | No |
| OD-6 | F-011 | Owner direction recorded; detailed policy deferred | OD-1 | No |
| OD-7 | F-012 | Owner direction recorded; detailed design deferred | OD-1 | Recommended — security specialist |
| OD-8 | F-013 | Not ready — depends on OD-1 | OD-1 | Yes — protocol-specific |
| OD-9 | F-014 | Not ready — depends on OD-1 | OD-1 | Yes — protocol-specific |
| OD-10 | F-015 | Owner direction recorded; rationale and contract evidence pending | None | No |
| OD-11 | F-016 | Owner direction recorded; rationale and contract evidence pending | None | No |
| OD-12 | F-018 | Owner direction recorded; rationale and permission evidence pending | None | No |
| OD-13 | F-021 | Not ready — depends on OD-1 | OD-1 | Yes — protocol-specific |
| OD-14 | F-022 | D-013 owner-approved; terminology scan passed; no additional rationale supplied | None | Yes |
| OD-15 | F-023 | D-010 architecture style approved; F-023 detailed contracts and security boundary remain open | None | No |
| OD-16 | F-030 | Ready for owner decision | OD-15 | No |
| OD-17 | F-031 | Not ready — depends on OD-1 | OD-1 | Yes — protocol-specific |
| OD-18 | D-001 onward | Individual approvals and evidence-gated decisions recorded in current registers; clarifications remain | None | No |
| OD-19 | D-021 | Incompatibility finding accepted; full decision and replacement toolchain pending | None | No |
| OD-20 | A6 | Not ready — expert review needed | OD-1 | Yes — independent cryptographer |
| OD-21 | M-0 closure | Not ready — depends on OD-1–OD-20 | All previous | No |

### 11.2 Decision Details — OD-1 through OD-11

#### OD-1 — Cryptographic Protocol Selection (F-001)

**Decision:** Select the cryptographic protocol for LocalConnect.

**Selectable options:**

Only established protocol candidates identified during Stage A may appear in the owner decision. Custom protocol construction and the historical custom X3DH-derived construction are not selectable options under the current security rules.

| Option | Protocol | Library | Decision status |
|--------|----------|---------|-----------------|
| OD-1A | MLS (RFC 9420), if Stage A establishes suitability | Per OD-1 evidence | Candidate, NOT approved |
| OD-1B | An established X3DH/Double-Ratchet implementation, if Stage A establishes suitability | Per OD-1 evidence | Candidate, NOT approved |
| OD-1C | Another established protocol identified and reviewed during Stage A | Per OD-1 evidence | Candidate, NOT approved |

**Security trade-offs:**
- OD-1A: IETF standard with forward secrecy and post-compromise security built in, but library maturity and independent audit evidence require verification
- OD-1B: Battle-tested at scale but license compatibility and build toolchain compatibility require verification
- OD-1C: Any additional candidate must satisfy the same independent-review, licensing, toolchain and integration evidence requirements.

**Dependencies:** None (root decision).

**Ready for owner decision:** Yes — after Stage A independent candidate evaluation. Selection remains subject to Stage B independent integration review (OD-20).

**Acceptance evidence:** Protocol decision recorded with rationale and date; compatibility/licensing evidence recorded; qualified independent cryptographic review completed in writing.

#### OD-2 — Legacy Custom Protocol Disposition (F-002–F-005)

**Decision:** After OD-1, record that the legacy custom X3DH/Double-Ratchet construction is retired and remove it from normative requirements.

**Options:**
- OD-2A: Retire the legacy custom construction explicitly; remove or mark it as historical only.
- OD-2B: For each legacy defect, record an independent reviewed disposition that it is retired or replaced; do not permit it to become an implementation specification.

**Dependencies:** OD-1 must be complete first.

**Ready for owner decision:** No — depends on OD-1 and the F-001 Stage B integration review.

**Acceptance evidence:** Owner/reviewer disposition recorded; either explicit retirement or explicit per-defect disposition with reviewer sign-off.

#### OD-3 — Identity vs Device Key Roles (F-008)

**Decision:** Approve the distinction between software-generated exportable identity keys (ISK/IDK) and device-bound non-exportable device keys (DSK/DDK).

**Options:**
- OD-3A: Approve software-generated identity keys wrapped by Android Keystore, exportable only through owner-approved recovery flow
- OD-3B: Approve fully hardware-backed identity keys in Android Keystore (non-exportable)

**Dependencies:** OD-1 must be complete first (selected protocol determines key types).

**Ready for owner decision:** No — depends on OD-1; requires independent cryptographer review.

**Acceptance evidence:** Key-lifecycle design internally consistent and independently reviewed; key generation, wrapping format, recovery flow specified.

#### OD-4 — TLS Certificate Profile (F-009)

**Decision:** Approve certificate constraints, SAN, key usage, signature algorithm, provider, key possession, and API-level behavior.

**Options:**
- OD-4A: An identity/device/TLS certificate profile using approved signature and key-agreement roles selected with F-001 and verified for Android/API support
- OD-4B: An alternative standards-verified certificate profile selected by the owner after independent review

No Ed25519-only or RSA-only profile is approved solely from this list.

**Dependencies:** OD-1 must be complete first (selected protocol determines certificate requirements).

**Ready for owner decision:** No — depends on OD-1; recommended security specialist review.

**Acceptance evidence:** One internally consistent, standards-verified certificate profile; T-39 plan matches it; review evidence recorded.

#### OD-5 — Anti-Rollback Guarantees (F-010)

**Decision:** Record whether anti-rollback is unsupported or select an independently maintained mechanism.

**Options:**
- OD-5A: Record anti-rollback as unsupported; define same-device/new-device and interrupted-restore guarantees without overclaiming
- OD-5B: Select a real, independently maintained anti-rollback mechanism (deferred to Class B if recovery/restore feature implemented later)
- OD-5C: Defer mechanism selection until before a recovery/restore feature; claim no anti-rollback protection unless a reviewed mechanism is selected

**Dependencies:** OD-1 not required (independent of protocol selection).

**Owner direction (8 December 2026):** Defer mechanism selection until the recovery/restore feature is being planned. Until a reviewed mechanism is selected, make no anti-rollback guarantee.

**Status:** Direction recorded; mechanism decision deferred.

**Acceptance evidence:** Specification states only demonstrated guarantees; no fictional Keystore counter or full-backup rollback guarantee remains.

#### OD-6 — Readable History Recovery (F-011 / R-22)

**Decision:** Set the message-history recovery promise and release scope.

**Options:**
- OD-6A: Readable history recovery via a separately reviewed protected mechanism (requires key lifecycle design)
- OD-6B: Ciphertext-only restore with clear product limitation (identity recovery separate from history recovery)
- OD-6C: Future readable-history goal; no backup/restore in first release; defer detailed policy and mechanism for a later owner decision and independent review — superseded by the 10 December 2026 approval of first-release backup/restore scope

**Dependencies:** OD-1 not required directly, but recovery mechanism depends on selected protocol's key exportability (OD-3).

**Owner direction (10 December 2026):** Nadeem Abbas approved first-release backup/restore scope. The exact readable-history promise, archive format, key hierarchy and mechanism remain deferred for independent review and implementation-gate approval.

**Status:** First-release scope under consideration; final policy, mechanism and independent security design remain pending.

**Acceptance evidence:** Owner-approved requirement and UX wording; backup contents/key lifecycle consistent; T-22/T-40/T-41b test exactly the selected behavior.

#### OD-7 — Recovery Design Approval (F-012)

**Decision:** Set first-release recovery scope; approve a detailed recovery design only before a later recovery feature.

**Options:**
- OD-7A: Approve protected DEK-copy format with KDF parameters, salt/nonce/AAD layout, enrollment and recovery UX
- OD-7B: Explicitly exclude recovery from first release; define failure when neither KEK nor valid recovery material exists
- OD-7C: Defer detailed recovery design; exclude backup/restore from first release and retain only a future readable-history goal, with no mechanism or guarantee approved

**Dependencies:** OD-1 (protocol determines key exportability), OD-3 (key roles).

**Owner direction (10 December 2026):** Nadeem Abbas approved first-release backup/restore scope. The detailed archive/key/design is deferred for independent review.

**Status:** Direction recorded; detailed design and independent review remain pending.

**Acceptance evidence:** Key hierarchy and archive/wrapper format fully specified and reviewed; recovery/unrecoverable paths testable; no undefined device-secret fallback.

#### OD-8 — Minimum Secure Wire Contract (F-013)

**Decision:** Approve the minimum secure first-release wire contract after OD-1 protocol selection.

**Options:** Protocol-dependent — determined by OD-1 selection.

**Dependencies:** OD-1 must be complete first.

**Ready for owner decision:** No — depends on OD-1; protocol-specific review required.

**Acceptance evidence:** Complete bounded wire schema and threat disclosure; test plans updated; independent protocol review completed.

#### OD-9 — Canonical Field Encoding (F-014)

**Decision:** Approve canonical byte encoding, field lengths/order, domain separation, signature preimage, and authenticated transcript binding.

**Options:** Protocol-dependent — determined by OD-1 selection.

**Dependencies:** OD-1 must be complete first.

**Ready for owner decision:** No — depends on OD-1; protocol-specific review required.

**Acceptance evidence:** Wire-format specification unambiguous and independently reviewable.

#### OD-10 — Mutual Approval Outbox Atomicity (F-015)

**Decision:** Set the mutual-approval acceptance/outbox persistence contract.

**Options:**
- OD-10A: Atomic transaction commit of ACCEPTED + outbox record; retry/retention/restart/quarantine bounds specified
- OD-10B: Alternative transaction model (owner must specify)

**Dependencies:** OD-1 not required (mutual approval is protocol-independent per F-001 section 4, item 4).

**Owner selection (8 December 2026):** OD-10A. B's ACCEPTED state and signed CONFIRM_RECEIVED outbox record must be persisted atomically before transmission. Rationale was not supplied.

**Status:** Direction recorded; formal approval, retry/retention/restart/quarantine details, crash-boundary tests and review remain pending. F-015 remains open.

**Acceptance evidence:** Design defines exactly-once logical state/idempotent retransmission and bounded buffering; crash-test plan covers transaction/send boundaries.

#### OD-11 — Revocation Scope Clarification (F-016)

**Decision:** Preserve explicit revocation target/scope semantics while interpreting the owner's “single action” direction.

**Options:**
- OD-11: “Single action” is owner-approved; whether it means a unified UI flow with explicit typed target or one protocol operation is unresolved. Target/issuer/signature context, immediate local enforcement and offline propagation remain to be specified and reviewed.
- OD-11B: Alternative revocation model (owner must specify)

**Dependencies:** OD-1 not required.

**Owner selection (10 December 2026):** Nadeem Abbas approved a “single revocation action,” replacing the earlier four-command UI proposal. Target/scope semantics, contract evidence and independent review remain pending.

**Status:** Owner direction recorded; clarify explicit target/scope semantics, then define target/issuer/signature, offline propagation, queued/in-flight behavior, replay/re-establishment rules, tests and security review. F-016 remains open.

**Acceptance evidence:** State machine and wire contract distinguish all revocation scopes; tests cover offline, duplicate, queued and reconnect cases.

### 11.3 Decision Details — OD-12 through OD-17

#### OD-12 — Android Local-Network Decision (F-018)

**Decision:** Set first-release discovery and local-network transport scope.

**Options:**
- OD-12A: First release includes automatic Wi-Fi/hotspot discovery; verify Android 17 local-network restrictions for the selected target SDK.
- OD-12B: First release uses manual/QR endpoint exchange; automatic discovery is deferred, while local Wi-Fi/hotspot communication remains in scope. Verify applicable local-network restrictions before implementation.

**Dependencies:** None.

**Owner selection (8 December 2026):** OD-12B. Rationale was not supplied and remains pending. Manual/QR endpoint exchange is first-release scope; automatic discovery is deferred; local Wi-Fi/hotspot transport remains in scope.

**Status:** Selection recorded; rationale, official platform evidence and permission/failure behavior remain open.

**Acceptance evidence:** Official platform behavior accurately cited; minimum/target/compile SDK distinction agreed across requirements, permissions, README and tests.

#### OD-13 — Message/Control ID Semantics (F-021)

**Decision:** Approve application/control message ID scopes, original sender context, reply context, ACK replay/idempotency rules.

**Options:** Protocol-dependent — determined by OD-1 selection.

**Dependencies:** OD-1 must be complete first.

**Ready for owner decision:** No — depends on OD-1; protocol-specific review required.

**Acceptance evidence:** All application and control message ID scopes explicit, collision-safe and consistent; ACK/reply references resolve to one originating message.

#### OD-14 — Delivery State Terminology (F-022)

**Decision:** Set the user-visible delivery-state vocabulary.

**Options:**
- OD-14A: Approve four user-visible states; Created explicitly internal if retained
- OD-14B: Alternative state model (owner must specify)

**Dependencies:** None.

**Owner approval (8 December 2026):** OD-14A/D-013. Four user-visible states are approved: Queued/Transmitted/Delivered/Read; Created is internal only. No additional rationale was supplied.

**Status:** Approved; F-022 and F-029 terminology evidence recorded.

**Acceptance evidence:** Repository-wide terminology scan passes; D-013 describes four user-visible states; all skills and docs consistent.

#### OD-15 — Module Architecture Approval (F-023)

**Decision:** Approve one canonical module map and dependency graph.

**Options:**
- OD-15A: Approve module map from 02-System-Architecture.md (after reconciling with PROJECT-MAP.md)
- OD-15B: Approve module map from PROJECT-MAP.md (after reconciling with 02-System-Architecture.md)
- OD-15C: Approve a new reconciled module map

**Dependencies:** None.

**Owner selection (8 December 2026):** OD-15A. Use `02-System-Architecture.md` as the source map; `PROJECT-MAP.md` reconciled to it. Rationale was not supplied.

**Status:** D-010 architecture style is owner-approved; `PROJECT-MAP.md` is reconciled to `02-System-Architecture.md`. F-023 dependency graph, authenticated-channel boundary and detailed M-1 API/lifecycle/error/backpressure contracts remain open. This does not approve implementation technology choices or authorize Gradle/module creation.

**Acceptance evidence:** Owner-approved module map and dependency graph; authenticated-channel boundary defined; M-1 API/lifecycle/error/backpressure contracts sufficiently specified.

#### OD-16 — Register Reconciliation (F-030)

**Decision:** Approve register reconciliation and evidence mapping.

**Options:**
- OD-16A: Approve reconciliation of DOCUMENTATION-MAP.md, M-0-CLOSURE-PLAN.md, traceability-matrix.md cross-references
- OD-16B: Alternative reconciliation approach (owner must specify)

**Dependencies:** OD-15 (architecture must be approved first).

**Ready for owner decision:** Yes — depends on OD-15.

**Acceptance evidence:** Cross-references resolve; all current tests/findings appear once in canonical mappings.

#### OD-17 — Discovery Privacy (F-031)

**Decision:** Approve rotating identifier design for passive discovery.

**Options:** Protocol-dependent — determined by OD-1 selection.

**Dependencies:** OD-1 must be complete first.

**Ready for owner decision:** No — depends on OD-1; protocol-specific review required.

**Acceptance evidence:** No stable identifier in passive discovery; rotating identifier encoding/lifetime specified; invitation-time identity exchange defined; abuse limits reviewed.

### 11.4 Decision Details — OD-18 through OD-21

#### OD-18 — Decision Register Review (D-001 onward)

**Decision:** Review and disposition each applicable current entry in `decision-register.md` and `dependency-register.md`; keep evidence gates and owner approvals distinct.

**Dependencies:** None.

**Owner decisions recorded:** Nadeem Abbas approved D-002, D-003, D-004, D-010, D-014, D-015, D-016 and D-018 on 10 December 2026. Earlier approvals remain recorded for D-001, D-005, D-006, D-011, D-012 and D-013. Signal, primitive, key-provider and toolchain preferences remain evidence-gated.

**Status:** Partially complete; these approvals do not approve any other entry or close OD-18.

**Acceptance evidence:** Each applicable entry has rationale, dependencies, evidence and individual owner disposition recorded; no blanket approval or M-0 closure inferred.

#### OD-19 — Dependency/Toolchain Compatibility (D-021)

**Decision:** Review, approve or reject the dependency/toolchain compatibility decision.

**Options:**
- OD-19A: Approve D-021's incompatibility finding: Kotlin Gradle Plugin 2.5.0 is fully supported with Gradle 8.14–9.8.1 and AGP 8.8.2–9.4.1; registered Gradle 8.5 / AGP 8.2.0 are incompatible. This does not select a replacement toolchain.
- OD-19B: Reject D-021 and select alternative toolchain

**Dependencies:** OD-1 not required (build tooling independent of cryptographic protocol).

**Ready for owner decision:** Yes.

**Owner acceptance (8 December 2026):** Accept only the incompatibility finding for the registered Kotlin 2.5.0 / Gradle 8.5 / AGP 8.2.0 combination. Rationale was not supplied. The complete D-021 decision remains Proposed; no replacement toolchain or dependency is selected or approved, and F-019 remains open.

**Acceptance evidence:** D-021 decision recorded with rationale, dependencies, approval status, and date.

#### OD-20 — Independent Cryptographer Review (A6)

**Decision:** Record independent cryptographer review completion.

**Options:**
- OD-20A: Accept written review report from qualified independent cryptographer
- OD-20B: Reject review (reviewer not qualified or report insufficient)

**Dependencies:** OD-1 must be complete first (reviewer needs protocol to review).

**Ready for owner decision:** No — depends on OD-1 and commissioned review completion.

**Acceptance evidence:** Written reviewer report covers protocol construction, key lifecycle, security properties, forward secrecy, post-compromise security, prekey handling, session binding; reviewer identity, qualification and scope recorded.

#### OD-21 — M-0 Closure Authorization

**Decision:** Formally approve M-0 closure after all previous decisions complete.

**Options:**
- OD-21A: Approve M-0 closure (all OD-1 through OD-20 complete with evidence)
- OD-21B: Decline M-0 closure (continue remediation)

**Dependencies:** All OD-1 through OD-20 must be complete.

**Ready for owner decision:** No — depends on all previous decisions.

**Acceptance evidence:** Owner records M-0 closure separately from explicit M-1 implementation authorization; all Gate A work packages (A1–A7) Accepted with evidence.

### 11.5 Decision Dependencies Summary

```
Stage A (independent candidate evaluation) — commissioning/evidence milestone (prerequisite to OD-1)
└─ OD-1 (protocol selection) — depends on Stage A
  ├─ OD-2 (legacy protocol disposition) — depends on OD-1
  ├─ OD-3 (key roles) — depends on OD-1
  ├─ OD-4 (certificate profile) — depends on OD-1
  ├─ OD-8 (wire contract) — depends on OD-1
  ├─ OD-9 (field encoding) — depends on OD-1
  ├─ OD-13 (message IDs) — depends on OD-1
  ├─ OD-17 (discovery privacy) — depends on OD-1
  └─ OD-20 (independent review Stage B) — depends on OD-1

OD-5 (anti-rollback) — independent of OD-1
OD-6 (history recovery) — independent of OD-1 (depends on OD-3 for key exportability)
OD-7 (recovery design) — depends on OD-1, OD-3
OD-10 (outbox atomicity) — independent of OD-1
OD-11 (revocation scopes) — independent of OD-1
OD-12 (local network) — independent of OD-1
OD-14 (delivery states) — independent of OD-1
OD-15 (architecture) — independent of OD-1
OD-16 (reconciliation) — depends on OD-15
OD-18 (decision register) — independent of OD-1
OD-19 (toolchain) — independent of OD-1
OD-21 (M-0 closure) — depends on OD-1 through OD-20
```

**Historical 8 December 2026 owner-direction snapshot:** OD-5 (defer anti-rollback mechanism; make no guarantee meanwhile), OD-10 (atomic ACCEPTED + confirmation-outbox persistence), OD-11 (earlier four-command proposal), and OD-12 (manual/QR setup; local Wi-Fi/hotspot transport remains; automatic discovery deferred). Later 10 December directions approved first-release backup/restore scope and replaced OD-11's UI-command direction with “single action”; see the current clarifications above.

**Other owner decisions currently ready to progress without OD-1 expert review:** OD-18 individual decisions are recorded in the current register, with evidence gaps and D-014/D-015 clarifications still open; OD-19 has accepted the incompatibility finding only, with full D-021 still open; OD-16 follows architecture reconciliation. OD-10 and OD-11 directions are recorded, with contract evidence pending. OD-14/D-013 is approved and terminology verification passed. OD-15 architecture style is approved under D-010; detailed F-023 contracts remain open.

**Decisions requiring expert review before owner approval:**
OD-1, OD-2, OD-3, OD-4, OD-8, OD-9, OD-13, OD-17, OD-20

### 11.6 Acceptance Evidence Checklist

Every OD decision must have:
- [ ] Decision ID recorded
- [ ] Option selected documented
- [ ] Owner approval with date recorded
- [ ] Rationale documented
- [ ] Dependencies satisfied
- [ ] Acceptance criteria met (per decision details above)
- [ ] Evidence reference recorded in M-0-CLOSURE-PLAN.md

**M-0 closure (OD-21) requires all of the above plus:**
- [ ] All Gate A work packages (A1–A7) Accepted with evidence
- [ ] F-001 through F-031 all have owner disposition
- [ ] Independent cryptographer review completed in writing
- [ ] Owner formally records M-0 closure

---

## 10. Next Review Point

When all Gate A work packages are Accepted with evidence, the human project owner reviews this register and records M-0 closure separately from explicit M-1 implementation authorization.

---

## 9. WP-5 Findings Classification (A/B/C)

Each finding has exactly one primary classification. A finding moved to a later milestone is recorded as **deferred**, not resolved — its specific implementation dependency and required acceptance evidence are recorded below.

| Classification | Meaning |
|----------------|---------|
| **A — Must clear before first code** | Essential security, product or architecture decision that would make early implementation unsafe or likely to be discarded |
| **B — Must clear before relevant feature** | Can be deferred, but must be resolved before the affected feature or subsystem starts |
| **C — Incremental / later** | Documentation cleanup, implementation evidence, extended testing and non-blocking improvements |

### 9.1 Classification table

| Finding | Class | Prerequisite / Milestone Dependency | Disposition |
|---------|-------|-------------------------------------|-------------|
| F-001 | A | Protocol selection + independent review — M-0 Gate A | Open — owner and reviewer disposition pending |
| F-002 | B | Record reviewed retirement of legacy vectors after F-001 | Open |
| F-003 | B | Record reviewed retirement of legacy directional-state defects after F-001 | Open |
| F-004 | B | Record reviewed retirement of legacy transcript defects after F-001 | Open |
| F-005 | B | Record reviewed retirement of legacy ratchet and replace with selected protocol state | Open |
| F-006 | A | Wire frame authentication contract — M-0 Gate A | Open |
| F-007 | A | SESSION_INIT phase + canonical encoding — M-0 Gate A | Open |
| F-008 | A | Identity vs device key roles — M-0 Gate A | Open |
| F-009 | A | Certificate/TLS profile — M-0 Gate A | Open |
| F-010 | B | Claim no anti-rollback protection now; decide and verify a mechanism before any recovery/restore feature | Open — mechanism decision deferred |
| F-011 | A | Record the first-release exclusion and future readable-history goal; defer detailed policy and implementation until a later recovery feature | Open — owner direction recorded; detailed R-22 policy deferred |
| F-012 | A | Record the owner-directed first-release exclusion and defer detailed design until before a later recovery feature | Open — owner direction recorded; design deferred |
| F-013 | A | Minimum secure first-release wire contract — M-0 Gate A | Open |
| F-014 | A | Canonical field encoding/signature preimage — M-0 Gate A | Open |
| F-015 | A | Mutual approval outbox atomicity — M-0 Gate A | Open |
| F-016 | A | Revocation scopes — M-0 Gate A | Open |
| F-017 | C | Consolidated into F-009 — no independent blocker | Consolidated |
| F-018 | B | Android local-network/target behavior — before first-release local transport and permission implementation | Open — platform evidence pending |
| F-019 | B | Dependency/toolchain verification — before Gradle/build adoption (Gate B), not before Gate A | Open |
| F-020 | B | Executable test plans — before each feature implementation; actual results during implementation | Open |
| F-021 | A | Message/control ID semantics — M-0 Gate A | Open |
| F-022 | B | Delivery state terminology — before messaging delivery-state implementation | Accepted |
| F-023 | A | Accepted architecture contracts + authenticated-channel boundary — M-0 Gate A | Open |
| F-024 | B | Database schema v1 — before database implementation (Gate B) | Open |
| F-025 | C | Traceability/evidence maintenance — incremental | Open |
| F-026 | C | Skill rule references — incremental | Open |
| F-027 | C | Skill rule references — incremental | Open |
| F-028 | C | Key-provider-neutral terminology — incremental | Open |
| F-029 | C | Delivery terminology — current normative wording verified | Accepted |
| F-030 | A | Register reconciliation — M-0 Gate A | Open |
| F-031 | A | Discovery privacy — before discovery identifiers exposed | Open |

### 9.2 Classification totals

| Class | Findings | Count |
|-------|----------|-------|
| A | F-001, F-006, F-007, F-008, F-009, F-011, F-012, F-013, F-014, F-015, F-016, F-021, F-023, F-030, F-031 | 15 |
| B | F-002, F-003, F-004, F-005, F-010, F-018, F-019, F-020, F-022, F-024 | 10 |
| C | F-017, F-025, F-026, F-027, F-028, F-029 | 6 |
| **Total** | **F-001–F-031** | **31** |

### 9.3 First-release scope (proposed, not owner-approved)

Suggested starting point for the first usable release:
- Local device discovery and connection
- Identity and mutual approval
- Secure one-to-one text messaging
- Offline message queue and delivery
- Basic contact and conversation management

Deferred to later milestones: groups, voice/video calling, large file transfer, internet P2P/relay, multi-device synchronization.

**Important:** A feature can be deferred, but its security boundary cannot be ignored when building the shared core that the feature will depend on.

### 9.4 F-011 / F-012 owner decision exception

F-011 and F-012 require an explicit owner decision at Gate A. Nadeem Abbas approved first-release backup/restore scope on 10 December 2026; the detailed mechanism remains evidence-gated. Contradictory recovery promises must not remain in the requirements.

---

## 12. WP-11 Owner Decision Execution and Governance Audit

Established against baseline `4a86272`. This section delivers five WP-11 deliverables: verification of ready-for-owner decisions, hidden dependency identification, formal approval record preparation (without making decisions), evidence-backed status establishment, and Gate A critical path recalculation.

**Important:** WP-11 prepares decision records and audit evidence. It does not make owner decisions. No decision is approved by this section. M-0 remains OPEN.

### 12.1 Deliverable 1 — Owner-decision readiness (updated 8 December 2026)

WP-10 identified 11 decisions that could proceed without expert review. The table reflects current owner directions and remaining acceptance evidence; a direction is not an evidence-backed approval or finding closure.

| OD ID | Finding | Verified ready? | Missing evidence (if any) | Notes |
|-------|---------|-----------------|---------------------------|-------|
| OD-5 | F-010 | Partially recorded | Mechanism decision deferred until before recovery/restore feature | No anti-rollback guarantee is claimed in the meantime |
| OD-6 | F-011 | Partially recorded | Exact future recovery policy deferred | Owner direction excludes first-release backup/restore and sets readable history as a future goal |
| OD-7 | F-012 | Partially recorded | Detailed recovery design and security review deferred | Owner direction excludes first-release backup/restore; no recovery mechanism is approved |
| OD-10 | F-015 | Yes | None | Independent of OD-1; mutual approval outbox atomicity |
| OD-11 | F-016 | Yes | None | Independent of OD-1; revocation scopes |
| OD-12 | F-018 | Partially recorded | Owner rationale and platform/permission evidence pending | Manual/QR discovery selected; local Wi-Fi/hotspot transport remains in scope |
| OD-14 | F-022 | Approved | No additional rationale supplied; terminology scan passed 8 Dec 2026 | Four user-visible states; Created remains internal |
| OD-15 | F-023 | Yes | None | Independent of OD-1; module architecture |
| OD-16 | F-030 | Yes | OD-15 must be complete first | Register reconciliation depends on architecture approval |
| OD-18 | D-001 onward | Yes | None | Current decision register review and individual evidence/disposition |
| OD-19 | D-021 | Yes | None | Dependency/toolchain compatibility |

**Verification conclusion:** All 11 decisions have documented options, acceptance criteria, and no hidden blockers beyond their listed dependencies. OD-16 has a dependency on OD-15 (architecture must be approved first). All others are independent.

### 12.2 Deliverable 2 — Hidden Dependency Identification

Cross-dependency check among the 11 ready-for-owner decisions:

| Decision | Apparent dependency | Hidden dependency found? | Resolution |
|----------|---------------------|--------------------------|------------|
| OD-5 | None | No | Truly independent |
| OD-6 | None | Indirect via OD-3 | Recovery mechanism key exportability depends on OD-3, but OD-6 decision itself (readable vs ciphertext-only) is independent |
| OD-7 | OD-1, OD-3 | No | Documented in WP-10 |
| OD-10 | None | No | Truly independent |
| OD-11 | None | No | Truly independent |
| OD-12 | None | No | Truly independent |
| OD-14 | None | No | Truly independent |
| OD-15 | None | No | Truly independent |
| OD-16 | OD-15 | Yes | Documented in WP-10; OD-15 must complete first |
| OD-18 | None | No | Truly independent |
| OD-19 | None | No | Truly independent |

**Hidden dependency finding:** OD-6's implementation (if readable history recovery is chosen) depends on OD-3's key exportability decision, but the OD-6 decision itself (the product promise) is independent. OD-16 depends on OD-15 being complete first. No other hidden dependencies found.

### 12.3 Deliverable 3 — Formal Approval Record Preparation

Formal approval record templates prepared (without making decisions):

**Approval record template (applies to all OD decisions):**

| Field | Content |
|-------|---------|
| Decision ID | OD-# |
| Finding(s) | F-### |
| Date | YYYY-MM-DD |
| Owner name | [Project owner] |
| Option selected | OD-#A / OD-#B / other |
| Rationale | [Recorded rationale] |
| Dependencies satisfied | [List of prerequisite OD IDs] |
| Acceptance evidence | [Reference to evidence artifact] |
| Owner signature/approval | [Recorded] |

**Per-decision approval records and current owner-direction status:**

| OD ID | Approval record / owner direction | Current record |
|-------|-------------------------|----------------|
| OD-5 | Direction recorded; mechanism decision deferred until before recovery/restore | Direction only |
| OD-6 | First-release backup/restore scope under consideration; readable-history promise and mechanism remain open | Scope under consideration; policy pending |
| OD-7 | First-release scope under consideration; archive/key/recovery details deferred pending independent review | Scope under consideration; design pending |
| OD-10 | Atomic persistence direction recorded; rationale and evidence pending | Direction only |
| OD-11 | “Single action” approved; typed target/scope interpretation remains open | Clarification pending |
| OD-12 | Manual/QR selected; rationale and permission evidence pending | Selection recorded |
| OD-14 | D-013 approved; terminology scan passed; no additional rationale supplied | Complete |
| OD-15 | D-010 architecture style approved; `02-System-Architecture.md` source map selected; detailed F-023 contracts remain open | Direction approved; contracts pending |
| OD-16 | Template ready (depends on OD-15) | No |
| OD-18 | Current decisions reviewed individually; evidence/clarification gaps remain | Partial |
| OD-19 | Incompatibility finding accepted; full D-021 decision and toolchain pending | Finding only |

At the WP-11 audit snapshot, no owner decisions had been recorded. Its empty-template status predates owner decisions recorded 8–10 December 2026; the historic status below must not override the current decision register.

### 12.4 Deliverable 4 — Evidence-Backed Status Establishment

Evidence-backed status for each of the 11 ready-for-owner decisions:

| OD ID | Current status | Evidence required for approval | Evidence currently present? |
|-------|----------------|--------------------------------|------------------------------|
| OD-5 | Owner direction recorded: defer mechanism decision until before recovery/restore; no guarantee meanwhile | Rationale + final mechanism/unsupported disposition before the feature + specification update | Partial; rationale and future feature decision pending |
| OD-6 | First-release backup/restore scope under consideration; exact promise and mechanism remain open | Rationale + R-22 policy + requirements/UX and review before implementation | Partial; detailed policy and independent review pending |
| OD-7 | First-release scope under consideration; detailed recovery design deferred | Reviewed key hierarchy/archive design and explicit implementation gate | Partial; design and independent review deferred |
| OD-10 | Owner selected atomic ACCEPTED + signed CONFIRM_RECEIVED outbox persistence before transmission | Rationale + formal approval + retry/retention/restart/quarantine specification + crash tests and review | Partial; rationale, details and evidence pending |
| OD-11 | Owner approved a “single revocation action”; target/scope semantics unresolved | Clarify single UI flow vs. protocol operation; formal typed target/issuer/signature definitions + offline propagation, queued/in-flight, replay and re-establishment contracts + tests and review | Partial; clarification and evidence pending |
| OD-12 | Owner selected manual/QR endpoint exchange; automatic discovery deferred; local Wi-Fi/hotspot remains | Rationale + official platform/permission evidence + requirements/test alignment | Partial; rationale and F-018 evidence pending |
| OD-14 | D-013 approved: four user-visible states; Created internal only | Owner approval/date + repository-wide terminology scan | Complete; no additional rationale supplied |
| OD-15 | D-010 architecture style approved; `02-System-Architecture.md` is source map; F-023 detailed contracts remain open | Rationale + contract evidence and cross-document alignment | Partial; architecture direction approved, detailed contracts pending |
| OD-16 | Prepared (blocked on OD-15) | Rationale + owner approval + date + cross-reference reconciliation | No |
| OD-18 | Owner approvals/preferences recorded in current register | Individual disposition for remaining choices; preserve D-014/D-015 open clarifications | Partial; protocol, key, primitive and toolchain evidence remains pending |
| OD-19 | Owner accepted incompatibility finding; replacement-toolchain preference recorded | Final D-021 disposition + compatible toolchain selection + dependency/license/security evidence | Partial; exact toolchain and dependency review pending |

**Status:** Owner approvals and directions are recorded for D-001 through D-018 and D-021/D-022 as applicable. Protocol, key, primitive, database implementation, toolchain and independent-review evidence remain incomplete. No entry is accepted solely because it appears in an owner preference or AI-generated document.

### 12.5 Deliverable 5 — Gate A Critical Path Recalculation

Recalculated Gate A critical path based on WP-10 decision dependencies and WP-11 verification:

**Critical path (sequential, all required):**

```
Stage A (Independent candidate evaluation) → OD-1 (Protocol selection) → OD-20 (Independent review Stage B) → OD-2 through OD-17 (Protocol-specific decisions) → OD-21 (M-0 closure)
```

**Parallel-track work (can proceed independently of OD-1):**
- OD-5, OD-6 and OD-7 directions are recorded; rationale/evidence or later-feature design remains outstanding.
- OD-10 direction is recorded: atomic ACCEPTED + signed CONFIRM_RECEIVED outbox persistence before transmission; rationale and contract evidence remain pending.
- OD-11 direction is recorded: separate local block, relationship, device and identity revocation operations; rationale and contract evidence remain pending.
- OD-12 scope is selected; rationale and local-network transport permission evidence remain outstanding.
- OD-14/D-013 is approved; terminology scan passed. No additional rationale supplied.
- OD-15 direction is recorded: reconcile `PROJECT-MAP.md` to `02-System-Architecture.md`; rationale, formal approval and architecture evidence remain pending.
- OD-16 (Register reconciliation, after OD-15)
- OD-18: Owner decisions from 8–10 December are recorded; evidence-gated entries require independent or compatibility disposition.
- OD-19 (Toolchain compatibility)

**Gate A work package status recalculation:**

| Work package | Decisions required | Status | Blocked by |
|--------------|-------------------|--------|------------|
| A1 | OD-1, OD-2, OD-8, OD-9, OD-13 | Open | Stage A, OD-1 |
| A2 | OD-3, OD-5, OD-6, OD-7, OD-10, OD-11 | Partially unblocked | OD-1, OD-3 |
| A3 | OD-4, OD-12, OD-17 | Open | OD-1 |
| A4 | OD-15 | Direction recorded; evidence open | Canonical graph, authenticated-channel boundary and M-1 contracts |
| A5 | OD-16 | Partially unblocked | OD-15 |
| A6 | OD-20 | Open | OD-1 |
| A7 | OD-18, OD-19, OD-21 | Open | OD-1 through OD-20 |

**Gate A critical path length:** 5 sequential blocks (Stage A → OD-1 → OD-20 → OD-2..17 → OD-21), plus 11 parallel-track decisions that can proceed independently.

**Recalculated readiness:** Gate A remains NOT READY. OD-1 is a root blocker for protocol-dependent work, and unresolved parallel decisions/evidence also block closure. A2 is only partially unblocked; A3 still lacks F-018 platform/permission evidence and protocol-dependent OD-17 review; A7 cannot close M-0 until all required decisions and evidence are complete.

### 12.6 WP-11 Audit Conclusion (historical snapshot)

The following statements record the status at the WP-11 audit snapshot, before the owner directions recorded on 8 December 2026:

1. **11 decisions ready for owner approval** — all verified, no hidden blockers beyond documented dependencies
2. **Hidden dependencies identified** — OD-16 depends on OD-15; OD-6 implementation depends on OD-3 (but OD-6 decision itself is independent)
3. **Formal approval records prepared** — all 11 templates ready, zero owner approvals recorded
4. **Evidence-backed status established** — all 11 are "Prepared" (not "Approved")
5. **Gate A critical path recalculated** — OD-1 remains the blocking root decision; 11 parallel-track decisions can proceed independently

**Current review update (10 December 2026):** Nadeem Abbas approved D-002, D-003, D-004, D-010, D-014, D-015, D-016 and D-018; earlier approvals remain separately recorded. Signal, primitive, key-provider and replacement-toolchain preferences remain evidence-gated. D-014 stable IDs conflict with rotating-ID privacy controls; D-015 target/scope meaning needs clarification. F-018 platform/permission evidence, independent review and compatible dependency evidence remain open. F-022 and F-029 are accepted based on the recorded terminology scan. Gate A remains NOT READY.

**WP-11 does not approve decisions.** Current owner decisions are listed in 00 and `decision-register.md`. D-014 stable later-discovery IDs conflict with rotating-ID privacy requirements; D-015 “single action” needs explicit target/scope clarification. Signal, key-provider, primitive and toolchain choices remain evidence-gated. F-022 and F-029 are accepted based on the recorded scan. OD-19 accepts only the D-021 incompatibility finding; the full decision remains Proposed. M-0 remains OPEN. Implementation remains frozen.

---

## 13. WP-12 Owner Decision Recommendations (Advisory Only)

Established against baseline `cbd7d2f`. This section documents engineering recommendations for the 11 owner decisions ready for approval. These are **advisory recommendations only** — not owner approvals. No decision is made by WP-12. M-0 remains OPEN.

**Status convention:** `RECOMMENDED` = engineering advisory; `OWNER_DIRECTION_RECORDED` = scope direction that is not a final design approval; `OWNER_APPROVED` = explicit project-owner approval.

### 13.1 Historical recommendation snapshot and current dispositions

The recommendations below were drafted before the 10 December 2026 owner decisions. Where they conflict with the current decision register, the approved direction in 00 and `decision-register.md` governs; unresolved semantics remain blocked and are not inferred.

| OD ID | Finding | Recommendation | Status | Reason |
|-------|---------|----------------|--------|--------|
| OD-5 | F-010 | Owner direction: defer mechanism selection until before recovery/restore; make no anti-rollback guarantee before then | OWNER_DIRECTION_RECORDED | Do not claim protection without a reviewed independent mechanism |
| OD-6 | F-011 | Owner indicated first-release backup/restore scope; detailed recovery promises and mechanism remain open | OWNER_DIRECTION_RECORDED | Independent review and R-22 policy required before implementation |
| OD-7 | F-012 | First-release scope under consideration; archive/key/UX details remain open | OWNER_DIRECTION_RECORDED | Defer mechanism until reviewed and explicitly authorized |
| OD-10 | F-015 | Owner selected atomic persistence of ACCEPTED + signed CONFIRM_RECEIVED outbox before transmission | OWNER_DIRECTION_RECORDED | Rationale, formal approval and contract evidence remain pending |
| OD-11 | F-016 | Owner approved a “single revocation action”; clarify typed target/scope semantics | OWNER_DIRECTION_RECORDED | Rationale, clarification and revocation contract evidence remain pending |
| OD-12 | F-018 | Owner selection: manual/QR endpoint exchange; local Wi-Fi/hotspot transport remains; automatic discovery deferred | OWNER_DIRECTION_RECORDED | Rationale not yet supplied; permission behavior still requires official evidence |
| OD-14 | F-022 | Owner approved four user-visible states; Created internal only | OWNER_APPROVED | Terminology scan passed 8 December 2026; no additional rationale supplied |
| OD-15 | F-023 | D-010 architecture style approved; `02-System-Architecture.md` is source map; F-023 detailed contracts remain open | OWNER_DIRECTION_RECORDED | Module contracts and security boundary still require acceptance |
| OD-16 | F-030 | A — Reconcile three documentation registers | RECOMMENDED | Blocked until OD-15 finalized |
| OD-18 | D-001 onward | Review each current entry and its evidence individually | RECOMMENDED | Not blanket approval; individual disposition required |
| OD-19 | D-021 | Owner accepted incompatibility finding only; replacement toolchain and full D-021 disposition pending | OWNER_DIRECTION_RECORDED | Full compatibility, dependency, license and security evidence remains open |

### 13.2 Important Conditions

**Condition 1 — OD-6 and OD-7 preserve message-history policy:**
- Backup/restore scope is approved for first release; implementation details remain pending.
- Readable-history recovery is a future-release goal only; no mechanism or guarantee is approved.
- Message keys remain memory-only and persisted ratchet state remains bounded unless later reviewed decisions change those constraints.
- Older same-device history can become unavailable.
- Do not introduce a recovery mechanism that silently contradicts these policies.

**Condition 2 — OD-10 atomic transaction (owner direction recorded; evidence pending):**
- Acceptance and signed confirmation outbox record cannot be committed independently
- Retry, retention, restart recovery, and quarantine behavior must have testable limits

**Condition 3 — OD-11 revocation scopes (owner direction recorded; evidence pending):**
- Four operations must not accidentally permit device-level revocation to be interpreted as identity-wide revocation

**Condition 4 — OD-15 and OD-16 sequencing:**
- OD-16 must remain blocked until OD-15 reconciled module architecture is finalized

**Condition 5 — OD-18 individual review:**
- Do not approve decisions as a group; each current entry needs individual review
- Later security decisions may have changed original assumptions

### 13.3 Decisions NOT Ready for Owner Approval

| OD ID | Finding | Blocked by | Required before owner approval |
|-------|---------|------------|--------------------------------|
| OD-1 | F-001 | None (root decision; requires Stage A milestone complete) | Independent Stage A candidate evaluation completed; written candidate comparison |
| OD-2 | F-002–F-005 | OD-1 | Protocol selection outcome |
| OD-3 | F-008 | OD-1 | Independent cryptographer review |
| OD-4 | F-009 | OD-1 | Security specialist review (recommended) |
| OD-8 | F-013 | OD-1 | Protocol-specific review |
| OD-9 | F-014 | OD-1 | Protocol-specific review |
| OD-13 | F-021 | OD-1 | Protocol-specific review |
| OD-17 | F-031 | OD-1 | Protocol-specific review |
| OD-20 | A6 | OD-1 | Stage B independent integration review of selected protocol completed and documented |

### 13.4 Gate A Critical Path with Recommendations

**Sequential critical path (all required):**
1. Stage A: Independent candidate evaluation commissioned and completed (reviewer commissioned, independence declaration signed, written candidate comparison obtained)
2. OD-1: Protocol selection (requires Stage A complete; remains subject to Stage B)
3. OD-20: Stage B independent integration review (requires OD-1)
4. OD-2 through OD-17: Protocol-specific decisions (require OD-1 and OD-20)
5. OD-21: M-0 closure (requires OD-1 through OD-20)

**Parallel-track status (independent of OD-1):**
- OD-5, OD-6 and OD-7: owner direction recorded; rationale/evidence or detailed design remains open.
- OD-12: scope selected; rationale and local-network transport permission evidence remain open.
- OD-14: D-013 approved; terminology scan passed. No additional rationale supplied.
- OD-10 and OD-11: owner directions are recorded, but rationale and supporting contract evidence remain pending.
- OD-15: owner direction is recorded; rationale and architecture evidence remain pending.
- OD-18: Owner decisions from 8–10 December are recorded; evidence-gated protocol, key, primitive and toolchain entries remain pending disposition.
- OD-19: incompatibility finding accepted only; full D-021 disposition and toolchain selection remain pending.
- OD-16: follows OD-15.

**Gate A readiness:** NOT READY. OD-1 remains a root blocker. The outstanding parallel-track decisions and evidence are additional blockers; A1/A2/A3/A6 cannot be accepted until their applicable evidence is complete, and A7 cannot close M-0 until all required work packages are accepted.

### 13.5 Evidence Required When Owner Approves

Each owner approval must record:
| Field | Content |
|-------|---------|
| Decision ID | OD-# |
| Date | YYYY-MM-DD |
| Owner | [Project owner name] |
| Option selected | OD-#A / OD-#B / OD-#C |
| Rationale | [Recorded rationale] |
| Dependencies satisfied | [List of prerequisite OD IDs] |
| Acceptance evidence | [Reference to evidence artifact] |
| Status | OWNER_APPROVED |

**No decision is OWNER_APPROVED by WP-12.** All 11 recommendations carry RECOMMENDED status only, awaiting explicit project-owner action.

---

## 14. Next Review Point

When all Gate A work packages are Accepted with evidence, the human project owner reviews this register and records M-0 closure separately from explicit M-1 implementation authorization.

---


