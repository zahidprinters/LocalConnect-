# M-0 Closure Register (ARCHIVED — superseded)

**This register is superseded by `M-0-CLOSURE-PLAN.md`, which is the single active source of truth for all M-0 blocking findings (F-001 to F-031). This file is retained for historical cross-reference only. Do not use it for active finding tracking.**

Consolidated register of all findings that must be resolved before M-0 (Requirements and Architecture) can close and M-1 (Android Core) coding can begin.

**Source audits:** Seventh architecture audit (findings C-01 to C-15) and Eighth repository audit (findings C1 to C15 plus audit recommendations).
**Working tree state:** Read-only during audit; no application source code exists.
**M-0 gate:** All findings must be Resolved or Rejected with documented rationale, all D-001 to D-013 decisions approved or rejected, qualified independent security review recorded, and human project-owner authorization granted before any implementation work begins.

## Register format

| Field | Description |
|-------|-------------|
| Finding ID | Unique ID (F-001, F-002, ...) |
| Severity | Critical / High / Medium |
| Blocking milestone | M-0 (must close before coding) or M-1 (foundation before implementation) |
| File | Exact file path |
| Section | Section or line context |
| Current problem | Specific defect found |
| Required correction | What must change |
| Acceptance criteria | Measurable evidence of resolution |
| Required reviewer/approver | Who must sign off |
| Evidence of resolution | Where the fix is documented |
| Status | Open / In Review / Accepted / Rejected |

---

## Critical findings — M-0 exit blockers

### F-001: Custom cryptographic protocol requires independent review
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `04-Identity-Trust-and-Security-Protocol.md`, sections 1–4
**Current problem:** The session establishment uses a custom X3DH-derived key establishment and Double Ratchet-derived message encryption. It is NOT Signal-compatible and has NOT been reviewed by an independent cryptographer. The project's own Rule 4 prohibits inventing cryptographic constructions.
**Required correction:** Either adopt a maintained, independently reviewed protocol implementation (e.g., libsodium-based Double Ratchet) or obtain a qualified cryptographer's written review and approval of the custom construction.
**Acceptance criteria:** Written cryptographic review record exists; protocol design is documented with exact KDF, DH calculations, nonce handling, and ratchet construction; review approver name and date recorded.
**Required reviewer/approver:** Qualified cryptography/security specialist (independent, external to project authors)
**Evidence of resolution:** Review report stored in repository; `04-Identity-Trust-and-Security-Protocol.md` updated with approved protocol choice
**Status:** Open

---

### F-002: Cryptographic test vectors are placeholders
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `04-Identity-Trust-and-Security-Protocol.md`, section 4 (Reference test vectors)
**Current problem:** Test vectors use `<64 hex chars>` placeholders. Some published values do not correspond to their claimed private keys; shared secret Z is only 32 bytes though three X25519 DH outputs require 96 bytes; HKDF-Extract(SHA-512) produces 64 bytes not 32 bytes.
**Required correction:** Generate valid key pairs, compute all DH outputs, concatenate in specified order, run HKDF-SHA512, and publish verified computed outputs. Verify with two independent implementations.
**Acceptance criteria:** All hex values are valid and internally consistent; PRK is 64 bytes; shared secret Z matches concatenated DH outputs; two independent implementations derive identical session keys from the vectors.
**Required reviewer/approver:** QA Engineer + cryptography reviewer
**Evidence of resolution:** `04-Identity-Trust-and-Security-Protocol.md` test vectors section updated with real values; T-26/T-35 pass evidence recorded
**Status:** Open

---

### F-003: Directional chain keys must match between devices
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `04-Identity-Trust-and-Security-Protocol.md`, section 2 (Key model / Session establishment)
**Current problem:** The document defines CK_A_send, CK_A_recv, CK_B_send, CK_B_recv with different HKDF info strings, producing different outputs. Device A sends on CK_A_send; Device B receives on CK_B_recv. These must be equal for decryption to work: CK_A_send must equal CK_B_recv, and CK_A_recv must equal CK_B_send.
**Required correction:** Define a single shared chain key derivation for each direction: CK_AB_send (A sends, B receives) and CK_AB_recv (B sends, A receives). Both devices must derive identical keys.
**Acceptance criteria:** Test vectors show CK_AB_send identical on both devices; CK_AB_recv identical on both devices; encryption/decryption round-trip verified.
**Required reviewer/approver:** Cryptography reviewer + implementation lead
**Evidence of resolution:** `04-Identity-Trust-and-Security-Protocol.md` key derivation section updated; T-26/T-35 test vectors reflect correct keys
**Status:** Open

---

### F-004: Session transcript references undefined EK_B_public
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `04-Identity-Trust-and-Security-Protocol.md`, Session binding section
**Current problem:** The session transcript hash includes EK_B_public, but the handshake only defines EK_A (initiator ephemeral). No responder ephemeral public key is generated or exchanged in the described process.
**Required correction:** Either remove EK_B_public from the transcript definition, or define EK_B generation and exchange in the handshake flow.
**Acceptance criteria:** Session transcript hash definition matches actual exchanged values; T-26/T-35 verify both devices compute identical SID.
**Required reviewer/approver:** Cryptography reviewer
**Evidence of resolution:** `04-Identity-Trust-and-Security-Protocol.md` session binding section corrected; test vectors updated
**Status:** Open

---

### F-005: Double Ratchet procedure is incomplete
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `04-Identity-Trust-and-Security-Protocol.md`, section 2 (Session establishment)
**Current problem:** The document describes a DH ratchet using long-term identity DH keys (IDK_A_private, IDK_B_private) instead of fresh ephemeral ratchet key pairs. It does not define: fresh DH ratchet key pair generation, root key update using previous root key and new DH output, separate sending/receiving chain key derivation, ratchet public/private key state, skipped-message key store keyed by (ratchet public key, message number), out-of-order message handling, or crash recovery between encryption and durable storage.
**Required correction:** Specify complete, executable Double Ratchet procedure: fresh ephemeral DH key pair generation per ratchet step, root KDF, chain KDF, fresh DH operations, skipped-message key storage, and crash recovery.
**Acceptance criteria:** Document defines every algorithmic step, state variable, and failure transition; T-28 (Ratchet crash consistency) passes; T-36 (Double Ratchet header/interoperability) passes.
**Required reviewer/approver:** Cryptography reviewer + implementation lead
**Evidence of resolution:** `04-Identity-Trust-and-Security-Protocol.md` Step 8 rewritten with complete procedure; test evidence recorded
**Status:** Open

---

### F-006: MESSAGE header placement is undecryptable
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `03a-Wire-Protocol.md`, Double Ratchet message header section
**Current problem:** The document previously described the Double Ratchet header as inside the encrypted ciphertext, but the receiver needs RatchetPublicKey, PN, N, and Nonce before it can decrypt. This creates a circular dependency.
**Required correction:** Define header fields outside the ciphertext, authenticated as AEAD associated data. Define complete byte layout: outer header (SenderID, ConversationID, Timestamp, MsgType, ReplyToMsgID, AttachmentsLen, Attachments, MessageID, RatchetPublicKey, PN, N, Nonce) plus encrypted payload.
**Acceptance criteria:** Wire protocol document shows header outside ciphertext; AAD covers all header fields; T-30 (wire-protocol fuzzing) and T-36 (Double Ratchet header interop) pass.
**Required reviewer/approver:** Protocol reviewer + implementation lead
**Evidence of resolution:** `03a-Wire-Protocol.md` Double Ratchet message header section rewritten; T-30/T-36 pass evidence
**Status:** Open

---

### F-007: SESSION_INIT phase and framing incomplete
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `03a-Wire-Protocol.md`, SESSION_INIT (0x0A)
**Current problem:** SESSION_INIT is assigned to phase P-3 (mutual approval), but X3DH session establishment belongs to P-4 (cryptographic session establishment). The layout does not define nonce position, ciphertext/tag encoding, or canonical signature preimage with domain separation.
**Required correction:** Assign SESSION_INIT to P-4; define signed preimage including protocol version, sender identity, and session context; define nonce placement; define ciphertext/tag byte sequence.
**Acceptance criteria:** `03a-Wire-Protocol.md` SESSION_INIT section shows complete field layout; T-26/T-35 verify precise encoded bytes.
**Required reviewer/approver:** Protocol reviewer
**Evidence of resolution:** `03a-Wire-Protocol.md` SESSION_INIT updated; test vectors match
**Status:** Open

---

### F-008: Frame authentication phase contradictions
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `03a-Wire-Protocol.md`, Authentication phases and Frame format
**Current problem:** The frame format table says AuthTag present in P-2 through P-5, but P-3 uses Ed25519 signatures (no AuthTag) and P-5 uses AEAD authentication (no additional HMAC). The malformed-input policy still says "if AuthTag does not match (in P-2 through P-5)". Bluetooth has no TLS exporter for HMAC keys.
**Required correction:** Define exactly one authentication procedure per phase and transport: P-0 no AuthTag, P-1 TLS record layer, P-2 Wi-Fi TLS-exporter HMAC / Bluetooth Ed25519 payload signatures, P-3 Ed25519 payload signatures, P-4 session auth key HMAC, P-5 AEAD only.
**Acceptance criteria:** Frame format table shows AuthTag only in P-2 (Wi-Fi) and P-4; malformed-input policy corrected; T-38 (pre-session frame authentication on Wi-Fi and BLE) passes.
**Required reviewer/approver:** Protocol reviewer
**Evidence of resolution:** `03a-Wire-Protocol.md` frame format and authentication sections corrected; T-38 passes
**Status:** Open

---

### F-009: Mutual approval state machine contradictions
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `04a-Mutual-Approval-State-Machine.md`
**Current problem:** Device B commits ACCEPTED when it sends CONFIRM_RECEIVED; Device A commits when it receives it. This means B may consider the connection accepted before A does. The document says "4 messages plus a final acknowledgement" but CONFIRM_RECEIVED is already the 4th message. No mechanism tells B that A has committed. B may send messages before A is ready to accept them.
**Required correction:** Define local acceptance and outbound-message eligibility separately: A commits after receiving CONFIRM_RECEIVED; B commits after sending CONFIRM_RECEIVED. Device A buffers messages from B until A commits. Define lost-acknowledgement handling (retransmission, idempotent duplicates).
**Acceptance criteria:** T-01 and T-23 test exact local-commit semantics; T-47 (lost acknowledgement) passes; no device sends application messages before its own ACCEPTED commit.
**Required reviewer/approver:** Protocol reviewer + QA Engineer
**Evidence of resolution:** `04a-Mutual-Approval-State-Machine.md` state machine corrected; T-01/T-23/T-47 pass evidence
**Status:** Open

---

### F-008 (dup check): Identity key generation contradicts storage model
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `04-Identity-Trust-and-Security-Protocol.md`, Identity key generation section
**Current problem:** The document says ISK and IDK are generated in Android Keystore, but the security model says they are software-generated and exportable. Android Keystore private keys are intentionally non-exportable.
**Required correction:** State that ISK and IDK are software-generated (e.g., Libsodium), wrapped by Android Keystore, and exportable for backup. Device keys (DSK, DDK, SPK, OPK) are generated in Android Keystore, hardware-backed where available, non-exportable.
**Acceptance criteria:** `04-Identity-Trust-and-Security-Protocol.md` key generation section matches skills/identity-management/SKILL.md and skills/database-engineering/SKILL.md; T-40 (identity backup scenarios) passes.
**Required reviewer/approver:** Security reviewer
**Evidence of resolution:** `04-Identity-Trust-and-Security-Protocol.md` Identity key generation section updated; skill files consistent
**Status:** Open

---

### F-009: TLS certificate key usage incorrect
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `03-Network-and-Transport-Architecture.md`, TLS certificate chain
**Current problem:** RFC 8410 specifies Ed25519 end-entity certificates use digitalSignature and/or nonRepudiation; keyAgreement is for X25519 certificates. The TLS leaf certificate (API 33+) lists digitalSignature, keyAgreement for an Ed25519 public key.
**Required correction:** TLS certificate (API 33+) uses digitalSignature only; API 29-32 RSA fallback uses digitalSignature, keyAgreement. Define BasicConstraints, CA flags, path-length, SAN, exact TLS 1.3 signature algorithm, TLS provider per API level, and proof Keystore-backed key can be used as client certificate.
**Acceptance criteria:** Certificate table correct per RFC 8410; T-39 (TLS certificate chain and device-key possession) passes.
**Required reviewer/approver:** Protocol reviewer
**Evidence of resolution:** `03-Network-and-Transport-Architecture.md` certificate table corrected; T-39 passes
**Status:** Open

---

### F-010: Anti-rollback counter implementation not specified
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `09-Database-and-Data-Lifecycle.md`, Database encryption key management
**Current problem:** The document says a monotonically increasing generation counter is stored in Android Keystore, but Android KeyMint rollback resistance concerns keys, not a general-purpose counter API. No supported implementation is identified for maintaining this counter.
**Required correction:** Define the exact Keystore API or alternative mechanism for the generation counter; define same-device vs new-device restore behavior; define interrupted restore behavior; do not claim rollback protection without a tested implementation.
**Acceptance criteria:** `09-Database-and-Data-Lifecycle.md` rollback section documents implementation mechanism and limitations; T-33 (same-device rollback detection) passes; T-41/T-41b (new-device restore) pass.
**Required reviewer/approver:** Security reviewer
**Evidence of resolution:** `09-Database-and-Data-Lifecycle.md` rollback section clarified; T-33/T-41/T-41b pass evidence
**Status:** Open

---

### F-011: Local message-history encryption underspecified
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `09-Database-and-Data-Lifecycle.md`, Encryption scope table
**Current problem:** The document says E2E message keys are in memory only, but LocalConnect must preserve messages across restarts. It does not clearly state whether stored messages are E2E ciphertext under DEK or plaintext under DEK.
**Required correction:** Define that stored messages are E2E ciphertext, additionally encrypted at rest under DEK; message key re-derived from persisted ratchet state to decrypt stored ciphertext.
**Acceptance criteria:** `09-Database-and-Data-Lifecycle.md` Message content row updated; backup/restore behavior documented; T-41 passes.
**Required reviewer/approver:** Security reviewer + database engineer
**Evidence of resolution:** `09-Database-and-Data-Lifecycle.md` encryption scope table updated; T-41 pass evidence
**Status:** Open

---

### F-012: Keystore invalidation recovery incomplete
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `09-Database-and-Data-Lifecycle.md`, Lock-screen / biometric change handling
**Current problem:** If the Keystore wrapping key (KEK) is invalidated, the wrapped DEK cannot be unwrapped. The document says "re-authenticate and re-wrap" but does not define where the DEK comes from if the KEK is permanently invalidated.
**Required correction:** Define user-chosen recovery password (Argon2id) to unwrap DEK directly; define behavior when no valid backup or recovery secret exists (DEK unrecoverable, database reset from backup).
**Acceptance criteria:** `09-Database-and-Data-Lifecycle.md` lock-screen handling section defines recovery path; T-41/T-41b cover key invalidation scenarios.
**Required reviewer/approver:** Security reviewer
**Evidence of resolution:** `09-Database-and-Data-Lifecycle.md` lock-screen section updated; T-41 pass evidence
**Status:** Open

---

### F-013: TLS certificate key usage incorrect for Ed25519
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `03-Network-and-Transport-Architecture.md`, TLS certificate chain table
**Current problem:** RFC 8410: Ed25519 end-entity certificate uses digitalSignature and/or nonRepudiation; keyAgreement is for X25519 certificates. The API 33+ TLS certificate lists digitalSignature, keyAgreement for an Ed25519 public key.
**Required correction:** API 33+ TLS certificate: digitalSignature only; API 29-32 RSA fallback: digitalSignature, keyAgreement. Define BasicConstraints, CA flags, SAN, exact TLS 1.3 signature algorithm, TLS provider per API level.
**Acceptance criteria:** Certificate table correct per RFC 8410; T-39 passes.
**Required reviewer/approver:** Protocol reviewer
**Evidence of resolution:** `03-Network-and-Transport-Architecture.md` certificate table updated; T-39 passes
**Status:** Open

---

### F-014: Message IDs: global vs per-conversation contradiction
**Severity:** High
**Blocking milestone:** M-0
**File:** `05-Messaging-and-Offline-Delivery.md` vs `03a-Wire-Protocol.md`
**Current problem:** Document 05 says every message has a globally unique message ID; document 03a says MessageID is unique per sender per conversation pair. MESSAGE_ACK references AckMsgID without conversation context, making it ambiguous if IDs are not global.
**Required correction:** Choose one: globally unique IDs (simpler for ACK) or per-sender/per-conversation IDs (require AckConversationID in ACK). Update all documents consistently.
**Acceptance criteria:** All documents agree on message ID scope; `03a-Wire-Protocol.md` MESSAGE_ACK includes AckConversationID; traceability matrix consistent.
**Required reviewer/approver:** Protocol reviewer + QA Engineer
**Evidence of resolution:** `03a-Wire-Protocol.md` MESSAGE_ACK includes AckConversationID; `05-Messaging-and-Offline-Delivery.md` updated
**Status:** Open

---

### F-015: Message lifecycle state terminology inconsistent
**Severity:** High
**Blocking milestone:** M-0
**File:** `05-Messaging-and-Offline-Delivery.md` vs skills/secure-messaging/SKILL.md, skills/offline-first-engineering/SKILL.md
**Current problem:** Document 05 defines Queued/Transmitted/Delivered/Read; skills use Sent instead of Transmitted.
**Required correction:** Align all documents to the same four states: Queued / Transmitted / Delivered / Read.
**Acceptance criteria:** All skills and documents use same terminology; no conflicting state names.
**Required reviewer/approver:** QA Engineer
**Evidence of resolution:** `skills/secure-messaging/SKILL.md` and `skills/offline-first-engineering/SKILL.md` updated
**Status:** Open

---

### F-016: Test count and traceability discrepancies
**Severity:** High
**Blocking milestone:** M-0
**File:** `traceability-matrix.md`, `DOCUMENTATION-MAP.md`, `PROJECT-OVERVIEW.md`, `08-Testing-and-Release-Acceptance.md`
**Current problem:** Test count terminology differs across documents: `08-Testing-and-Release-Acceptance.md` reports 47 distinct test scenarios (T-01 through T-47 minus merged T-35, plus T-41b); `DOCUMENTATION-MAP.md`, `11-Development-Roadmap.md`, and traceability-matrix.md report 48 test procedure IDs (T-01 through T-47 plus T-41b). `PROJECT-OVERVIEW.md` does not state a test count. `traceability-matrix.md` lists T-35 as merged into T-26. T-41b is referenced in some documents but not all.
**Required correction:** Standardize terminology across all documents: report both "48 test procedure IDs (T-01 through T-47 plus T-41b)" and "47 distinct test scenarios (T-35 merged into T-26)". Ensure T-41b is referenced consistently where test counts appear.
**Acceptance criteria:** All documents use consistent test-count terminology; traceability matrix complete through T-47 plus T-41b; T-35 marked merged into T-26.
**Required reviewer/approver:** QA Engineer
**Evidence of resolution:** `DOCUMENTATION-MAP.md` updated; `08-Testing-and-Release-Acceptance.md` G-5 consistent; traceability matrix consistent
**Status:** Open

---

### F-017: Findings register accuracy
**Severity:** High
**Blocking milestone:** M-0
**File:** `findings-register.md`
**Current problem:** The findings register lists C-01 to C-15 but some entries claim resolution without verified evidence in source files. The eighth audit found C-08, C-09, C-10, C-11, C-12, C-13, C-15 still have defects in source files.
**Required correction:** Update findings register to reflect verified status; separate resolved findings from open findings; link each finding to exact file and section.
**Acceptance criteria:** `findings-register.md` accurately reflects source file state; every finding has status Open/In Review/Accepted/Rejected.
**Required reviewer/approver:** Project owner + QA Engineer
**Evidence of resolution:** `findings-register.md` accurate; cross-referenced with audit reports
**Status:** Open

---

### F-018: Decision register unapproved
**Severity:** Critical (M-0 gate)
**Blocking milestone:** M-0
**File:** `00-Project-Charter-and-Decisions.md`, `decision-register.md`
**Current problem:** D-001, D-005, D-006, D-011 and D-013 have individual owner approvals dated 8 December 2026; the remaining eight entries are Proposed. The D-005 rationale ("yes") is not substantive. This legacy register is secondary to `M-0-CLOSURE-PLAN.md`.
**Required correction:** Review and approve or reject every remaining decision; record approver name and date.
**Acceptance criteria:** All D-001 to D-013 have status Approved or Rejected with approver and date, and approvals do not imply M-0 closure.
**Required reviewer/approver:** Human project owner
**Evidence of resolution:** `decision-register.md` complete; approvals recorded
**Status:** Open

---

### F-019: Dependency versions unapproved
**Severity:** Critical
**Blocking milestone:** M-0
**File:** `dependency-register.md`
**Current problem:** 23 dependencies listed, 0 approved. The registered Kotlin Gradle Plugin 2.5.0 with AGP 8.2.0 / Gradle 8.5 is incompatible with the officially listed fully supported ranges; no replacement toolchain or complete tested dependency compatibility matrix is approved.
**Required correction:** Verify every candidate version for 2026 compatibility: Kotlin, AGP, Gradle, Compose, Hilt, Room, SQLCipher, Libsodium/BouncyCastle, Conscrypt, WebRTC, testing libraries. Record license, maintenance, CVEs, Android compatibility.
**Acceptance criteria:** `dependency-register.md` has Approved/Rejected status for every entry with verified versions; AGPLv3 Signal library decision documented.
**Required reviewer/approver:** Dependency auditor + project owner
**Evidence of resolution:** `dependency-register.md` complete with approved status
**Status:** Open

---

### F-020: Target SDK inconsistent
**Severity:** High
**Blocking milestone:** M-0
**File:** `01-Requirements-and-Product-Specification.md`
**Current problem:** Line 51 says API 36 target; line 68 says API 34 target with compile API 37. README development environment lists Android SDK platform 34.
**Required correction:** Establish one target SDK (API 36 for Google Play compliance since Aug 2026), compile SDK, minimum SDK (API 29), and supported device matrix.
**Acceptance criteria:** All documents agree on API 36 target; `01-Requirements-and-Product-Specification.md` consistent; README updated.
**Required reviewer/approver:** Project owner + Android lead
**Evidence of resolution:** `01-Requirements-and-Product-Specification.md` line 68 updated; README updated
**Status:** Open

---

### F-021: Module contracts and Gradle layout missing
**Severity:** High
**Blocking milestone:** M-1
**File:** `02-System-Architecture.md`, `PROJECT-MAP.md`
**Current problem:** Module boundaries exist conceptually but no public API contracts, module dependency matrix, or Gradle module structure defined. `DOCUMENTATION-MAP.md` previously referenced `libs/` structure conflicting with root-level `core/`, `services/`, `transport/`, `features/`.
**Required correction:** Define exact Gradle module layout, public interfaces per module, dependency direction rules, feature isolation rules, and event architecture.
**Acceptance criteria:** `02-System-Architecture.md` defines module contracts; `PROJECT-MAP.md` consistent; Gradle build files exist at M-1.
**Required reviewer/approver:** Architect + implementation lead
**Evidence of resolution:** `02-System-Architecture.md` module section complete; Gradle files present at M-1
**Status:** Open

---

### F-022: Database schema missing
**Severity:** High
**Blocking milestone:** M-1
**File:** `09-Database-and-Data-Lifecycle.md`
**Current problem:** No schema or migration numbering exists. No entity definitions, primary keys, foreign keys, indices, or migration policy.
**Required correction:** Define schema version 1 with entity ownership, primary keys, foreign keys, indices, migration policy, and encryption boundaries.
**Acceptance criteria:** `09-Database-and-Data-Lifecycle.md` schema section complete; Room entities/DAOs defined at M-1.
**Required reviewer/approver:** Database engineer + architect
**Evidence of resolution:** `09-Database-and-Data-Lifecycle.md` schema section complete; migration tests pass
**Status:** Open

---

### F-023: Test procedures not executable
**Severity:** High
**Blocking milestone:** M-0
**File:** `08-Testing-and-Release-Acceptance.md`
**Current problem:** 48 test procedures exist but are specifications only, not executable test plans. No test implementation ownership, fixtures, device matrix, OS matrix, network conditions, or pass evidence format.
**Required conversion:** Convert each test procedure into an executable test plan with implementation owner, test fixtures, device matrix (including API 29), required network conditions, and pass evidence format.
**Acceptance criteria:** Each T-01 through T-47 plus T-41b has executable test plan; traceability matrix links to test evidence.
**Required reviewer/approver:** QA Engineer
**Evidence of resolution:** `08-Testing-and-Release-Acceptance.md` test procedures expanded; test evidence format defined
**Status:** Open

---

### F-024: Skills reference incorrect rule numbers
**Severity:** Medium
**Blocking milestone:** M-0
**File:** `skills/connection-approval/SKILL.md`, `skills/performance-optimization/SKILL.md`
**Current problem:** `connection-approval/SKILL.md` references "Rule 5 (Connection workflow): 8-step approval process" but AGENTS Rule 5 is "No fake completion". `performance-optimization/SKILL.md` references "Rule 17" which does not exist.
**Required correction:** Update both skills to reference correct rule numbers (Rule 4 Security first for connection-approval; Rule 2 Never damage existing functionality for performance-optimization).
**Acceptance criteria:** All skill files reference valid rule numbers from AGENTS.md.
**Required reviewer/approver:** QA Engineer
**Evidence of resolution:** Skill files updated; AGENTS.md rule references validated
**Status:** Open

---

### F-025: License mismatch
**Severity:** Medium
**Blocking milestone:** M-0
**File:** `LICENSE`, `skills/*/SKILL.md`
**Current problem:** Root LICENSE is MIT; individual skill files declare `license: Proprietary` in YAML frontmatter.
**Required correction:** Decide whether skills are MIT-licensed, separately licensed, or intentionally proprietary. Make metadata consistent.
**Acceptance criteria:** All SKILL.md license fields match project decision; documented in LICENSE or separate file.
**Required reviewer/approver:** Project owner
**Evidence of resolution:** All SKILL.md files consistent; licensing decision documented
**Status:** Open

---

### F-026: Discovery privacy not addressed
**Severity:** Medium
**Blocking milestone:** M-0
**File:** `07-Android-Permissions-Background-and-Battery.md`, `01-Requirements-and-Product-Specification.md`
**Current problem:** LocalConnect ID is advertised persistently during discovery, making devices continuously trackable on local network. No rotating temporary identifiers or user-controlled visibility.
**Required correction:** Define rotating temporary discovery identifiers; minimal advertisement information; identity disclosure only during invitation or explicit exchange; rate limits against discovery spam; user-controlled visibility setting.
**Acceptance criteria:** `07-Android-Permissions-Background-and-Battery.md` discovery privacy section added; threat model updated (document 12).
**Required reviewer/approver:** Security reviewer + privacy reviewer
**Evidence of resolution:** `07-Android-Permissions-Background-and-Battery.md` discovery privacy added; `12-Threat-Model-and-Security-Review.md` updated
**Status:** Open

---

### F-027: Message ordering and deduplication incomplete
**Severity:** Medium
**Blocking milestone:** M-0
**File:** `05-Messaging-and-Offline-Delivery.md`
**Current problem:** Document says message ordering and duplicate prevention are required but does not define sequence numbers, conversation ordering, or conflict resolution.
**Required correction:** Define sequence numbers per conversation, out-of-order receipt handling, duplicate detection, and conflict resolution rules.
**Acceptance criteria:** `05-Messaging-and-Offline-Delivery.md` ordering section complete; T-36 (Double Ratchet header/interop) covers ordering.
**Required reviewer/approver:** Protocol reviewer
**Evidence of resolution:** `05-Messaging-and-Offline-Delivery.md` ordering section complete
**Status:** Open

---

### F-028: Acknowledgement format and security incomplete
**Severity:** Medium
**Blocking milestone:** M-0
**File:** `03a-Wire-Protocol.md`, MESSAGE_ACK (0x0C)
**Current problem:** MESSAGE_ACK format defined but acknowledgement replay protection and read-receipt privacy not specified. AckMsgID without conversation context was ambiguous (now fixed with AckConversationID).
**Required correction:** Define authenticated delivery/read acknowledgements, replay protection, and read-receipt privacy controls.
**Acceptance criteria:** `03a-Wire-Protocol.md` MESSAGE_ACK section complete with authenticated fields; T-42 (Message ID and acknowledgement consistency) passes.
**Required reviewer/approver:** Protocol reviewer + security reviewer
**Evidence of resolution:** `03a-Wire-Protocol.md` MESSAGE_ACK updated; T-42 passes
**Status:** Open

---

### F-029: Later feature specifications missing
**Severity:** Medium
**Blocking milestone:** M-1
**File:** `06-Calls-Files-and-Groups.md`
**Current problem:** File transfer, calling, and groups are deferred to later milestones but lack protocol ownership and extension mechanism definitions.
**Required correction:** Define protocol ownership for each later feature; freeze wire format extensions before their respective milestones.
**Acceptance criteria:** `03a-Wire-Protocol.md` protocol extension section complete; `06-Calls-Files-and-Groups.md` milestone ownership defined.
**Required reviewer/approver:** Protocol reviewer + architect
**Evidence of resolution:** `03a-Wire-Protocol.md` extension section complete; `06-Calls-Files-and-Groups.md` milestone ownership defined
**Status:** Open

---

### F-030: Revocation ownership not separated
**Severity:** Medium
**Blocking milestone:** M-0
**File:** `04a-Mutual-Approval-State-Machine.md`, `03a-Wire-Protocol.md`, `08-Testing-and-Release-Acceptance.md`
**Current problem:** Revocation semantics not distinguished between blocking, connection revocation, device revocation, and identity revocation. Revocation while remote device offline not fully specified.
**Required correction:** Define separate revocation types, local enforcement timing, remote notification timing, and rejection of new sessions after revocation. T-46 tests offline revocation.
**Acceptance criteria:** `04a-Mutual-Approval-State-Machine.md` revocation section complete; T-46 passes.
**Required reviewer/approver:** Security reviewer
**Evidence of resolution:** `04a-Mutual-Approval-State-Machine.md` revocation section complete; T-46 passes
**Status:** Open

---

## M-0 closure checklist

| # | Work package | Required result | Status |
|---|-------------|-----------------|--------|
| 1 | Resolve cryptographic protocol | Approved established protocol OR independent expert approval of custom design | Open |
| 2 | Finalize trust handshake | Correct distributed handshake, local commit rules, lost-ack recovery | Open |
| 3 | Finalize wire protocol | Consistent phase authentication, frame format, SESSION_INIT framing | Open |
| 4 | Finalize database security | Rollback anchor limitations, key hierarchy, deletion guarantees | Open |
| 5 | Finalize Android compatibility | Target SDK 36, minimum API 29, verified toolchain matrix | Open |
| 6 | Reconcile documentation | Message IDs, lifecycle states, test count, traceability, cross-refs | Open |
| 7 | Complete network review | Discovery privacy, hotspot connectivity, transport switching | Open |
| 8 | Verify dependencies | Tested version and licensing compatibility matrix | Open |
| 9 | Complete testing strategy | Executable test plans, test environments, measurable results | Open |
| 10 | Fix AI standards | Consistent skill rules, licensing metadata, rule references | Open |
| 11 | Prepare CI infrastructure | Automated documentation and quality checks | Open |
| 12 | Independent security review | Written review from qualified cryptography/security specialist | Open |
| 13 | Approve all decisions | Review D-001 through D-013 and all security findings | Open |
| 14 | Authorize M-1 | Explicit human project-owner approval before production implementation | Open |

**M-0 closure rule:** All 14 work packages must be Accepted before any implementation code is written. Coding authorization is granted only by the human project owner after M-0 closure.

## Findings register maintenance

This register is the single source of truth for M-0 blocking findings. Individual audit reports (seventh and eighth) remain as supporting evidence. When a finding is resolved, update this register with: resolution description, affected file sections changed, approver name, date, and evidence link. Do not delete findings; mark them Accepted or Rejected with rationale.

**Next review point:** When all findings are Accepted or Rejected, the human project owner reviews this register and either grants M-0 closure + implementation authorization, or identifies remaining blocking items.
