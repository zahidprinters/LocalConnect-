# F-001: Cryptographic Protocol Decision — Evidence Analysis

**Finding ID:** F-001  
**Severity:** Critical (M-0 blocker)  
**Blocking milestone:** M-0  
**File:** `04-Identity-Trust-and-Security-Protocol.md`, `03a-Wire-Protocol.md`, `dependency-register.md`  
**Status:** Open — awaiting independent cryptographer review  
**Required reviewer/approver:** Qualified cryptography specialist (independent, external to project) + Human project owner  
**Evidence of resolution:** This document + updated `04-Identity-Trust-and-Security-Protocol.md` + updated `03a-Wire-Protocol.md` + updated `dependency-register.md` + written security review report

---

## 1. Decision Required

LocalConnect needs a cryptographic protocol for:
- One-to-one encrypted messaging between two devices
- Group encrypted messaging (future milestone)
- Identity authentication and key exchange
- Offline message queuing and delivery
- Device replacement and key rotation

**M-0 gate:** No implementation code may be written until this decision is documented, reviewed, and approved.

**Current state:** Legacy documents contain an unreviewed custom X3DH-derived/Double-Ratchet-derived proposal. It is historical, non-normative and not selectable; no protocol has been chosen.

---

## 2. Options Evaluated

### Option A: MLS (RFC 9420) — established IETF standard protocol

**Status:** Established protocol candidate for Stage A evaluation; NOT selected or approved
**Historical observation:** Previous research identified mls-kmp v1.3.0 (MIT license, Kotlin Multiplatform) as a potential implementation library. Version, license compatibility, and Android/JDK compatibility are unverified historical observations requiring fresh verification before any candidate is approved.

**Architecture note:** MLS is NOT X3DH or Double Ratchet. It is a distinct IETF standard (RFC 9420) using:
- HPKE for encryption
- TreeKEM for group key management
- MLS key schedule
- Secret tree for member encryption
- Proposals, Commits, and Welcome messages
- Epoch-based group state

Any one-to-one use of MLS must be evaluated against the requirements and the selected profile; no one-to-one mapping is assumed. MLS is distinct from X3DH and Signal's Double Ratchet.

**Advantages:**
- IETF standard (RFC 9420) — designed for asynchronous group messaging
- The standard specifies forward-secrecy and post-compromise properties; assess their applicability and profile during Stage A

**Disadvantages / Risks:**
- Library maturity — requires independent security audit evidence
- Version/build uncertainty — requires fresh verification against current releases
- Policy defaults — protocol application policy is permissive by default and must be supplied by the application
- Application responsibilities — protocol does not handle device discovery, identity verification, connection approval, or message transport. LocalConnect must implement these separately.
- Wire protocol impact — protocol uses key package, welcome, proposals, commits, and application messages — NOT LocalConnect's current INVITATION/SESSION_INIT/MESSAGE frames. Wire protocol must be redesigned.

---

### Option B: Signal X3DH + Double Ratchet — established secure messaging protocol

**Status:** Established protocol candidate for Stage A evaluation; NOT selected or approved.
**Historical observation:** Previous research identified libsignal-android v0.86.5 (AGPLv3) as a potential implementation library. License compatibility with the owner/legal-approved distribution scope, JDK version requirements, and Android build-toolchain compatibility are unverified historical observations requiring fresh verification before any candidate is approved.

---

### Not a protocol candidate: cryptographic primitives + custom construction

**Status:** Not eligible for protocol selection. Primitive libraries may be evaluated only as implementation dependencies for an independently selected established protocol; custom protocol construction is prohibited by current governance.
**Historical observation:** Previous research identified libsodium 1.0.18 (ISC license) as a potential primitive library. Version, license compatibility, and Android/JDK compatibility are unverified historical observations requiring fresh verification before any candidate is approved.

**Advantages:**
- License compatibility requires verification with selected primitives library
- Well-established, audited cryptographic primitives

**Disadvantages:**
- **Primitives only, not a protocol** — LocalConnect would still need to design and implement protocol construction
- **Custom protocol construction violates Rule 4 and is not an eligible protocol option.** Independent review does not convert it into an eligible candidate.
- More integration work (JNI wrappers, native builds for multiple ABIs)
- No group messaging support out of the box

---

### Historical material: current custom X3DH-derived protocol — NOT selectable

**Status:** Historical only — NOT selectable, NOT approved, NOT production-ready
**Historical observation:** Documented in `04-Identity-Trust-and-Security-Protocol.md`. Custom X3DH-derived key establishment and Double Ratchet-derived message encryption. This custom protocol has **not** been reviewed by an independent cryptographer and is **NOT** ready for implementation.

**Disadvantages:**
- **Violates Rule 4** (never invent cryptography) without independent review
- Test vectors are placeholders — cannot verify correctness
- No external audit of the construction
- Directional chain key mismatch previously identified (now corrected in docs but unverified)
- Undefined EK_B_public in session transcript
- Incomplete Double Ratchet procedure (fresh ephemeral key generation not specified)

**Decision:** Must not be implemented or selected. Independent review does not make the historical construction eligible under current governance.

---

## 3. Candidate Comparison Matrix (established protocols only)

This is a comparison framework, not a selection or approval. Add a protocol only after Stage A confirms it is an established, maintained protocol candidate. Primitive libraries are evaluated separately as implementations of a selected protocol; primitives alone are not protocol options.

| Criterion | MLS (RFC 9420) candidate | Signal X3DH + Double Ratchet candidate | Additional established protocol (if identified) |
|-----------|--------------------------|----------------------------------------|--------------------------------------------------|
| Protocol status | Established standard; suitability and profile require review | Established protocol; suitability and profile require review | Must be verified from primary sources |
| Implementation/library | Not selected | Not selected | Not selected |
| License compatibility | Requires exact library/version review | Requires exact library/version review | Requires exact library/version review |
| Android/JDK compatibility | Requires verification | Requires verification | Requires verification |
| One-to-one and group fit | Assess against requirements; do not assume one-to-one is a two-member group | Assess one-to-one fit and separate group requirements | Assess against requirements |
| Independent review | Required for selected integration | Required for selected integration | Required for selected integration |
| Decision status | Candidate only | Candidate only | Candidate only |

The current custom construction and primitive-plus-custom construction are excluded from this matrix and from OD-1.

---


## 4. Recommendation

**Do not commit to any protocol yet.** The following work must be completed before F-001 can be accepted:

### Immediate actions (documentation only, no code):

1. **Commission independent reviewer**
   - Identify a qualified independent cryptography specialist (see Sections 11–12)
   - Reviewer evaluates established protocol candidates neutrally against R-SEC-1 through R-SEC-20
   - Reviewer documents security properties, limitations, suitability, and evidence gaps
   - Reviewer does NOT select the protocol on the owner's behalf

2. **OD-1 — Owner protocol selection**
   - Owner reviews the independent candidate comparison
   - Owner makes and documents the protocol decision
   - Selection remains subject to successful integration review

3. **Stage B — Independent integration review**
   - Reviewer examines the selected protocol's actual proposed integration
   - Reviewer assesses security assumptions, protocol configuration, and application integration
   - Findings must be resolved or formally dispositioned before F-001 can close

4. **Protocol architecture documentation**
   - Document the chosen protocol's message types, state machine, and key lifecycle
   - Resolve identity/device credential roles under F-008 without treating historical key labels as approved
   - Preserve mutual approval independent of protocol membership
   - Define how both users explicitly accept before protocol membership and application messaging

5. **Wire protocol redesign**
   - Replace custom X3DH/SESSION_INIT assumptions with selected protocol's message flow
   - Define wire format, authentication, version negotiation

6. **Update authoritative documents**
   - Update `04-Identity-Trust-and-Security-Protocol.md` with selected protocol's authoritative behavior
   - Update `03a-Wire-Protocol.md` with new message format
   - Update `dependency-register.md` with approved dependency (after protocol selection)
   - Record decision and evidence in F-001

---

## 5. M-0 Exit Criteria for F-001

- [ ] Cryptographic protocol selected from evaluated options through Stage A independent evaluation
- [ ] Owner protocol decision (OD-1) recorded with rationale and date
- [ ] Independent cryptographer review of selected protocol integration completed and documented (OD-20)
- [ ] All R-SEC requirements assessed; evidence ownership classified (cryptographer vs. application vs. legal vs. owner)
- [ ] `04-Identity-Trust-and-Security-Protocol.md` updated with selected protocol's authoritative behavior
- [ ] `03a-Wire-Protocol.md` updated with new message format
- [ ] `dependency-register.md` updated with approved dependency
- [ ] Mutual approval workflow documented as separate from protocol membership
- [ ] Human project owner approval recorded

---

## 7. WP-7 Decision Preparation Record (documentation only)

Established against baseline `30e229f`. This section prepares the evidence for the cryptographic protocol decision; it does not select, approve, or implement any protocol.

### 7.1 Candidates under evaluation

| Option | Protocol | Library | License | Status | Key considerations |
|--------|----------|---------|---------|--------|-------------------|
| A | MLS (RFC 9420) | Per OD-1 selection | Requires verification | Candidate — NOT approved | Library maturity, independent audit evidence, compatibility verification required |
| B | Signal X3DH + Double Ratchet | Per OD-1 selection | Requires verification | Candidate — NOT approved | License compatibility, JDK version, native toolchain costs |
| C | Additional established protocol identified during Stage A | Per OD-1 selection | Requires verification | Candidate — NOT approved | Must be a protocol, not a primitive set or custom construction |

### 7.2 Independent cryptographer review requirements

The independent cryptography specialist must review the following before F-001 can be accepted:

1. **Protocol construction:** The actual protocol construction, key lifecycle, and security properties — not merely algorithm candidates.
2. **Library integration:** How the selected library integrates with LocalConnect's identity model, device keys, and mutual approval workflow.
3. **Threat model coverage:** Documents 02, 03, 03a, 04, 04a, 09, 12 — all security-sensitive changes.
4. **Forward secrecy and post-compromise security:** Verified against the actual protocol construction, not assumed from algorithm choices.
5. **Prekey handling:** Atomic prekey reservation, consumption, duplicate handling, and replenishment.
6. **Session binding:** Transcript authentication, canonical encoding, and signature preimage.
7. **Reviewer qualifications:** Written reviewer identity, qualification, and scope must be recorded.

### 7.3 Dependent documents requiring correction

The following documents must be updated after F-001 protocol selection (not before):

| Document | Required change | Trigger |
|----------|----------------|---------|
| `04-Identity-Trust-and-Security-Protocol.md` | Replace custom X3DH/Double Ratchet specification with selected protocol's authoritative behavior and integration contract | F-001 owner decision + independent review |
| `03a-Wire-Protocol.md` | Replace custom frame/payload proposals with selected protocol's message flow; define serialization format | F-001 owner decision + independent review |
| `dependency-register.md` | Add approved cryptographic dependency with pinned version, license, and compatibility evidence | F-001 owner decision |
| `04a-Mutual-Approval-State-Machine.md` | Document mutual approval as separate from protocol membership | F-001 owner decision |

### 7.4 Decision report template (to be completed by owner + reviewer)

The following must be recorded in writing before F-001 is accepted:

- [ ] Protocol selected: Option A / B / C (all options remain unapproved until owner decision and required reviews)
- [ ] Library name and pinned version
- [ ] License compatibility confirmed and documented
- [ ] Independent cryptographer review completed (written report attached)
- [ ] Reviewer identity, qualification, and scope recorded
- [ ] Human project owner approval recorded with date
- [ ] Wire protocol redesign specified for selected protocol
- [ ] Mutual approval documented as separate from protocol membership

### 7.5 Verification: no protocol silently approved

- [ ] No protocol described as "complete and self-contained" or "implementation-ready"
- [ ] No placeholder test vectors treated as valid acceptance evidence
- [ ] No custom ratchet procedure repaired piecemeal
- [ ] All options marked "NOT approved" unless explicitly owner-approved with reviewer evidence
- [ ] Rule 4 (never invent cryptography) not circumvented

---

## 8. WP-8 Independent Security Review Readiness — Evidence Package

Established against baseline `71052d1`. This section prepares a reviewer-ready evidence package for the independent cryptography specialist. Preparing for review is not the same as completing review.

### 8.1 Evidence package completeness audit

Each item below must exist as a concrete document, record, or artifact before the independent reviewer can evaluate F-001.

| # | Evidence item | Source document | Status | Required before independent review? |
|---|---------------|-----------------|--------|-------------------------------------|
| E-1 | Protocol candidate comparison matrix | F-001 section 3 | Documented | Yes |
| E-2 | Compare exact dependency licenses against the owner/legal-approved distribution scope (unresolved) | F-001 sections 2-3, dependency-register.md | Historical notes only; unverified | Yes |
| E-3 | Library version pinning | F-001 section 2 | Documented (unverified) | Yes |
| E-4 | Build toolchain compatibility | dependency-register.md section 16 | Documented (incompatible current) | Yes |
| E-5 | Selected protocol specification | None — pending F-001 owner decision | Missing | Yes |
| E-6 | Test vectors for selected protocol | None — pending protocol selection | Missing | Yes |
| E-7 | Wire protocol message format for selected protocol | 03a-Wire-Protocol.md (draft, protocol-agnostic) | Missing | Yes |
| E-8 | Identity/device key lifecycle document | 04-Identity-Trust-and-Security-Protocol.md | Missing | Yes |
| E-9 | Mutual approval workflow separate from protocol membership | 04a-Mutual-Approval-State-Machine.md | Documented | Yes |
| E-10 | Independent cryptographer review report | None — not yet commissioned | Missing | Yes |
| E-11 | Reviewer identity, qualification, scope record | None — not yet defined | Missing | Yes |
| E-12 | Owner protocol decision with rationale and date | None — not yet recorded | Missing | Yes |
| E-13 | Security properties and limits statement | None — pending protocol selection | Missing | Yes |
| E-14 | Protocol-specific interoperability evidence | None — pending protocol selection | Missing | Yes |

### 8.2 Missing evidence summary

The following evidence items are missing and must be created before independent review:

| Item | Description | Blocker |
|------|-------------|---------|
| E-5 | Selected protocol specification — no protocol has been selected; eligible established candidates remain unapproved | F-001 owner decision |
| E-6 | Test vectors — placeholder vectors exist in 04-Identity-Trust-and-Security-Protocol.md but are invalid for any selected protocol | Protocol selection required first |
| E-7 | Wire protocol message format — 03a-Wire-Protocol.md contains protocol-agnostic draft only | Protocol selection required first |
| E-8 | Identity/device key lifecycle — pending protocol selection | Protocol selection required first |
| E-10 | Independent review report — reviewer not yet commissioned | WP-8 completeness |
| E-11 | Reviewer qualifications — no reviewer identity or qualification criteria defined | WP-8 definition |
| E-12 | Owner decision — no protocol selection recorded by owner | Owner action |
| E-13 | Security properties statement — pending protocol selection | Protocol selection required first |
| E-14 | Interoperability evidence — pending protocol selection | Protocol selection required first |

### 8.3 Reviewer independence and qualification criteria

The independent cryptography specialist must satisfy all of the following:

1. **Independence:** Not affiliated with LocalConnect project maintainers, contributors, or sponsoring organization. No financial or employment relationship with any candidate library vendor.
2. **Qualification:** Demonstrated expertise in cryptographic protocol design, analysis, and implementation (published research, prior security reviews, or recognized credentials in applied cryptography).
3. **Scope:** Written agreement covering documents 02, 03, 03a, 04, 04a, 09, 12 and F-001-Cryptographic-Protocol-Decision.md.
4. **Deliverable:** Written review report covering protocol construction, key lifecycle, security properties, forward secrecy, post-compromise security, prekey handling, session binding, and limitations.
5. **No AI substitution:** AI review is not a substitute for qualified human review (Rule 7 / M-0-CLOSURE-PLAN.md A6).

### 8.4 Reproducible verification requirements

For the selected protocol, the following must be reproducible by the reviewer:

| Verification | Required artifact |
|--------------|-------------------|
| Protocol construction matches selected specification | Updated 04-Identity-Trust-and-Security-Protocol.md |
| Wire format is unambiguous | Updated 03a-Wire-Protocol.md |
| Library version is pinned and verified | dependency-register.md entry |
| License compatibility confirmed | Legal review record |
| Test vectors are valid | Computed vectors for selected protocol |
| Mutual approval is separate from protocol membership | 04a-Mutual-Approval-State-Machine.md |

### 8.5 Evidence needed before F-001 can close

The following must be complete and recorded before F-001 transitions from Open to Accepted:

1. Owner records protocol selection with rationale and date (E-12)
2. Independent cryptographer completes written review (E-10)
3. Reviewer qualifications recorded (E-11)
4. Selected protocol specification documented in 04 (E-5)
5. Wire protocol message format documented in 03a (E-7)
6. Approved dependency with pinned version in dependency-register.md (E-3)
7. License compatibility documented (E-2)
8. Mutual approval documented as separate from protocol membership (E-9)
9. Human project owner approval recorded (E-12)
10. All verification artifacts reproducible (E-13, E-14)

### 8.6 Documents affected by protocol selection

| Document | Change required | Trigger |
|----------|----------------|---------|
| `04-Identity-Trust-and-Security-Protocol.md` | Replace custom X3DH/Double Ratchet with selected protocol's authoritative behavior | F-001 owner decision + independent review |
| `03a-Wire-Protocol.md` | Replace protocol-agnostic draft with selected protocol's message flow and serialization | F-001 owner decision + independent review |
| `dependency-register.md` | Add approved cryptographic dependency with pinned version, license, compatibility evidence | F-001 owner decision |
| `04a-Mutual-Approval-State-Machine.md` | Document mutual approval as separate from protocol membership | F-001 owner decision |
| `M-0-CLOSURE-PLAN.md` | Record F-001 disposition and evidence references | F-001 acceptance |

---

## 9. WP-13 Cryptographic Protocol Selection and Independent Review Commissioning Preparation

Established against baseline `65cbf94`. This section prepares the technical requirements, reviewer commissioning, and evidence package for F-001 protocol selection. It does not select a protocol, commission a reviewer, or approve any implementation.

### 9.1 Technical Requirements for F-001

The selected protocol must satisfy all of the following requirements:

| Requirement ID | Requirement | Source | Priority |
|----------------|-------------|--------|----------|
| R-SEC-1 | End-to-end encryption for one-to-one messaging | R-02 | Must |
| R-SEC-2 | Forward secrecy for past messages | 12-Threat-Model S-03 | Must |
| R-SEC-3 | Post-compromise security for future messages | 12-Threat-Model S-03 | Must |
| R-SEC-4 | Mutual approval independent of protocol membership | F-001 section 4, item 4 | Must |
| R-SEC-5 | Evaluate protocol integration against the owner-approved identity/device credential model | F-008 | Must evaluate |
| R-SEC-6 | Evaluate provider, hardware backing and key-exportability constraints; none are preselected | F-008 | Must evaluate |
| R-SEC-7 | Evaluate identity recovery/export only after owner-approved recovery policy; no exportability model is preselected | F-008/J-01 | Must evaluate |
| R-SEC-8 | Authentication of all handshake messages | 04a | Must |
| R-SEC-9 | Replay protection using the selected protocol and approved application boundary; no nonce/timestamp format is preselected | 04a/F-001 | Must |
| R-SEC-10 | Deterministic simultaneous invitation handling | 04a | Must |
| R-SEC-11 | Distinct revocation scopes (block/relationship/device/identity) | 04a | Must |
| R-SEC-12 | Atomic outbox persistence for mutual approval | F-015 | Must |
| R-SEC-13 | Offline message queue with delivery state tracking | J-06 | Must |
| R-SEC-14 | No mandatory central messaging server | R-03 | Must |
| R-SEC-15 | Android compatibility | dependency-register | Must |
| R-SEC-16 | License compatibility with the owner/legal-approved distribution scope; project license scope is unresolved | F-001/dependency-register | Must |
| R-SEC-17 | Independent cryptographer review before implementation | A6 | Must |
| R-SEC-18 | Group messaging support (future milestone) | R-12 | Should |
| R-SEC-19 | Key rotation on compromise or device replacement | 04a | Should |
| R-SEC-20 | Document anti-rollback limits accurately; this is not a protocol selection criterion | F-010, S-04 | Should |

### 9.2 Candidate Comparison Against Requirements

| Requirement | Option A: MLS (RFC 9420) candidate | Option B: Signal X3DH + Double Ratchet candidate | Option C: Additional established protocol (conditional, only if Stage A identifies one) |
|-------------|--------------------------|----------------------------------------|--------------------------------|
| R-SEC-1 E2E messaging | Assess from protocol specification and implementation evidence | Assess from protocol specification and implementation evidence | Assess from protocol specification and implementation evidence |
| R-SEC-2 Forward secrecy | Verify applicable guarantees and profile | Verify applicable guarantees and profile | Verify applicable guarantees and profile |
| R-SEC-3 Post-compromise security | Verify applicable guarantees and profile | Verify applicable guarantees and profile | Verify applicable guarantees and profile |
| R-SEC-4 Mutual approval separate | Application layer | Application layer | Application layer |
| R-SEC-5 Identity vs device credential model | Assess integration after owner decision | Assess integration after owner decision | Assess integration after owner decision |
| R-SEC-6 Provider and key-exportability constraints | Document options; no provider/model selected | Document options; no provider/model selected | Document options; no provider/model selected |
| R-SEC-7 Identity recovery/export | Follow owner-approved recovery policy, if any | Follow owner-approved recovery policy, if any | Follow owner-approved recovery policy, if any |
| R-SEC-8 Handshake authentication | Verify protocol and credential profile | Verify protocol and credential profile | Verify protocol and credential profile |
| R-SEC-9 Replay protection | Verify protocol and application boundary | Verify protocol and application boundary | Verify protocol and application boundary |
| R-SEC-10 Simultaneous invitations | Application-layer behavior to define | Application-layer behavior to define | Application-layer behavior to define |
| R-SEC-11 Distinct revocation scopes | Application-layer behavior to define | Application-layer behavior to define | Application-layer behavior to define |
| R-SEC-12 Atomic outbox | Application layer | Application layer | Application layer |
| R-SEC-13 Offline queue | Application layer | Application layer | Application layer |
| R-SEC-14 No central server | Assess protocol/implementation constraints | Assess protocol/implementation constraints | Assess protocol/implementation constraints |
| R-SEC-15 Android compatibility | Requires verification | Requires verification | Requires verification |
| R-SEC-16 License compatibility | Requires owner/legal scope and exact-library verification | Requires owner/legal scope and exact-library verification | Requires owner/legal scope and exact-library verification |
| R-SEC-17 Independent review before implementation | Required | Required | Required |
| R-SEC-18 Group messaging (future) | Assess suitability | Assess suitability | Assess suitability |
| R-SEC-19 Key rotation | Verify protocol and integration requirements | Verify protocol and integration requirements | Verify protocol and integration requirements |
| R-SEC-20 Anti-rollback | Application/storage concern; document unsupported guarantees | Application/storage concern; document unsupported guarantees | Application/storage concern; document unsupported guarantees |

**Key findings:**
- No candidate has been assessed against every requirement; no conclusion is recorded
- All candidates require independent verification before selection
- Option C is an additional established protocol candidate only if Stage A identifies one
- Primitive-plus-custom and the historical LocalConnect construction are excluded from selection

### 9.3 Independent Cryptographic Reviewer Commissioning

The following must be prepared before commissioning a reviewer:

| Item | Description | Status |
|------|-------------|--------|
| Reviewer qualifications | Demonstrated expertise in cryptographic protocol design, analysis, and implementation | Not defined |
| Reviewer independence | Not affiliated with LocalConnect maintainers, contributors, or candidate library vendors | Not verified |
| Review scope | Documents 02, 03, 03a, 04, 04a, 09, 12 and F-001-Cryptographic-Protocol-Decision.md | Defined |
| Review deliverable | Written report covering protocol construction, key lifecycle, security properties, forward secrecy, post-compromise security, prekey handling, session binding, limitations | Not defined |
| Review timeline | Not established | Not defined |
| No AI substitution | AI review is not a substitute for qualified human review (Rule 7 / A6) | Documented |

### 9.4 Formal Review Scope and Deliverables Agreement

The following agreement template must be executed with the independent reviewer before F-001 can be accepted:

**Parties:** LocalConnect project owner and independent cryptography specialist

**Scope:**
1. Review of the selected cryptographic protocol construction
2. Review of key lifecycle (generation, storage, exchange, rotation, backup, revocation)
3. Review of security properties (forward secrecy, post-compromise security, authentication)
4. Review of threat model coverage (documents 02, 03, 03a, 04, 04a, 09, 12)
5. Review of mutual approval independence from protocol membership
6. Review of wire protocol message format and serialization

**Deliverables:**
1. Written review report (dated, signed)
2. Reviewer qualification and independence statement
3. List of security properties verified and limitations identified
4. Recommended changes or rejection with rationale

**Review criteria:**
- Protocol must satisfy R-SEC-1 through R-SEC-20 (or document acceptable deviations)
- No custom cryptographic algorithm construction without expert review (Rule 4)
- Exact license compatibility must be confirmed against the owner/legal-approved distribution scope
- Android/toolchain compatibility must be verified against current releases

### 9.5 Required Protocol Specifications, Test Vectors, and Threat-Model Evidence

The following must exist before independent review can evaluate F-001:

| Evidence ID | Description | Source document | Status |
|-------------|-------------|-----------------|--------|
| EV-1 | Selected protocol specification | 04-Identity-Trust-and-Security-Protocol.md | Missing — pending OD-1 |
| EV-2 | Wire protocol message format | 03a-Wire-Protocol.md | Missing — pending OD-1 |
| EV-3 | Test vectors for selected protocol | None — pending protocol selection | Missing — pending OD-1 |
| EV-4 | Identity/device key lifecycle | 04-Identity-Trust-and-Security-Protocol.md | Missing — pending OD-1 |
| EV-5 | Mutual approval workflow separate from protocol membership | 04a-Mutual-Approval-State-Machine.md | Documented |
| EV-6 | Threat model coverage | 12-Threat-Model-and-Security-Review.md | Documented |
| EV-7 | Certificate/TLS profile | 03-Network-and-Transport-Architecture.md | Missing — pending OD-1 |
| EV-8 | Anti-rollback documentation | 09-Database-and-Data-Lifecycle.md | Missing — pending OD-5 |
| EV-9 | Recovery design documentation | 09-Database-and-Data-Lifecycle.md | Missing — pending OD-7 |

### 9.6 Evidence-Based Protocol Selection Guidance (Not Approval)

Based on the requirements comparison and evidence audit, the following guidance is documented for owner consideration:

**No protocol is preselected.** The independent reviewer (Stage A) will evaluate eligible established protocol candidates neutrally against R-SEC-1 through R-SEC-20. The owner (OD-1) then makes and documents the protocol selection, subject to Stage B integration review. Primitive libraries and custom constructions are not selectable protocol candidates.

**Historical observations (unverified):**
- Previous research identified mls-kmp v1.3.0 (MIT license) as a potential MLS implementation library — version and compatibility unverified
- Previous research identified libsignal-android v0.86.5 (AGPLv3) as a potential Signal implementation library — license compatibility unverified
- Previous research identified libsodium 1.0.18 (ISC license) as a potential primitives library — version and compatibility unverified

All versions, licenses, and compatibility claims above are historical observations requiring fresh verification before any candidate is approved.

**Guidance:**
- No protocol described as "complete and self-contained" or "implementation-ready"
- No placeholder test vectors treated as valid acceptance evidence
- No custom ratchet procedure repaired piecemeal
- All options marked with qualification, not approval
- Rule 4 (never invent cryptography) not circumvented — custom protocol construction is NOT an approvable option under current governance
- Guidance clearly labeled as advisory, not owner decision

---

## 10. WP-14 Protocol Candidate Due Diligence Framework

Established against baseline `fe88898`. This section performs technical due diligence on established cryptographic protocol candidates. It produces a reproducible assessment framework, evidence references, unresolved questions, and an independent-review checklist. It does not approve any protocol, library, or implementation.

### 10.1 Due Diligence Scope

| Area | Assessment items | Required evidence |
|------|-----------------|-------------------|
| Protocol specification compliance | RFC conformance, ciphersuite support, key schedule | Protocol specification text, library documentation |
| Implementation maturity | Release history, version stability, maintenance cadence, issue resolution | Repository activity, release tags, commit history |
| Cryptographic primitives | Primitive algorithms, key sizes, modes of operation | Library source code, dependency declarations |
| Dependency provenance | Upstream libraries, transitive dependencies, supply-chain risk | Dependency lock files, SBOM if available |
| License and maintenance | License verification, active maintenance, contributor count | LICENSE file, repository activity, issue/PR metrics |
| Group messaging suitability | Protocol group creation, member add/remove, epoch rotation | Protocol API documentation, example code |
| One-to-one suitability | Two-member protocol group as degenerate case, performance overhead | Protocol documentation, benchmark data if available |
| Forward secrecy | Ratchet evolution, key deletion, post-compromise recovery | Protocol specification, implementation review |
| Post-compromise security | Self-healing after key compromise, epoch advancement | Protocol specification, implementation review |
| Interoperability | Cross-implementation compatibility, test vectors | Protocol test vectors, multiple implementation comparison |
| Integration risks | Custom construction needs, binding layer, memory safety | Protocol architecture documentation |
| Unresolved security assumptions | Trust model, identity verification, key transparency assumptions | Threat model analysis, security review findings |

### 10.2 Candidate-Specific Technical Questions

**For MLS (RFC 9420) candidates:**
- TreeKEM group key management implementation
- HPKE encryption usage
- Epoch-based group state handling
- KeyPackage, Welcome, Commit, application message flow
- Interoperability with OpenMLS, mls-rs, or other implementations

**For Signal X3DH + Double Ratchet candidates:**
- X3DH prekey exchange implementation
- Double Ratchet key evolution
- Session management for one-to-one messaging
- Prekey consumption and replenishment

**Legacy construction disposition (not a candidate):**
- Keep custom X3DH/Double-Ratchet-derived content as historical audit material only.
- Do not repair, implement, or seek a Rule 4 exception for this construction.
- Obtain qualified reviewer disposition that affected defects and vectors are retired or superseded by the selected established protocol.

### 10.3 Evidence References

| Evidence ID | Description | Location | Status |
|-------------|-------------|----------|--------|
| EV-RFC-1 | RFC 9420: The Messaging Layer Security Protocol | https://datatracker.ietf.org/doc/html/rfc9420 | Referenced |
| EV-RFC-2 | RFC 9750: The Messaging Layer Security (MLS) Architecture | https://datatracker.ietf.org/doc/html/rfc9750 | Referenced |
| EV-TEST-1 | Protocol test vectors | Protocol specification test suite | Referenced, not verified |

### 10.4 Unresolved Questions

| Question | Importance | Required before implementation? |
|----------|------------|---------------------------------|
| Is the selected library production-ready for Android? | High | Yes |
| Does the selected library support the project's JDK/Gradle/AGP versions? | High | Yes |
| Has the selected library undergone independent security audit? | Critical | Yes |
| What is the transitive dependency supply-chain risk? | Medium | Before M-1 dependency adoption |
| What are the performance characteristics for one-to-one messaging? | Medium | Before implementation |
| How does the selected protocol handle key compromise recovery? | High | Before implementation |
| What are the integration risks for LocalConnect's identity model? | High | Before implementation |
| Are protocol test vectors interoperable across implementations? | Medium | Before independent review |

### 10.5 Independent-Review Checklist

The independent cryptographer must verify:

- [ ] Protocol specification compliance against actual implementation
- [ ] Cryptographic primitive usage correctness
- [ ] Forward secrecy and post-compromise security in implementation
- [ ] Key schedule and state management correctness
- [ ] Trust model and identity verification assumptions
- [ ] Compromise recovery procedures
- [ ] Android/toolchain compatibility
- [ ] Exact license compatibility with owner/legal-approved distribution scope
- [ ] No custom cryptographic algorithm construction (Rule 4)
- [ ] Interoperability with other implementations of the same protocol
- [ ] Integration with LocalConnect's mutual approval workflow

### 10.6 Conclusion — Not an Approval

The protocol candidate under evaluation is a candidate worth investigating, not an approved security solution. Protocol compliance does not automatically establish that a particular library integration is secure or suitable for LocalConnect. The independent cryptographer must review the actual implementation before F-001 can be accepted.

This section does not select or approve any protocol. The owner makes OD-1 after Stage A candidate evaluation is complete; OD-1 remains subject to Stage B (OD-20) independent integration review before any implementation.

---


## 11. WP-15 Independent Cryptographer Engagement and Candidate Verification Preparation

Established against baseline `09ece49`. This section prepares the independent cryptographer engagement package for F-001 protocol selection. It prepares the engagement — it does not commission a reviewer, conduct an audit, or approve any implementation.

### 11.1 Engagement Package Overview

The engagement package must be complete before the project owner commissions an independent cryptography specialist. Each item below must exist as a concrete document, record, or artifact:

| Item | Description | Status |
|------|-------------|--------|
| Engagement scope | Documents and artifacts to be reviewed | Defined |
| Reviewer qualifications | Required expertise and experience | Defined |
| Independence declaration | Conflict-of-interest and affiliation statement | Template prepared |
| Evaluation environment | Reproducible protocol test setup specification | Defined |
| Library provenance | Exact version, source revision, license | Template prepared |
| Evidence request | Security evidence covering all 20 requirements | Defined |
| Acceptance criteria | Pass/fail criteria for reviewer evaluation | Defined |
| Rejection criteria | Conditions under which candidate is rejected | Defined |
| Report template | Written review report structure | Defined |

### 11.2 Reviewer Identification Criteria

The independent cryptographer must satisfy all of the following:

| Criterion | Description | Verification method |
|-----------|-------------|---------------------|
| Cryptographic expertise | Demonstrated expertise in cryptographic protocol design, analysis, and implementation | Published research, prior security reviews, or recognized credentials |
| Protocol expertise | Familiarity with established secure messaging protocols (e.g., MLS RFC 9420, Signal Double Ratchet), key schedule, key exchange | Prior publications or implementations |
| Applied cryptography | Experience with production cryptographic libraries and Android/Kotlin integration | Prior work history, code contributions |
| Independence | Not affiliated with LocalConnect maintainers, contributors, or candidate library vendors | Written declaration |
| No conflicts | No financial or employment relationship with any candidate protocol/library vendor | Written declaration |
| Availability | Able to complete review within project timeline | Calendar confirmation |

### 11.3 Independence and Conflict-of-Interest Declaration

The reviewer must sign a written declaration covering:

1. **No affiliation:** Not employed by, contracted to, or financially interested in LocalConnect project maintainers or sponsoring organization.
2. **No vendor relationship:** No financial or employment relationship with any candidate protocol/library vendor.
3. **No prior involvement:** Has not previously contributed to LocalConnect codebase, documentation, or design decisions.
4. **No future interest:** Will not derive financial benefit from LocalConnect's protocol selection decision.
5. **No AI substitution:** Reviewer personally performs the review; AI-assisted analysis is not a substitute for qualified human review (Rule 7 / A6).

### 11.4 Reproducible Protocol Evaluation Environment Specification

The following environment specification must be reproducible by the independent reviewer:

| Component | Specification | Status |
|-----------|---------------|--------|
| Operating system | Linux (Ubuntu 22.04 LTS or equivalent) | Template |
| JDK version | Per selected library requirements | Template |
| Kotlin version | Per selected library requirements | Template |
| Gradle version | Per selected library requirements | Template |
| AGP version | Per selected library requirements | Template |
| Android SDK | API 29 (minimum), API 36 (target), API 37 (compile) | Template |
| Selected protocol/library version | Exact version (or source revision) | Template pending OD-1 |
| Build system | Gradle Kotlin DSL | Template |
| Verification method | Build from source, run test suite, verify interoperability vectors | Template |

### 11.5 Library Provenance Verification

Before commissioning the reviewer, the following must be obtained and verified:

| Item | Required value | Verification method |
|------|----------------|---------------------|
| Library name | Selected library (per OD-1) | Repository URL |
| Version | Per OD-1 selection | Git tag, release artifacts |
| Source revision | Exact Git commit SHA | Git log, tag annotation |
| License | Per selected library | LICENSE file in repository |
| License compatibility | Per selected library license | Legal review record |
| Dependency versions | All transitive dependencies | Dependency lock file |
| Supply-chain signatures | Release signature verification | GPG signatures, checksums |

### 11.6 Security Evidence Request Covering All 20 Requirements

The reviewer must receive a structured evidence request covering every R-SEC requirement:

| Requirement ID | Requirement | Evidence requested from reviewer |
|----------------|-------------|----------------------------------|
| R-SEC-1 | E2E one-to-one messaging | Verify the selected protocol provides E2E encryption for pairwise communication |
| R-SEC-2 | Forward secrecy | Verify the selected protocol's applicable past-message protection and key lifecycle |
| R-SEC-3 | Post-compromise security | Verify applicable recovery properties and limitations as specified by the selected protocol |
| R-SEC-4 | Mutual approval separate | Verify protocol membership does not automatically grant communication permission |
| R-SEC-5 | Identity vs device credential model | Evaluate integration against the owner-approved model; none is selected |
| R-SEC-6 | Provider and key-exportability constraints | Identify options and limitations; no provider or exportability model is selected |
| R-SEC-7 | Identity recovery/export | Defer to the owner-approved recovery policy; no exportability model is selected |
| R-SEC-8 | Handshake authentication | Review signature verification on all handshake messages |
| R-SEC-9 | Replay protection | Review selected-protocol controls and the application boundary; do not assume nonce/timestamp fields |
| R-SEC-10 | Simultaneous invitations | Review application-layer behavior; do not assume protocol group semantics |
| R-SEC-11 | Distinct revocation scopes | Review block/relationship/device/identity revocation mapping |
| R-SEC-12 | Atomic outbox | Review application-layer outbox persistence (most protocols do not provide this) |
| R-SEC-13 | Offline queue | Review application-layer message queuing (most protocols do not provide this) |
| R-SEC-14 | No mandatory central messaging server | Assess whether the approved integration can preserve the product requirement; distinguish optional protocol services |
| R-SEC-15 | Android compatibility | Review Android/toolchain compatibility against current releases |
| R-SEC-16 | License compatibility | Verify exact dependency licenses against the owner/legal-approved distribution scope, which remains unresolved |
| R-SEC-17 | Independent review before impl | This review itself satisfies this requirement |
| R-SEC-18 | Group messaging (future) | Review protocol group creation, member add/remove, epoch rotation |
| R-SEC-19 | Key rotation | Review key rotation on compromise or device replacement |
| R-SEC-20 | Anti-rollback | Treat as an application/storage concern; document unsupported guarantees or independently verify a supported mechanism |

### 11.7 Rejection and Acceptance Criteria

**Acceptance criteria (all must be met):**

| Requirement | Acceptance evidence required from reviewer |
|-------------|-------------------------------------------|
| R-SEC-1 | E2E encryption verified for one-to-one messaging |
| R-SEC-2 | Applicable forward-secrecy properties and limitations verified against the selected protocol |
| R-SEC-3 | Applicable post-compromise recovery properties and limitations verified against the selected protocol |
| R-SEC-4 | Mutual approval verified as independent of protocol membership |
| R-SEC-5 | Integration assessed against the owner-approved identity/device credential model |
| R-SEC-6 | Provider and exportability constraints documented without presuming a provider or policy |
| R-SEC-7 | Recovery/export behavior matches the owner-approved policy, if any |
| R-SEC-8 | Authentication of all handshake messages verified |
| R-SEC-9 | Replay controls and application boundary verified without assuming a nonce/timestamp format |
| R-SEC-10 | Deterministic simultaneous invitation handling assessed as application behavior |
| R-SEC-11 | Distinct revocation scopes (block/relationship/device/identity) verified |
| R-SEC-12 | Atomic outbox persistence for mutual approval verified |
| R-SEC-13 | Offline message queue with delivery state tracking verified |
| R-SEC-14 | Product can preserve no mandatory central messaging server, with optional services explicitly scoped |
| R-SEC-15 | Android compatibility verified |
| R-SEC-16 | Exact license compatibility verified against owner/legal-approved distribution scope |
| R-SEC-17 | Independent review before implementation verified |
| R-SEC-18 | Group messaging support evaluated (future milestone) |
| R-SEC-19 | Key rotation on compromise or device replacement verified |
| R-SEC-20 | Anti-rollback documented as unsupported or mechanism verified |

**Additional rejection criteria (any one is sufficient):**
- Reviewer identifies critical security vulnerability in the selected protocol or its integration
- Reviewer cannot verify forward secrecy or post-compromise security
- License incompatibility confirmed (non-compatible or unclear)
- Toolchain/JDK incompatibility confirmed
- Reviewer independence or qualification not established
- Reviewer declines to complete the review
- Any R-SEC-1 through R-SEC-20 requirement not met without documented owner risk acceptance

### 11.8 Written Review Report Template

The reviewer must produce a written report containing:

| Section | Content |
|---------|---------|
| 1. Reviewer identification | Name, qualifications, independence declaration, date |
| 2. Scope | Documents and artifacts reviewed, evaluation environment |
| 3. Protocol/library assessment | Selected protocol/library version, source revision, license, maturity assessment |
| 4. Requirements verification | R-SEC-1 through R-SEC-20 verification results |
| 5. Security properties | Forward secrecy, post-compromise security, authentication verification |
| 6. Vulnerabilities | Any identified security vulnerabilities with severity |
| 7. Limitations | Scope limitations, assumptions, unverified areas |
| 8. Recommendation | Approve / reject / approve with conditions |
| 9. Signature | Reviewer signature and date |

### 11.9 Engagement Readiness Checklist

All items must be complete before commissioning the reviewer:

- [ ] Engagement scope defined
- [ ] Reviewer qualifications criteria defined
- [ ] Independence declaration template prepared
- [ ] Evaluation environment specification defined
- [ ] Library provenance template prepared
- [ ] Security evidence request covering all 20 requirements defined
- [ ] Acceptance criteria defined
- [ ] Rejection criteria defined
- [ ] Written review report template defined

### 11.10 Conclusion — Preparation Only

WP-15 prepares the independent cryptographer engagement. It does not:

- Commission a reviewer
- Conduct a security audit
- Select or approve any protocol
- Approve any protocol/library or any implementation
- Resolve F-001

The reviewer evaluates protocol candidates neutrally in Stage A. OD-1 — owner protocol selection — follows Stage A and remains subject to Stage B (independent integration review). OD-20 records the Stage B review evidence. The owner must not treat OD-1 as unconditional approval before Stage B succeeds. F-001 remains OPEN until Stage B review evidence is complete and accepted.

---

## 12. WP-16 Independent Reviewer Outreach and Engagement Recording Procedure

Established against baseline `19db516`. This section documents the procedure for outreach to independent cryptographers and the recording of engagement acceptance. It prepares the outreach process and engagement record — it does not claim that any external engagement has occurred.

### 12.1 Responsibility Boundary

| Activity | Responsible party |
|----------|-------------------|
| Prepare outreach procedure | AI-assisted documentation (this section) |
| Identify actual reviewers | Project owner |
| Verify reviewer qualifications | Project owner |
| Contact and commission reviewer | Project owner |
| Record acceptance evidence | Project owner |
| Conduct independent review | External cryptographer |
| Evaluate review report | Project owner + independent cryptographer |

This boundary exists to prevent false claims of external progress. No reviewer has been commissioned by WP-15 or WP-16.

### 12.1.1 Two-stage review sequence

The protocol decision has two independent review stages:

1. **Stage A - Candidate evaluation:** A qualified reviewer may evaluate established candidate protocols without a selected implementation. This stage supports owner due diligence but does not approve a protocol or integration.
2. **Owner decision OD-1:** The project owner selects a protocol and records rationale and date. Selection is conditional on successful integration review.
3. **Stage B - Integration review:** The reviewer, or a separately qualified reviewer with the necessary protocol expertise, evaluates the selected protocol's actual LocalConnect identity, key lifecycle, wire format and application integration. Scope and qualifications may change after OD-1.

This sequence removes the circular dependency between candidate selection and selected-protocol review. Reviewer expertise must be matched to the scope after the selection stage.

### 12.2 Reviewer Outreach Procedure

#### Step 1 — Identify potential reviewers

Identify independent cryptographers with demonstrable experience in:

| Area | Required experience | Suggested sources |
|------|---------------------|-------------------|
| Cryptographic protocol design | Published research or prior security reviews of messaging protocols | Academic publications, conference proceedings, security audit reports |
| Candidate protocol knowledge | Familiarity with the protocol families under evaluation and their applicable standards | Standards participation, implementation review or independent security audits |
| Applied cryptography | Experience with production cryptographic libraries | Library contributions, security audits of cryptographic software |
| Android/library integration | Experience reviewing Android cryptographic library integrations | Android security audits, Keystore integration reviews |
| Independence | No affiliation with LocalConnect maintainers or candidate library vendors | Employment history, conflict-of-interest declaration |

#### Step 2 — Approach potential reviewers

Contact potential reviewers using the following procedure:

1. **Initial contact:** Send an introductory email describing the LocalConnect project, the review scope, and the engagement terms.
2. **Engagement package:** Provide the WP-15 documentation (F-001 sections 8–11) including review scope, R-SEC requirements, evidence request, acceptance/rejection criteria, and report template.
3. **Qualification verification:** Request and verify the reviewer's qualifications (publications, prior audits, credentials).
4. **Independence verification:** Obtain the signed conflict-of-interest declaration (Section 11.3).
5. **Engagement acceptance:** Obtain explicit written acceptance of the engagement, including scope, schedule, deliverables, and any fees.
6. **Record acceptance:** Document the reviewer's identity, qualifications, independence declaration, and acceptance date in the repository (Section 12.5).

#### Step 3 — Document outreach attempts

Record all outreach attempts in the engagement log (Section 12.4), including:

- Reviewer name and affiliation
- Date of initial contact
- Response status (no response, declined, accepted)
- Qualifications summary
- Independence status
- Next steps

### 12.3 Qualification Verification

Verify each potential reviewer against the following criteria:

| Criterion | Required evidence | Verified by |
|-----------|-------------------|-------------|
| Cryptographic protocol expertise | Published research, prior security reviews, or recognized credentials | Project owner |
| Protocol expertise | Familiarity with established secure messaging protocols (e.g., MLS RFC 9420, Signal Double Ratchet) | Project owner |
| Applied cryptography | Experience with production cryptographic libraries | Project owner |
| Android/library integration | Experience reviewing Android cryptographic library integrations | Project owner |
| Independence | Signed conflict-of-interest declaration | Project owner |

### 12.4 Engagement Log Template

Record all outreach attempts in the following table:

| Date | Reviewer name | Affiliation | Contact method | Response | Qualifications summary | Independence status | Next steps |
|------|---------------|-------------|----------------|----------|------------------------|---------------------|------------|
| [YYYY-MM-DD] | [Name] | [Organization] | [Email/other] | [No response / Declined / Accepted] | [Summary] | [Declared / Pending] | [Next action] |

### 12.5 Engagement Acceptance Record

When a reviewer accepts the engagement, record the following in the repository:

| Field | Content |
|-------|---------|
| Reviewer name | Full name |
| Reviewer affiliation | Organization or independent |
| Reviewer qualifications | Publications, prior audits, credentials |
| Independence declaration | Signed and dated |
| Engagement scope | Documents and artifacts to be reviewed |
| Security requirements | R-SEC-1 through R-SEC-20 |
| Evidence request | E-1 through E-14 |
| Acceptance criteria | All-must-pass criteria |
| Rejection criteria | Any-one-sufficient criteria |
| Review schedule | Agreed timeline |
| Deliverables | Written review report (Section 11.8) |
| Acceptance date | YYYY-MM-DD |
| Reviewer signature | Signature or digital equivalent |

### 12.6 Conditions for Declaring Reviewer Commissioned

A reviewer is considered commissioned only when ALL of the following are true:

1. The project owner has explicitly accepted the reviewer's engagement (not merely contacted them).
2. The reviewer has signed the independence declaration (Section 11.3).
3. The engagement scope and deliverables are agreed in writing.
4. The acceptance date is recorded in the engagement log.
5. The reviewer's identity and qualifications are documented in the repository.
6. The reviewer has received and acknowledged the engagement package, including the evaluation environment specification and security evidence request.

No reviewer is commissioned by WP-15 or WP-16. Commissioning occurs only when the project owner completes all six numbered actions in Section 12.2, Step 2 — Approach potential reviewers.

### 12.7 Audit Trail

The following records must be maintained in the repository:

| Record | Location | Required before |
|--------|----------|-----------------|
| Outreach log | F-001-Cryptographic-Protocol-Decision.md section 12.4 | Before reviewer selection |
| Acceptance record | F-001-Cryptographic-Protocol-Decision.md section 12.5 | Before review begins |
| Independence declaration | Signed document, stored in repository | Before review begins |
| Reviewer qualifications | Documented evidence | Before review begins |
| Engagement scope | Agreed document | Before review begins |

### 12.8 Conclusion — Outreach Procedure Only

WP-16 documents the reviewer outreach and engagement recording procedure. It does not:

- Identify or contact any specific reviewer
- Commission a reviewer
- Conduct a security audit
- Select or approve any protocol
- Approve any protocol/library or any implementation
- Resolve F-001

The project owner must complete all six numbered actions in Section 12.2, Step 2 — Approach potential reviewers — to engage an independent cryptographer. F-001 remains OPEN until the written review is completed and accepted.

---

## 6. References

- RFC 9420: The Messaging Layer Security Protocol
- RFC 9750: The Messaging Layer Security (MLS) Architecture
- mls-kmp: https://github.com/vitorpamplona/mls-kmp (MIT, v1.3.0)
- libsignal: https://github.com/signalapp/libsignal (AGPLv3, v0.89.2)
- libsignal-android: https://github.com/signalapp/libsignal (AGPLv3, v0.86.5)
- libsodium: https://libsodium.org (ISC)
- OpenMLS: Rust implementation of RFC 9420
- mls-rs: AWS Labs Rust implementation of RFC 9420
