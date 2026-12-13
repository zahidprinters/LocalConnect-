# 11-Development-Roadmap

LocalConnect — gated development roadmap and implementation work breakdown

## 1. Purpose, authority, and status

This roadmap sequences project decisions, design work, implementation, verification, and release. It does not approve any proposed architecture, dependency, protocol, product behavior, or implementation work.

Use the project authority order in `AGENTS.md`: rules first, then the current architecture package 00–12 and its approved supplements, then the legacy Master Project Plan. Within that package:

- `00-Project-Charter-and-Decisions.md` owns decision status and approval records.
- `01-Requirements-and-Product-Specification.md` owns product requirements and first-release intent.
- `02-System-Architecture.md` is the selected source map (OD-15, 8 December 2026); `PROJECT-MAP.md` is reconciled to it. D-010's Clean Architecture + modular MVVM + feature-modules direction is owner-approved; F-023 detailed dependency/API/lifecycle/security contracts remain open. No module creation is authorized before Gate A and separate M-1 approval.
- `M-0-CLOSURE-PLAN.md` is the active M-0 findings register. Do not treat archived registers or this roadmap as a substitute.
- `03`–`10` describe proposed subsystem behavior; their deliverable-status sections do not mean implementation or approval.
- `08-Testing-and-Release-Acceptance.md` is the test-plan source. A proposed test is not an executed test.
- `dependency-register.md`, `FEATURE-REGISTER.md`, and `traceability-matrix.md` remain planning registers; their entries do not approve dependencies or implementation.

**Review baseline:** local `main` and GitHub `main` both point to `cbe197cf8923bee80b0a5b6cebb18ca517a6318a` (cbe197c), independently verified via `git rev-parse origin/main`. Feature branch `feature/complete-plan-remediation` HEAD is `1963733df483664ac0028bf162f08fc1473ab8d1` (1963733). The worktree was clean at review start. No tracked Android application source, Gradle project, wrapper, or application build configuration exists. M-0 remains OPEN and coding is NOT AUTHORIZED.

**10 December 2026 re-audit:** the working branch is `feature/complete-plan-remediation` at `3ea389ab1bd8f45e20c42c5624863b4580ac5fdd` (`3ea389a`); `origin/main` is at `cbe197c`. A false closure commit (`e54a9b9`) was reverted locally and must not be treated as approval evidence.

**Feature-plan alignment:** `LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md` is the product-feature inventory and M-1-to-M-13 work sequence. Its phase numbers are planning rows; milestone placement must match this roadmap. It does not alter milestone gates or authorize implementation.

**Current phase:** M-0 design planning is OPEN. All M-1–M-13 work is NOT STARTED. No application coding, Gradle setup, dependency adoption, or implementation task is authorized. M-0 closure and explicit M-1 authorization are separate owner decisions.

## 2. Non-negotiable gates

### Gate A — M-0 design acceptance

Gate A is complete only when the owner has reviewed the applicable design evidence, all M-0 blockers in `M-0-CLOSURE-PLAN.md` are resolved or explicitly rejected/risk-accepted by the owner with rationale and evidence, required independent human security review is documented, and the owner records M-0 closure. Gate A requires no application source, Gradle modules, executable application tests, or real-device implementation evidence. Device/API coverage must be planned; implementation evidence is collected only after authorization.

### Gate B — explicit M-1 implementation authorization

After Gate A, the human project owner must separately authorize M-1 in writing, with date, scope, exclusions, and any conditions. Silence, a roadmap update, a review, a merge, or M-0 closure alone is not authorization. M-1 preparation work that changes the repository (including Gradle setup) is implementation and remains prohibited before this authorization; research/planning documents may continue.

### Milestone gates after authorization

For each implementation milestone:

1. Confirm its entry conditions, accepted designs, dependencies, scope, and test plan before work begins.
2. Keep changes within approved module boundaries; record architectural or security changes for human approval before acting on them.
3. Validate input, identity, trust, and authorization at every network-facing boundary.
4. Run the planned unit, integration, security, and device tests applicable to the change; retain reproducible results.
5. Update affected specifications, tests, traceability, feature status, and project overview.
6. Obtain milestone-owner approval and any required Security Engineer review before marking the milestone complete or starting work that depends on it.

Documentation completion is evidence of documentation work only. It is not proof of implementation, tests, protocol correctness, or independent review.

## Commit and change discipline

### Commit policy (applies to all steps)

One commit per accepted atomic task. A commit represents a completed, reviewed, evidence-backed change only. Never commit:
- unverified, broken, or unreviewed changes;
- work that depends on a decision not yet owner-approved;
- application code, Gradle setup, or M-1 implementation before Gate A and explicit M-1 authorization.

Commit message format: `docs(F-XXX): <description>` for documentation/remediation work. Do not use `feat(` until implementation work is authorized under Gate B.

### Task status vs feature status (distinct)

**Task status** (applies to M0-01.xx through M0-11.xx, DB-DES.xx, M1-DB.xx, M1-GOV.xx, and implementation-microtask IDs):
- `NOT STARTED` — prerequisites not yet met or work not begun.
- `IN PROGRESS` — work underway, prerequisites met.
- `BLOCKED` — cannot proceed pending a specific decision, evidence, or review (record the blocker).
- `ACCEPTED` — required evidence exists and the appropriate owner/reviewer has accepted the task.

**Feature status** (applies only in `FEATURE-REGISTER.md`):
- `PLANNED` — feature identified, dependencies not yet complete.
- `IN_PROGRESS` — all dependencies DONE; implementation underway.
- `DONE` — implementation complete, tests pass, documentation updated, register entry updated with completion date.
- `BLOCKED` — cannot start/progress; no dependent feature may start.
- `SKIPPED` / `CANCELLED` — explicitly removed; all features listing it as a dependency must be re-evaluated.

A task marked `ACCEPTED` contributes to, but does not by itself complete, a feature. A feature becomes `DONE` only when every task under it is `ACCEPTED`, its tests pass, its documentation is updated, and its register entry reflects the completion date.

Task status and feature status are never interchangeable. Do not mark a feature `DONE` because a task is `IN PROGRESS`; do not mark a task `ACCEPTED` because a feature is `PLANNED`.

## 3. M-0 work breakdown — before any implementation

The ordering below follows dependencies in `M-0-CLOSURE-PLAN.md`. Items may be researched in parallel when they have no prerequisite, but no open decision may be silently resolved by an editor.

| Work package | Micro-level tasks and required evidence | Main references / blockers |
|---|---|---|
| M0-01 — Reconcile scope and decisions | Inventory all current D-entries and R-01–R-22; identify every proposed vs. approved statement; resolve first-release boundaries against M-7–M-10 and M-12; assign unplaced R-15–R-21 features to a future release/milestone or explicitly defer them; resolve the recorded discovery-ID and revocation-scope ambiguities; record approver/date/rationale without changing a decision on the owner’s behalf. | 00, 01, 06, 07, 10, 11; decision-register.md; R-15–R-22 |
| M0-02 — Select and review the cryptographic protocol | Verify current protocol/library candidates from primary sources; separate protocol properties from primitive libraries; assess platform/toolchain, license, maturity, maintenance, interoperability, APIs, and threat assumptions; define identity/device credential integration and mutual approval boundary; obtain owner selection and written independent cryptographer review; retire custom constructions and remove them from normative requirements; update the decision register and F-001 evidence. | F-001–F-007, F-013–F-014; 00, 03a, 04, 06, 12, F-001 |
| M0-03 — Complete identity, key, and certificate design | Define identity vs. device keys, generation/provider support per Android API, hardware-backed limitations, rotation, compromise/recovery, certificate chain/profile, key usage/EKU/SAN, peer binding, and failure cases; distinguish protected-at-rest storage from export/recovery; state which properties depend on the selected protocol; obtain security review. | F-008–F-009; 03, 04, 09, 12 |
| M0-04 — Freeze the wire/security contract | After M0-02, select canonical serialization and byte order; define version/suite negotiation and transcript binding; specify frame bounds and all control/data fields, IDs and scopes, signature/MAC preimages, sender/conversation/reply/ACK context, nonce/counter exhaustion, replay rules, metadata disclosure, error handling, fragmentation/reassembly, resource limits, and extension policy; generate only protocol-appropriate vectors; review downgrade and malformed-input behavior. | F-006–F-007, F-013–F-014, F-031; 03a, 04, 08, 12 |
| M0-05 — Approve transport and discovery boundaries | Define transport establishment vs. authenticated-channel types so callers cannot send application data before peer authentication; select/verify certificate and TLS profile; specify Wi-Fi/hotspot discovery, manual/QR fallback, rotating discovery-ID encoding/lifetime, visibility, abuse limits, transport switching, cancellation, backpressure, errors, timeouts, and API 29–37 permission/target behavior; record residual metadata risks. | F-009, F-018, F-023, F-031; 01, 03, 03a, 07, 12 |
| M0-06 — Finalize trust and mutual-approval behavior | Define every state/transition and local send gate; persist ACCEPTED with the durable final-ack outbox atomically; specify retry/retention, restart, duplicate, simultaneous invitations, cancellation, expiry, replay, and bounded encrypted quarantine; distinguish local block, relationship revocation, device revocation, and identity revocation; define offline propagation, queued/in-flight traffic and re-establishment; bind deterministic tests to the approved state machine. | F-015–F-016, F-021; 04a, 03a, 05, 08, 12 |
| M0-07 — Decide data, backup, and recovery policy | Obtain the explicit R-22 choice for identity recovery vs. readable-history/ciphertext-only restore; approve archive/key hierarchy, KDF parameters, salt/nonce/AAD, password enrollment and failure behavior, DEK/KEK invalidation/rotation, database/session migration, deletion limits, recovery UX, and supported anti-rollback claims; never claim secure erase or rollback detection without evidence. | F-010–F-012; 01, 04, 08, 09, 12 |
| M0-08 — Complete selected architecture contracts | Keep `02-System-Architecture.md` as the owner-selected source map and reconcile `PROJECT-MAP.md`; complete dependency direction, ownership, public APIs, DI scope, lifecycle, cancellation, event ownership, errors, backpressure, storage boundaries, test ownership, authenticated-channel boundary and optional-module failure behavior; document migration/extension rules. | D-010, F-023; 02, PROJECT-MAP, 03, 05, 06 |
| M0-09 — Reconcile requirements, features, tests, and docs | Make requirements independently testable; specify mandatory blocking behavior (discovery/invitations/messages/calls and existing-session behavior); set first-release multi-device policy; reconcile STUN/TURN requirements; distinguish user-visible delivery states from internal persistence; complete feature dependencies and milestone mapping; map requirements→design→decision→test; reconcile test IDs/counts and planned vs. executed status; validate document links, references, and authority. | F-020–F-030; 01, 05, 06, 08, 10, FEATURE-REGISTER, traceability-matrix, DOCUMENTATION-MAP |
| M0-10 — Conduct independent review and close Gate A | Provide the selected protocol, architecture, key lifecycle, wire format, trust machine, data/recovery model, threat model, and residual-risk register to qualified independent reviewers; record findings and dispositions; owner reviews every applicable current decision and any explicit risk acceptance; update the canonical findings register with evidence; owner records M-0 closure. | Gate A and F-001; 00, 02, 03, 03a, 04, 04a, 09, 12, M-0-CLOSURE-PLAN |
| M0-11 — Prepare M-1 entry package (not implementation) | Verify a coherent Kotlin/Gradle/AGP/JDK/Android SDK/plugin matrix, licenses, security advisories, native toolchain/ABI needs, dependency verification and SBOM approach; finalize the approved module/API contracts, schema/migration plan, test plan, documentation checks, CI/governance requirements, and M-1 scope; owner explicitly authorizes M-1 separately. | F-019–F-025; dependency-register, 02, 08, 09, M-0-CLOSURE-PLAN |
| M0-12 — Evaluate established protocol candidates and implementation libraries separately | Compare established protocol candidates (for example MLS or Signal-protocol implementations) separately from primitive/library candidates (for example libsodium or Tink); verify protocol coverage, Android integration, API stability, build requirements, licensing, maintenance and independent-review evidence | M0-02.07; dependency-register, F-001-Cryptographic-Protocol-Decision.md |
| M0-13 — Evaluate networking/transport candidates | Record candidates (P2pKit, NullChat, native Wi-Fi Direct/LAN/BT, Nearby Connections, Knit, Ripplo); verify real-device availability, permissions, lifecycle, reliability, security; produce comparison | M0-05.01–M0-05.03; 03-Network-and-Transport-Architecture.md |
| M0-14 — Evaluate security standards/tools | Record candidates (OWASP MASVS/MASTG, OWASP Secure Agent Playbook, MobSF, Semgrep, OSV-Scanner, Gitleaks); verify coverage of LocalConnect security acceptance criteria | M0-03.03–M0-07.09; 12-Threat-Model-and-Security-Review.md |
| M0-15 — Evaluate testing/CI tools | Record candidates (Kotest, Turbine, kotlinx.fuzz, Jazzer, Detekt, ktlint, dependency-analysis); verify protocol/state-machine/fuzzing/CI coverage | M0-09.03–M0-09.04; 08-Testing-and-Release-Acceptance.md |
| M0-16 — Evaluate AI agent skills | Record candidates (OWASP Secure Agent Playbook, Trail of Bits Skills, Engineering Skills); verify audit, testing, review workflows; compare with existing 31 project skills; remove overlap | M0-01.02; AGENTS.md, rules/*, skills/* |

### M-0 atomic task ledger

The workstream rows above are summaries, not executable tasks. Create and accept the atomic task IDs below independently. Dependencies are evidence gates; unrelated source research may proceed in parallel.

| Task ID | One-task objective | Prerequisite | Required output / acceptance |
|---|---|---|---|
| M0-01.01 | Verify repository baseline and documentation inventory | None | Branch, full commit, clean/dirty status, tracked source/build files and audit date recorded; no stale hash copied forward. |
| M0-01.02 | Reconcile instruction/document authority | M0-01.01 | AGENTS, CLAUDE, Copilot instructions, WORKING-METHODOLOGY, DOCUMENTATION-MAP, roadmap architecture and legacy plan have no conflicting authority or authorization claims. |
| M0-01.03 | Reconcile decision-register entries | M0-01.01 | All current D-entry statuses, alternatives, approvers, dates and cross-references agree between 00 and `decision-register.md`; resolve ambiguities and preserve individual owner decisions without implying M-0 closure. |
| M0-01.04 | Confirm first-release boundary and milestone placement | M0-01.03 | Owner disposition resolves 01's first-release scope vs. M-7–M-10/M-12 and defines excluded/deferred features. |
| M0-01.05 | Record product choices that block design | M0-01.03 | Owner decisions recorded for multi-device behavior, blocking/revocation, discovery visibility, phone/username, background promises, internet/relay and R-22 recovery; undecided items remain explicitly blocked. |
| M0-02.01 | Research established one-to-one and group protocols | M0-01.03 | Dated primary-source notes distinguish standards, protocol properties, implementations and primitive libraries. |
| M0-02.02 | Compare protocol architectures | M0-02.01 | Evidence-backed comparison covers one-to-one, group, offline, identity, device, transport and mutual-approval integration; includes limitations and residual risks. |
| M0-02.03 | Verify protocol-library candidates | M0-02.01 | Candidate version/release, API stability, maintenance, security review evidence, Android/JDK/NDK/ABI compatibility and interoperability are verified from primary sources or explicitly marked unknown. |
| M0-02.04 | Assess licenses and distribution implications | M0-02.03 | License texts and obligations recorded for the project’s actual distribution model; no unsupported legal conclusion or automatic rejection. |
| M0-02.05 | Specify identity and trust integration options | M0-02.02 | Design explains credential binding, device identity, mutual approval boundary, key package/prekey handling, transport binding and recovery; no protocol is selected by this task. |
| M0-02.06 | Obtain independent protocol review | M0-02.02–M0-02.05 | Qualified independent reviewer provides written findings for the proposed integration; reviewer identity/qualification and scope recorded. |
| M0-02.07 | Record owner protocol decision | M0-02.06 | Owner-approved/rejected decision, rationale, date, exact protocol/library scope and conditions recorded in 00 and F-001. |
| M0-03.01 | Define identity/device key roles and lifecycle | M0-02.07 | Generation, storage, backup/export, rotation, invalidation, compromise and destruction boundaries are consistent across 01/04/09. |
| M0-03.02 | Verify Android key-provider capabilities | M0-03.01 | Per-API/provider algorithm and operation support is evidenced; hardware-backed properties are not assumed where unsupported. |
| M0-03.03 | Approve certificate and TLS profile | M0-03.01–M0-03.02 | One reviewed certificate profile defines chain, constraints, key usage, EKU, SAN, signature/provider, peer binding and failure behavior. |
| M0-04.01 | Select canonical wire serialization | M0-02.07 | Owner-approved serialization and canonical byte rules are consistent across 00/03a/04 and dependency roles. |
| M0-04.02 | Specify frame and control/data schemas | M0-04.01 | Each field has encoding, bounds, ownership, context, confidentiality, authentication and versioning rules; no unexplained or omitted signed fields. |
| M0-04.03 | Specify identifier, replay and acknowledgement semantics | M0-04.02 | Message/control ID scopes, conversation/reply/ACK relationships, deduplication, expiry, retry and counter exhaustion are deterministic. |
| M0-04.04 | Specify resource and transport framing limits | M0-04.02 | Frame size, parsing, allocation, BLE fragmentation/reassembly, timeouts, flow control, error handling and abuse limits are bounded. |
| M0-04.05 | Replace protocol-dependent test assumptions | M0-02.07, M0-04.02–M0-04.04 | T-26/T-35 and related custom X3DH/Double-Ratchet vectors are retired or rewritten to match the selected protocol; no custom vectors are claimed as standard evidence. |
| M0-05.01 | Define authenticated transport API boundary | M0-03.03, M0-04.02 | API types prevent application send/receive before peer authentication; lifecycle, cancellation, errors and backpressure are specified. |
| M0-05.02 | Specify discovery privacy and abuse controls | M0-04.01 | Rotating ID encoding/lifetime, minimal metadata, expiry, user visibility, rate limits, manual/QR fallback and residual correlation risks are approved. |
| M0-05.03 | Reconcile Android API/permission behavior | M0-01.05 | Min/target/compile SDK, API 29–37 coverage, API-37 target gating, picker/manual fallback and denial behavior agree across 01/07/08. |
| M0-06.01 | Specify all mutual-approval transitions | M0-02.07, M0-04.02 | Role/state/guard/action table is deterministic; only local ACCEPTED permits application communication. |
| M0-06.02 | Specify durable approval outbox and crash behavior | M0-06.01, M0-07.06 | Atomic state/outbox transaction, retransmission, cache retention, idempotency and every crash boundary have a testable contract. |
| M0-06.03 | Specify quarantine and resource bounds | M0-06.01 | No pre-acceptance content is decrypted/displayed/notified; encrypted buffer size/count/expiry/overflow/replay bounds are defined. |
| M0-06.04 | Specify block and revocation as separate actions | M0-01.05, M0-04.02 | Relationship/device/identity scopes, signer context, local enforcement, offline propagation, queued/in-flight traffic and re-establishment are distinct and reviewed. |
| M0-07.01 | Inventory and classify stored data | M0-02.07 | Data inventory covers sensitivity, owner, retention, backup, access, deletion, logs, attachments, indexes, WAL and temporary data. |
| M0-07.02 | Model database entities and relationships | M0-07.01, M0-08.01 | Versionable conceptual schema identifies primary/foreign keys, unique constraints, retention and ownership; no unapproved SQL implementation. |
| M0-07.03 | Assign persistence ownership and repository contracts | M0-08.01, M0-07.02 | Each entity has one owning module and documented repository/transaction boundary; no cross-feature database access. |
| M0-07.04 | Specify schema and indexes | M0-07.02–M0-07.03 | Schema supports approved identity/trust/message/queue/attachment needs with constraints, indexes and data validation. |
| M0-07.05 | Specify encryption/key hierarchy | M0-03.01–M0-03.02, M0-07.01 | DEK/KEK, database cipher/provider, wrapping, nonce/AAD, password KDF, rotation and invalidation are approved or explicitly deferred. |
| M0-07.06 | Specify transaction and concurrency contracts | M0-07.03–M0-07.05 | Atomicity/isolation and ownership cover trust outbox, message persistence/ratchet, ACK, queue, transfer and migration operations. |
| M0-07.07 | Specify migration and failure recovery | M0-07.04–M0-07.06 | Schema versioning, migration preconditions, interruption, rollback, corruption quarantine and recovery/reset UX have explicit limits. |
| M0-07.08 | Decide backup and restore behavior | M0-01.05, M0-03.01, M0-07.05 | R-22 separately decides identity recovery and readable-history/ciphertext-only behavior; archive format, KDF, wrong-password and unrecoverable cases reviewed. |
| M0-07.09 | Specify retention, deletion and anti-rollback limits | M0-07.01, M0-07.05, M0-07.08 | Logical deletion, physical purge, recipient copies, backup copies and any crypto-erasure/rollback claim are accurately distinguished and tested in plan. |
| M0-08.01 | Reconcile the selected module map | M0-01.03 | Owner-selected 02 source map reconciles with PROJECT-MAP; modules, responsibilities and allowed dependencies are listed without treating this as a new D-010 approval. |
| M0-08.02 | Specify module and service contracts | M0-08.01, M0-05.01, M0-07.03 | Public APIs, DI scope, lifecycle, event ownership, cancellation, errors, backpressure, storage and testing ownership are documented. |
| M0-09.01 | Reconcile requirements and blocking semantics | M0-01.04–M0-01.05 | Every mandatory requirement is testable; blocking behavior and first-release/multi-device scope are explicit; D-013 and all relevant documents distinguish four user-visible delivery states from any internal Created state. |
| M0-09.02 | Crosswalk feature register to milestones | M0-08.01, M0-09.01 | FEAT-001–FEAT-011 and every requirement feature map to approved milestones/dependencies; FEAT-004 database foundation is moved before M-4; split cross-milestone FEAT-010; missing features remain explicitly unassigned. |
| M0-09.03 | Reconcile test IDs, counts and execution status | M0-02.07, M0-04.05, M0-09.01 | Verify that the 48 catalog item IDs are T-01 through T-47 plus T-41b (47 distinct scenarios; T-35 is a retired historical duplicate of T-26 and is not counted separately); reconcile names, security tests, test levels and requirement links; keep planned and executed evidence separate. The count difference is terminology, not a discrepancy. |
| M0-09.04 | Add minimum-API test coverage plan | M0-05.03 | Test matrix includes API 29 physical coverage or a specifically documented emulator plan and limitation; actual app execution is deferred until authorized implementation. |
| M0-09.05 | Complete requirement/design/test traceability | M0-09.01–M0-09.04, M0-DOC.18 | Every requirement maps to design, decision, milestone, test, evidence owner and status; gaps are listed, not inferred complete. |
| M0-09.06 | Reconcile governance/status snapshots | M0-01.01, M0-DOC.19–M0-DOC.20 | PROJECT-OVERVIEW and M0-REMEDIATION-STATUS branch/hash/status are corrected against verified Git; stale branch-only assertions are removed or labeled historical. |
| M0-10.01 | Perform document-level consistency review | M0-02.07–M0-09.06 | Review 00–12 and supplements against each other; record contradictions, links, IDs, counts, claims, test status and exact dispositions. |
| M0-10.02 | Obtain independent security review and resolve findings | M0-10.01 | Written qualified reviewer report covers the approved protocol, identity, network, wire, mutual approval, data lifecycle and threat model; each finding has owner disposition. |
| M0-10.03 | Record Gate A and M-0 decision | M0-10.02 | Owner records each D decision, residual-risk acceptance, M-0 closure and evidence; no implementation authorization is implied. |
| M0-11.01 | Verify dependency/toolchain candidates | M0-02.07, M0-10.03 | Kotlin/Gradle/AGP/JDK/SDK/plugins/native ABI matrix, versions, licenses, CVEs and provenance are verified; incompatible candidate set is not used. |
| M0-11.02 | Finalize M-1 scope and readiness package | M0-08.02, M0-09.05, M0-11.01 | Before authorization, F-024 has an owner-reviewed database v1 schema, entity/relationship and key/index definitions, encryption boundaries, DAO/repository contracts, migration/rollback policy and test plan; module/API contracts, governance plans and exclusions also have evidence and owner review. This is a design deliverable, not database implementation. |
| M0-11.03 | Obtain explicit M-1 authorization | M0-11.02 | Separate dated owner approval identifies authorized work, limits and exclusions; without it no source/build setup begins. |
| M0-12.01 | Research established protocol candidates and distinct implementation-library candidates | M0-02.07 | Dated primary-source notes distinguish complete protocol implementations from primitive/tooling libraries; compare protocol coverage, Android integration, API stability, maintenance and security-review evidence |
| M0-12.02 | Assess cryptography library licenses and maintenance | M0-12.01 | License texts and obligations recorded; maintenance status and security advisories verified |
| M0-12.03 | Record cryptography comparison and review requirements | M0-12.01–M0-12.02 | Comparison covers protocol requirements, unresolved security questions, independent-review requirements; owner disposition recorded |
| M0-13.01 | Research P2pKit, NullChat, native Wi-Fi Direct/LAN/BT candidates | M0-05.01 | Dated notes on discovery, encrypted sessions, reconnects, file transfer, permissions |
| M0-13.02 | Verify real-device availability and API coverage | M0-13.01 | Hardware availability, Android permissions, target-SDK behavior documented |
| M0-13.03 | Record transport comparison and review requirements | M0-13.01–M0-13.02 | Comparison covers reliability, security, interoperability; owner disposition recorded |
| M0-14.01 | Research OWASP MASVS/MASTG, OWASP Secure Agent Playbook, MobSF, Semgrep, OSV-Scanner | M0-03.03–M0-07.09 | Coverage of LocalConnect security acceptance criteria verified |
| M0-14.02 | Record security standards/tool comparison | M0-14.01 | Tool scope, limitations, resource requirements documented |
| M0-15.01 | Research Kotest, Turbine, kotlinx.fuzz, Jazzer, Detekt, ktlint | M0-09.03–M0-09.04 | Protocol/state-machine/fuzzing/CI coverage verified |
| M0-15.02 | Record testing/CI tool comparison | M0-15.01 | Tool requirements, mandatory vs optional checks documented |
| M0-16.01 | Research OWASP Secure Agent Playbook, Trail of Bits Skills, Engineering Skills | M0-01.02 | Audit, testing, review workflows documented |
| M0-16.02 | Compare with existing 31 project skills; remove overlap | M0-16.01 | Overlap identified; pin reviewed versions; authority preserved |
| M0-16.03 | Record AI skills adoption/rejection decision | M0-16.01–M0-16.02 | Owner disposition recorded; version, limitations, maintenance owner defined |

### M-0 atomic task-status register

All 63 M-0 atomic tasks below are `NOT STARTED` at this revision. Update the status field when a task's prerequisite evidence is complete and work begins; mark `ACCEPTED` only when the required output/acceptance evidence exists and the appropriate owner/reviewer has accepted it. Feature statuses (in `FEATURE-REGISTER.md`) are separate and use their own `PLANNED/IN_PROGRESS/DONE/BLOCKED/SKIPPED/CANCELLED` values.

| Task ID | Status |
|---------|--------|
| M0-01.01 | NOT STARTED |
| M0-01.02 | NOT STARTED |
| M0-01.03 | NOT STARTED |
| M0-01.04 | NOT STARTED |
| M0-01.05 | NOT STARTED |
| M0-02.01 | NOT STARTED |
| M0-02.02 | NOT STARTED |
| M0-02.03 | NOT STARTED |
| M0-02.04 | NOT STARTED |
| M0-02.05 | NOT STARTED |
| M0-02.06 | NOT STARTED |
| M0-02.07 | NOT STARTED |
| M0-03.01 | NOT STARTED |
| M0-03.02 | NOT STARTED |
| M0-03.03 | NOT STARTED |
| M0-04.01 | NOT STARTED |
| M0-04.02 | NOT STARTED |
| M0-04.03 | NOT STARTED |
| M0-04.04 | NOT STARTED |
| M0-04.05 | NOT STARTED |
| M0-05.01 | NOT STARTED |
| M0-05.02 | NOT STARTED |
| M0-05.03 | NOT STARTED |
| M0-06.01 | NOT STARTED |
| M0-06.02 | NOT STARTED |
| M0-06.03 | NOT STARTED |
| M0-06.04 | NOT STARTED |
| M0-07.01 | NOT STARTED |
| M0-07.02 | NOT STARTED |
| M0-07.03 | NOT STARTED |
| M0-07.04 | NOT STARTED |
| M0-07.05 | NOT STARTED |
| M0-07.06 | NOT STARTED |
| M0-07.07 | NOT STARTED |
| M0-07.08 | NOT STARTED |
| M0-07.09 | NOT STARTED |
| M0-08.01 | NOT STARTED |
| M0-08.02 | NOT STARTED |
| M0-09.01 | NOT STARTED |
| M0-09.02 | NOT STARTED |
| M0-09.03 | NOT STARTED |
| M0-09.04 | NOT STARTED |
| M0-09.05 | NOT STARTED |
| M0-09.06 | NOT STARTED |
| M0-10.01 | NOT STARTED |
| M0-10.02 | NOT STARTED |
| M0-10.03 | NOT STARTED |
| M0-11.01 | NOT STARTED |
| M0-11.02 | NOT STARTED |
| M0-11.03 | NOT STARTED |
| M0-12.01 | NOT STARTED |
| M0-12.02 | NOT STARTED |
| M0-12.03 | NOT STARTED |
| M0-13.01 | NOT STARTED |
| M0-13.02 | NOT STARTED |
| M0-13.03 | NOT STARTED |
| M0-14.01 | NOT STARTED |
| M0-14.02 | NOT STARTED |
| M0-15.01 | NOT STARTED |
| M0-15.02 | NOT STARTED |
| M0-16.01 | NOT STARTED |
| M0-16.02 | NOT STARTED |
| M0-16.03 | NOT STARTED |


### M-0 document-by-document execution sequence

These are document editing/review tasks, separate from the milestone execution map. Each step names the source sections and verification required. Respect the prerequisites: do not make protocol-dependent edits normative before M0-02.07; retain unresolved statements as proposals.

| Doc task | Document and sections | Work and completion check | Prerequisite |
|---|---|---|---|
| M0-DOC.01 | `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, rules, templates and relevant skills | Compare authority hierarchy, coding gate, security, delegation, review language and F-026–F-029 skill terminology; report conflicts and update only after owner-approved policy. | M0-01.01 |
| M0-DOC.02 | `00-Project-Charter-and-Decisions.md`, `decision-register.md` | Reconcile all current D-entry statuses, alternatives, consequences, approvals, dates and M-0/M-1 gates; verify no decision is inferred from roadmap wording. | M0-01.03 |
| M0-DOC.03 | `01-Requirements-and-Product-Specification.md` | Review scope table, proposed direction, unresolved questions, J-01–J-07, all R-IDs, blocking/multi-device/STUN-TURN/API-target/recovery decisions; every mandatory requirement has a measurable planned test. | M0-01.04–M0-01.05 |
| M0-DOC.04 | `F-001-Cryptographic-Protocol-Decision.md`, `04-Identity-Trust-and-Security-Protocol.md` | Verify protocol/library evidence and replace contradictory claims, including any “non-normative” text also calling the custom protocol “complete and self-contained”; identify historical custom pseudo-code/tests as non-normative. Cross-check key lifecycle, compromise, recovery and provider support. | M0-02.01–M0-03.02 |
| M0-DOC.05 | `02-System-Architecture.md`, `PROJECT-MAP.md` | Reconcile to the owner-selected 02 source map; document dependency directions, contracts, DI, lifecycle, errors, cancellation, backpressure, storage and testing ownership. Keep unresolved details explicitly gated. | M0-08.01–M0-08.02 |
| M0-DOC.06 | `03-Network-and-Transport-Architecture.md` | Reconcile transport API with authentication boundary; complete TLS/certificate, Wi-Fi/hotspot/manual discovery, privacy rotation, transport switching and API/permission assumptions; mark unverified values. | M0-03.03, M0-05.01–M0-05.03 |
| M0-DOC.07 | `03a-Wire-Protocol.md` | After protocol/serialization decision, define canonical frame/message bytes, IDs, transcript/signature/MAC context, ACK/error/replay/version rules, metadata, size/resource limits and BLE fragmentation; remove incompatible custom assumptions. | M0-02.07, M0-04.01–M0-04.05 |
| M0-DOC.08 | `04a-Mutual-Approval-State-Machine.md` | Reconcile states/transitions, local ACCEPTED send gate, atomic outbox, restart/crash behavior, retries, races, invitation expiry, quarantine, block and each revocation scope. Link each transition to a planned deterministic test. | M0-06.01–M0-06.04 |
| M0-DOC.09 | `05-Messaging-and-Offline-Delivery.md` | Define message lifecycle, internal vs. user-visible states, ordering, unique ID scope, durable outgoing/incoming persistence, authenticated ACK, retry, deduplication and unreachable-peer limitations. | M0-09.01, M0-04.03, M0-07.06 |
| M0-DOC.10 | `06-Calls-Files-and-Groups.md` | Keep Transfer Engine separate; specify user consent, bounds, integrity, safe storage, call stages and serverless limitations; specify group authority/history/removal and require an approved group protocol. | M0-01.04–M0-01.05, M0-02.07, M0-09.01 |
| M0-DOC.11 | `07-Android-Permissions-Background-and-Battery.md` | Reconcile point-of-use permission UX, background modes, stopped/force-stopped promises, API 37 target gating, picker/manual fallback and battery constraints. | M0-01.05, M0-05.03 |
| M0-DOC.12 | `09-Database-and-Data-Lifecycle.md` | Execute DB-DES.01–DB-DES.13 below; remove unsupported cryptographic-erasure/anti-rollback/history claims; ensure storage, recovery, migration and retention match owner decisions. | M0-07.01–M0-07.09 |
| M0-DOC.13 | `08-Testing-and-Release-Acceptance.md` | Reconcile T/S IDs and counts, map each test to requirements/decision/milestone, separate planned from run, make protocol-dependent vectors conditional/replaced, define API 29 plan and reproducible device evidence. | M0-04.05, M0-09.01–M0-09.05 |
| M0-DOC.14 | `10-UI-UX-and-User-Journeys.md` | Align screens, invitation and trust states, error/empty states, permission timing, background controls, accessibility and deferred-feature visibility with approved product behavior. | M0-01.04–M0-01.05, M0-09.01 |
| M0-DOC.15 | `12-Threat-Model-and-Security-Review.md` | Review assets, actors, assumptions, mitigations and residual risk against selected protocol, discovery, transport, trust, data/recovery, abuse and supply-chain decisions; do not describe candidates as controls already deployed. | M0-02.07, M0-03.03–M0-07.09 |
| M0-DOC.16 | `dependency-register.md` | Recheck every version, compatibility range, license, maintenance/security source, native ABI and approval state; reject incompatible combinations and record unknowns rather than guessing replacements. | M0-02.03–M0-02.04 |
| M0-DOC.17 | `FEATURE-REGISTER.md` | Complete feature IDs, module ownership, milestone mapping and dependency edges; correct FEAT-004/FEAT-006/FEAT-007/FEAT-010 sequencing; do not treat incomplete entries as authorization. | M0-09.02 |
| M0-DOC.18 | `traceability-matrix.md`, `DOCUMENTATION-MAP.md`, active/archived finding registers | Map requirement→decision→design→milestone→test→evidence; validate IDs, counts, links and archive labels; keep `M-0-CLOSURE-PLAN.md` as the sole active findings register. | M0-09.03–M0-09.04 |
| M0-DOC.19 | `PROJECT-OVERVIEW.md` | Verify branch, commit, phase, blockers and next steps against actual Git and the active closure plan; do not claim approval or tests that lack evidence. | M0-01.01 |
| M0-DOC.20 | `M0-REMEDIATION-STATUS.md` | Correct or archive its stale branch/hash claims; reconcile its Gate A criteria and findings against `M-0-CLOSURE-PLAN.md`; label historical work as historical. | M0-01.01 |
| M0-DOC.21 | `11-Development-Roadmap.md` | Keep task IDs, gates, dependencies, snapshot, crosswalks, status and work breakdown synchronized with approved requirements and active findings. | M0-09.01–M0-09.06 |
| M0-DOC.22 | `ROADMAP-ARCHITECTURE.md`, `LocalConnect – Master Project Plan.md` | Mark legacy content clearly; correct links/mappings only where needed; ensure no legacy phase map overrides current approved scope or authorizes implementation. | M0-01.02, M0-09.01 |
| M0-DOC.23 | Repository governance and release docs (`SECURITY.md`, CODEOWNERS, PR/issues templates, CI workflows, review templates) | Inventory existing files; define owner/reviewer responsibilities, issue/defect reporting and documentation checks; verify actual workflow runs before claiming CI/governance controls exist. | M0-01.02, M0-11.02 |
| M0-DOC.24 | Map every canonical finding to work and evidence | For each F-001–F-031, link responsible source document, correction task, acceptance evidence, blocking gate/milestone and final disposition; list F-017 only as a historical cross-reference to F-009, not as an independent blocker. Reconcile this roadmap crosswalk with the active closure plan. | M0-09.05, M0-10.01 |
| M0-DOC.25 | Full-document and repository audit | Re-read all changed documents; validate links, IDs, counts, decision/status consistency, finding traceability, test-plan state, scope and clean diff; attach exact evidence and reviewer dispositions to closure record. | M0-DOC.01–M0-DOC.24 |
| M0-DOC.26 | External tooling evaluation (Awesome Reverse Engineered, 100x Engineer) | Register each tool with repository, license, role, priority and adoption status; apply all third-party tool integration rules from rules/planning.md; pilot in isolated project; record adoption/rejection decision, version, limitations and maintenance owner. | M0-DOC.01, M0-DOC.23 |
| M0-DOC.27 | Cryptography evaluation register | Record MLS/KMP, OpenMLS, libsignal, libsodium, Tink candidates; Android integration, API stability, build requirements, licensing, maintenance, security review evidence | M0-12.01–M0-12.03, M0-DOC.04 |
| M0-DOC.28 | Networking/transport evaluation register | Record P2pKit, NullChat, native Wi-Fi Direct/LAN/BT, Nearby Connections candidates; real-device availability, permissions, lifecycle, reliability, security | M0-13.01–M0-13.03, M0-DOC.06 |
| M0-DOC.29 | Security standards/tool evaluation register | Record OWASP MASVS/MASTG, OWASP Secure Agent Playbook, MobSF, Semgrep, OSV-Scanner, Gitleaks; coverage of LocalConnect security acceptance criteria | M0-14.01–M0-14.02, M0-DOC.15 |
| M0-DOC.30 | Testing/CI tool evaluation register | Record Kotest, Turbine, kotlinx.fuzz, Jazzer, Detekt, ktlint; protocol/state-machine/fuzzing/CI coverage | M0-15.01–M0-15.02, M0-DOC.13 |
| M0-DOC.31 | AI agent skills evaluation register | Record OWASP Secure Agent Playbook, Trail of Bits Skills, Engineering Skills; compare with existing 31 project skills; remove overlap; pin reviewed versions | M0-16.01–M0-16.03, M0-DOC.01 |
| M0-DOC.32 | Full-document and repository audit | Re-read all changed documents; validate links, IDs, counts, decision/status consistency, finding traceability, test-plan state, scope and clean diff; attach exact evidence and reviewer dispositions to closure record. | M0-DOC.01–M0-DOC.31 |

#### Mapping from `M0-REMEDIATION-STATUS.md` correction areas

The status report is a historical checklist, not a second active findings register. Re-evaluate each listed correction against the current files, then record its current result in `M-0-CLOSURE-PLAN.md`.

| Status-report area | Roadmap tasks that verify it |
|---|---|
| 3.1 Cryptography and identity | M0-02.01–M0-03.03; M0-DOC.04; M0-DOC.15 |
| 3.2 Wire format and transports | M0-04.01–M0-05.03; M0-DOC.06–M0-DOC.07 |
| 3.3 Mutual approval and messaging | M0-06.01–M0-06.04; M0-DOC.08–M0-DOC.10 |
| 3.4 Database and recovery | M0-07.01–M0-07.09; M0-DOC.12 |
| 3.5 Architecture, requirements and tests | M0-08.01–M0-09.05; M0-DOC.03, M0-DOC.05, M0-DOC.13–M0-DOC.14 |
| 3.6 Registers and governance | M0-01.01–M0-01.03, M0-09.02–M0-09.06; M0-DOC.01–M0-DOC.03, M0-DOC.16–M0-DOC.20, M0-DOC.23–M0-DOC.25 |
| Sections 4–7: toolchain, Gate A, repository facts, change discipline | M0-01.01, M0-10.01–M0-11.03, M0-12.01–M0-16.03; M0-DOC.19–M0-DOC.20, M0-DOC.23–M0-DOC.32 |

### M-0 dependency order

1. M0-01 records the product decisions and unresolved scope without presuming answers.
2. M0-02 precedes protocol-dependent work in M0-03–M0-06 and any protocol-specific tests.
3. M0-07 depends on identity/key design and R-22 owner direction; security review must examine the resulting recovery consequences.
4. M0-08 can be drafted in parallel against the already owner-approved D-010 direction and selected source map; detailed F-023 contracts remain open for acceptance.
5. M0-09 reconciles all affected specifications after decisions are recorded.
6. M0-10 closes Gate A only with written independent review and owner evidence.
7. M0-11 and M-1 authorization are distinct from Gate A closure; no build setup occurs before explicit authorization.
8. M0-12 through M0-16 external tooling/research evaluation may proceed in parallel with M-0 documentation work but must not install, adopt, or depend on any tool before owner review and documentation.

## 4. Database architecture and implementation sequence

Database design is an M-0 deliverable; database implementation begins only after M-1 authorization. The transaction engine, schema-version mechanism, repository contracts, and atomic transaction tests must be established in M-1 because M-4 requires atomic trust-state/outbox commits. M-5 adds message-domain schema; it is not the first milestone to create database infrastructure.

| DB design task | Activity | Prerequisite | Required output / acceptance |
|---|---|---|---|
| DB-DES.01 | Inventory and classify data | M0-07.01 | Entity, sensitivity, owner, source, retention, access, backup, logging and deletion inventory, including WAL, indexes, caches, attachments and temp files. |
| DB-DES.02 | Model entities and relationships | DB-DES.01; approved product requirements | ER/data model with IDs, ownership, cardinality, lifecycle and constraints; identity, trust, invitations, messages, delivery, queue and transfer entities included as applicable. |
| DB-DES.03 | Assign module and table ownership | M0-08.01; DB-DES.02 | One owning module per entity and documented APIs; no direct cross-feature database access. |
| DB-DES.04 | Specify schema, constraints and indexes | DB-DES.02–DB-DES.03 | Versioned schema proposal with primary/foreign keys, unique constraints, indexes, validation, size bounds and deletion behavior. |
| DB-DES.05 | Select and review at-rest encryption/key hierarchy | M0-07.05 | Approved database cipher/provider, DEK/KEK wrapping, nonce/AAD, key invalidation and recovery behavior; platform claims evidenced and limitations stated. |
| DB-DES.06 | Specify DAO/repository contracts | DB-DES.03–DB-DES.05 | Async API, transaction boundary, ownership, cancellation, error mapping, backpressure and test seam documented. |
| DB-DES.07 | Specify transaction and concurrency rules | DB-DES.04–DB-DES.06; M0-06.01 | Atomic trust/outbox, incoming message/ACK, outgoing queue, ratchet update and migration operations documented; isolation, lock ordering, retry/idempotency and crash boundaries testable. |
| DB-DES.08 | Specify migration strategy | DB-DES.04–DB-DES.07 | Schema versioning, migration sequence, preconditions, interruption, rollback/forward-only policy and compatibility with supported upgrades documented. |
| DB-DES.09 | Specify corruption and recovery behavior | DB-DES.05, DB-DES.08 | Detection, quarantine, user notification, backup/reset options and data-loss boundaries specified without forensic guarantees. |
| DB-DES.10 | Approve backup/restore and recovery | M0-01.05, DB-DES.05, DB-DES.09 | R-22 owner decision; archive format, KDF, key custody, contents, wrong-password, new-device identity/history behavior and unrecoverable cases reviewed. |
| DB-DES.11 | Define retention, deletion and cleanup | DB-DES.01, DB-DES.05, DB-DES.10 | Local vs. remote deletion, queue expiry, message/file retention, recipient copies, backups and realistic cryptographic-erasure limits defined. |
| DB-DES.12 | Design database test plan | DB-DES.04–DB-DES.11 | Unit/integration/crash/migration/corruption/recovery/encryption tests mapped to requirements and threat cases; separate planned from executed tests. |
| DB-DES.13 | Define performance and storage budgets | DB-DES.01–DB-DES.12 | Measurable query, migration, disk, WAL, queue and attachment limits with supported-device test method and owner-approved targets. |

### Database implementation tasks

| Task ID | Milestone | Prerequisite | Objective and acceptance |
|---|---|---|---|
| M1-DB.01 | M-1 | Gate B; M0-11.01; owner-approved engine | Configure and initialize only the owner-approved database engine; verify fresh-install opening, lifecycle/close behavior and explicit failure when initialization is unavailable. |
| M1-DB.02 | M-1 | M1-DB.01; approved F-024 schema | Implement approved core entities and relationships with module ownership and lifecycle constraints; schema matches the owner-reviewed design. |
| M1-DB.03 | M-1 | M1-DB.02 | Implement primary/foreign keys, unique constraints, indexes and database-level validation from the approved schema; tests demonstrate referential and uniqueness enforcement. |
| M1-DB.04 | M-1 | M1-DB.02; approved module contracts | Implement approved DAO/repository contracts with ownership, async/cancellation behavior, error mapping and test seams; no feature module accesses another module's tables directly. |
| M1-DB.05 | M-1 | M1-DB.02–M1-DB.03; DB-DES.08 | Implement versioned schema registration and migration runner; fresh-install and each supported upgrade path are deterministic, with no silent fallback on an unknown schema version. |
| M1-DB.06 | M-1 | M1-DB.01; approved DB-DES.05 and key lifecycle | Integrate only the owner-approved at-rest encryption/key-wrapping design and lock/invalidation behavior; wrong-key, missing-key and unavailable-provider cases fail closed. |
| M1-DB.07 | M-1 | M1-DB.04–M1-DB.06; DB-DES.07 | Implement the transaction boundary and concurrency rules; automated tests prove rollback on failure, atomic multi-write commit and idempotency using representative test data. Actual trust/outbox tables are added in M-4. |
| M1-DB.08 | M-1 | M1-DB.05–M1-DB.06; DB-DES.09 | Implement approved corruption detection, quarantine and user-visible recovery/reset behavior; prove data is not silently treated as healthy or overwritten. |
| M1-DB.09 | M-1 | M1-DB.06, M1-DB.08; explicit R-22 owner decision and approved M-1 scope | Implement approved backup/restore integration only when selected; test identity-vs-history behavior, wrong password/key, interrupted restore and unsupported rollback limitations. |
| M1-DB.10 | M-1 | M1-DB.03–M1-DB.09 as in approved scope; DB-DES.12 | Run migration, interruption, rollback/forward-only, corruption and recovery tests on supported test environments; retain reproducible results before M-4 depends on the transaction substrate. |
| M1-DB.11 | M-1 | M1-DB.01–M1-DB.10 as applicable; DB-DES.13 | Measure approved query, migration, disk/WAL, queue and attachment budgets against owner-approved thresholds on the supported device/API matrix; record baselines and regressions. |
| M4-DB.01 | M-4 | M1-DB.01–M1-DB.08, M1-DB.10; M0-06.02 | Add trust/invitation/outbox tables and atomically commit ACCEPTED plus CONFIRM_RECEIVED outbox; crash-injection tests cover commit/send boundaries. |
| M5-DB.01 | M-5 | M4 accepted; M1 database foundation; approved message schema | Add approved conversation/message/receipt/attachment metadata schema and repositories; test uniqueness, ordering, retention and upgrade migration. |
| M5-DB.02 | M-5 | M5-DB.01; F-001 protocol integration approved | Persist ciphertext and protocol session state under the approved transactional/key lifecycle; test atomic message + session updates and recovery. |

M1-DB.09 is conditional on the explicit R-22 decision and approved M-1 scope. Nadeem Abbas approved first-release backup/restore scope on 10 December 2026; the detailed mechanism remains unapproved and must not be implemented from this scope alone. M1-DB.10 covers only recovery behavior included in the later approved implementation contract.

### M-1 repository governance work packages

These are separately tracked M-1 implementation tasks. They may change repository configuration only after Gate A and explicit M-1 authorization. A file's presence is not proof that its workflow or hosting control works.

| Task ID | Prerequisite | Objective | Acceptance evidence |
|---|---|---|---|
| M1-GOV.01 | M-1 project/repository setup | Add documentation validation CI for Markdown links/structure and required project-document checks. | Workflow is required where supported; deliberately invalid documentation fails it; valid repository documents pass with recorded run. |
| M1-GOV.02 | Owner-approved security reporting and support policy | Add and owner-review `SECURITY.md` with supported-version scope, private vulnerability reporting route, response expectations and disclosure policy. | Owner-approved policy exists, reporting route is tested without disclosing a real vulnerability, and repository links resolve. |
| M1-GOV.03 | Owner-approved reviewers and module/path ownership | Add `CODEOWNERS` for security-sensitive code, architecture/docs and release configuration. | Paths map to actual authorized owners/reviewers; a sample PR demonstrates expected review routing. |
| M1-GOV.04 | M-1 project/repository setup; approved contribution policy | Add contribution, issue and pull-request templates with scope, tests, security/privacy impact, migrations and evidence fields. | Templates appear in a test PR/issue flow and require the project-standard information without requesting secrets or private user data. |
| M1-GOV.05 | M1-GOV.01; build/test/analysis workflows available | Configure PR checks for build, formatting/static analysis, tests and documentation validation, with explicit required-check names. | Checks run on a test PR, failures block readiness as configured, and the required-check list matches actual workflow names. |
| M1-GOV.06 | M0-11.01 approved dependency/scanning plan | Configure dependency update, license, vulnerability and provenance/SBOM checks at the owner-approved cadence. | A known test fixture or controlled report proves findings are surfaced and triaged; tool, scope, limitations and run evidence are recorded. |
| M1-GOV.07 | M1-GOV.03, M1-GOV.05; authorized repository admin evidence | Verify branch protection/rulesets for the actual default branch and required PR checks/reviews. | Capture dated owner/admin-visible settings or API evidence; if unavailable, record UNKNOWN and the owner/action needed—never infer protection from CI or a successful PR. |

## 5. Implementation milestones — only after Gate A and M-1 authorization

Each milestone below is a work breakdown, not a feature approval. The listed exit evidence must be adapted to the approved requirements, protocol, module map, and test plan. Status remains NOT STARTED until authorized.

| Milestone | Detailed work packages | Entry conditions | Exit evidence |
|---|---|---|---|
| M-1 — Android foundation and modular structure | M1.1 Record authorized scope. M1.2 Create the approved Gradle project and module skeleton. M1.3 Implement M1-GOV.01–M1-GOV.07: documentation CI, SECURITY.md, CODEOWNERS, contribution/PR templates, required PR checks, dependency scanning and branch-protection verification. M1.4 Implement M1-DB.01–M1-DB.11: initialization, approved core schema/relations/keys/indexes, DAO/repository contracts, versioned migrations, encryption, transactions, corruption/recovery, migration tests and performance budgets. M1.5 Implement core models, result/error conventions, safe logging/redaction, lifecycle and DI contracts. M1.6 Add module dependency enforcement and shared test fixtures. M1.7 Build minimal Compose shell/navigation/accessibility and permission rationale without enabling unapproved network behavior. M1.8 Run clean build and tests; include API 29 emulator/device execution as available and record emulator limitations. | Gate A and separately recorded M-1 authorization; approved module map, compatible toolchain, F-024 schema v1 and migration/test plan, approved recovery scope, and M-1 exclusions. | Reproducible build; required governance checks and verified hosting settings or explicit UNKNOWN; transaction atomicity, encryption failure, migration/corruption/recovery tests; module/API boundary checks; API 29 plan and execution record; no unauthorized dependency; owner accepts M-1 exit. |
| M-2 — Identity and security foundation | M2.1 Implement the approved identity/device credential model. M2.2 Implement key generation using the approved provider. M2.3 Implement protected storage/wrapping and capability checks. M2.4 Implement identity/device key rotation. M2.5 Implement invalidation and compromise recovery. M2.6 Implement approved backup/export and destruction behavior. M2.7 Implement LocalConnect ID/fingerprint display and QR import/export with validation and user confirmation. M2.8 Implement credential serialization, signature verification, trust-anchor handling and error states from the selected protocol. M2.9 Add prekey/session bootstrap only if included by the approved protocol. M2.10 Test invalid keys, unsupported providers/API levels, key invalidation, backup boundary, identity mismatch and recovery failure. | M-1 accepted; M0-02/M0-03 approved; security-reviewed APIs and threat assumptions. | Cross-device identity verification evidence, supported API/provider matrix, key lifecycle tests, no private-key logging/export outside approved flow, Security Engineer review. |
| M-3 — User-mediated local transport and authenticated channel | M3.1 Implement owner-approved QR/manual endpoint exchange; automatic NSD/mDNS discovery is deferred unless later approved. M3.2 Establish Wi-Fi/hotspot transport using approved endpoint details. M3.3 Implement bounded transport framing and validate received lengths/types before allocation or dispatch. M3.4 Establish the approved authenticated channel and bind peer credentials to expected identity. M3.5 Expose application-send capability only after authentication. M3.6 Implement cancellation, lifecycle, timeouts, errors, backpressure and network-change behavior. M3.7 Test QR/manual setup, hotspot, malformed input, permission/target behavior and two-device communication; automatic discovery tests are later-scope only. | M-2 identity; M0-04/M0-05 approved; F-018 platform/permission behavior and certificate profile settled. | Two-device authenticated channel; negative tests prove unauthenticated peers cannot send application data; API/device evidence and resource-limit results recorded. |
| M-4 — Mutual approval and trust | M4.1 Implement the approved invitation/acceptance state machine and signed transcript. M4.2 Enforce local ACCEPTED state as the sole application communication gate. M4.3 Use the M-1 transaction substrate and implement M4-DB.01: atomically persist final ACCEPTED state plus durable acknowledgement outbox. M4.4 Implement idempotent retry and cached-response replay. M4.5 Implement restart recovery, expiry, cancellation and simultaneous-invitation resolution. M4.6 Bound and protect pre-acceptance quarantine; prohibit decrypt/display/notify before local acceptance. M4.7 Implement local block behavior. M4.8 Implement relationship revocation. M4.9 Implement device revocation. M4.10 Implement identity revocation. M4.11 Enforce offline propagation, queued/in-flight traffic and session termination rules. M4.12 Test every transition, crash point, duplicate, replay, lost ack, race, blocked/revoked sender and reconnect. | M-3 authenticated transport; approved M0-06 contract/typed revocation; accepted M1-DB.01–M1-DB.08 and M1-DB.10 transaction/migration/corruption evidence. | Deterministic two-device state tests; transaction fault-injection, crash/restart and retransmission evidence; unauthorized communication blocked at every public API; independent security review findings resolved. |
| M-5 — One-to-one messaging and local persistence | M5.1 Implement approved conversation/message models and M5-DB.01 schema/repositories on the M-1 database foundation. M5.2 Integrate the F-001-selected session protocol behind approved APIs; do not implement primitives/protocol ad hoc. M5.3 Implement M5-DB.02: persist ciphertext/session state transactionally per approved design. M5.4 Implement chat UI, local history, internal Created persistence status, and user-visible Queued/Transmitted/Delivered/Read states without conflation. M5.5 Implement authenticated delivery/read receipts only where approved, with privacy controls. M5.6 Handle duplicate IDs, ordering, process restart, migration, corruption and storage exhaustion. M5.7 Test online one-to-one messaging, E2E behavior, database encryption, restart, migration, UI state and malformed messages. | M-2/M-3/M-4 accepted; protocol, R-22, schema and message lifecycle approved. | Two-device E2E message evidence; persistence/migration tests; delivery-state semantics match D-013; no message/call before mutual acceptance. |
| M-6 — Sender-side offline delivery | M6.1 Persist outgoing messages before sending. M6.2 Implement approved queue ownership, retry/backoff, expiry, cancellation and user-visible state transitions. M6.3 Make delivery retry idempotent using the approved message-ID scope. M6.4 Authenticate acknowledgements and persist received messages before acknowledging. M6.5 Reconcile network changes and app restart without message/key reuse or duplicate user-visible delivery. M6.6 Enforce queue size, age, storage and abuse limits. M6.7 Test offline→online, repeated reconnect, lost/duplicate ack, crash at transaction/send boundaries, and unreachable-recipient messaging. | M-5 accepted; D-006 and delivery/expiry rules approved. | Reconnect delivers once; authenticated acknowledgements and crash-recovery tests pass; UI makes no immediate-delivery promise when no peer/relay is reachable. |
| M-7 — File sharing | M7.1 Approve transfer types, consent UX, maximum size, quota, retention and cancellation rules. M7.2 Specify separate Transfer Engine/API and storage ownership. M7.3 Implement bounded chunk framing and authenticated transfer metadata. M7.4 Implement resumable offsets, duplicate/missing-chunk handling and restart recovery. M7.5 Verify content integrity before finalization. M7.6 Write to quarantine/temp storage; validate names/types/size; atomically move verified files to user-visible storage. M7.7 Require user acceptance before receiving and explicit open action; never auto-execute/open received content. M7.8 Implement pause/resume/cancel, cleanup, low-storage and interruption behavior. M7.9 Test tampering, truncation, duplicate/out-of-order chunks, resume, size/quota, cancellation and data remnants. | M-3/M-4 secure channel and trust; M-5 persistence; approved transfer threat model and limits. | Resumable transfer evidence, integrity verification, safe-storage tests, resource limits and user-consent behavior accepted. |
| M-8 — Bluetooth fallback | M8.1 Approve Bluetooth use cases and transport/API choice (BLE GATT/RFCOMM as applicable). M8.2 Implement point-of-use permission UX and target-SDK handling. M8.3 Implement authenticated discovery/connection without exposing stable identity in advertisements. M8.4 Negotiate and validate MTU behavior. M8.5 Implement bounded fragmentation/reassembly and flow control. M8.6 Handle fragment timeout, duplicate, missing, reordered and malformed data. M8.7 Bind Bluetooth to the approved trust/session and cross-transport policy. M8.8 Test API/device matrix, denied permissions, low MTU, disconnect/reconnect and resource exhaustion. | M-3/M-4/M-5 accepted; approved Bluetooth scope, wire encoding and permission design. | Interoperability evidence on supported real devices; bounded reassembly; no trust bypass; transfer limits match approved requirements. |
| M-9 — Voice and video calling | M9.1 Specify calls as a state machine with trusted-contact-only authorization, consent, signaling, timeout and termination. M9.2 Implement one-to-one local voice first, including audio focus, microphone permission, foreground-service constraints and recovery. M9.3 Test Wi-Fi loss/network switching and call cleanup. M9.4 Add video only after voice stability, with camera permission, adaptive media/bandwidth, privacy indicators and resource release. M9.5 Define app-background/stopped behavior and do not promise serverless incoming-call reliability. M9.6 Defer internet/group calling to their own approved scope. | M-3/M-4; M-5 secure session; M-6/network recovery; approved media/signaling and Android background decisions. | Two-device audio/video evidence for authorized scope; permission/service lifecycle tests; no calls to untrusted contacts; performance and cleanup results. |
| M-10 — Group communication | M10.1 Approve group requirements, authority, invitations, membership synchronization and history-access policy. M10.2 Select and independently review an established group protocol/library; do not assume MLS until D-009 is approved. M10.3 Implement group creation, invitation, join, leave, removal, concurrent changes and state recovery. M10.4 Rotate group epoch/key state after membership changes; enforce that removed members cannot read future messages. M10.5 Define delivery/ordering, offline commits, device changes, abuse/reporting and group limits. M10.6 Test membership races, removed-member exclusion, state divergence, recovery, and protocol interoperability. | M-2 security/key design; M-4 trust; M-5/M-6 messaging; approved group protocol and owner decisions. | Independent protocol review; test evidence for membership and key updates, including removed-member future-message exclusion; explicit history policy. |
| M-11 — Security, reliability, performance, and battery hardening | M11.1 Re-run the threat model against the shipped implementation and update residual-risk owners. M11.2 Run protocol/packet fuzzing with bounded CPU, memory, input size and no unintended state mutation. M11.3 Test abuse/rate limits, malformed data, replay, impersonation, downgrade, compromised/revoked credentials, storage corruption and crash consistency. M11.4 Measure battery, discovery, online/offline delivery, transfer, call and migration performance on the supported device/API matrix, including API 29 physical evidence or a documented emulator limitation. M11.5 Review dependency/SBOM/license/CVE status and reproducible build provenance. M11.6 Conduct independent security review and resolve or obtain explicit risk acceptance for findings. M11.7 Verify accessibility, localization, privacy and permission UX. | Feature milestones in release scope; security test plans and supported-device matrix approved. | Reproducible test, security, performance and battery reports; API 29 evidence/limitations; all critical findings closed or owner-accepted; targets measured rather than assumed. |
| M-12 — Release readiness and owner go/no-go | M12.1 Owner approves the exact release feature set; do not assume M-7–M-10 are first-release features. M12.2 Verify all included requirements map to passing tests and evidence; deferred features are clearly excluded. M12.3 Complete store/privacy disclosures, permissions, data/backup behavior, support and incident response documentation as applicable. M12.4 Verify release signing/key custody, versioning, migration/upgrade path, software deployment rollback and artifact provenance; do not imply cryptographic anti-rollback. M12.5 Run full regression and release-candidate test matrix on supported devices/APIs. M12.6 Review unresolved risks, known limitations, dependency inventory and documentation. M12.7 Obtain independent security review closure and explicit owner release approval. | Owner-defined release scope; M-11 evidence; all release blockers dispositioned. | Signed release checklist, test reports, artifact/hash/provenance, user-facing limitations, owner go/no-go record. |
| M-13 — Optional Internet P2P | M13.1 Confirm user need and owner approval; local operation must remain independent of internet services. M13.2 Decide peer connection-information exchange/signaling. M13.3 Decide STUN/TURN and relay operation, cost, privacy, retention and abuse controls. M13.4 Select and review WebRTC/ICE/networking dependencies and security boundaries. M13.5 Implement opt-in cross-network connectivity without weakening identity, mutual approval, E2E encryption or revocation. M13.6 Test NAT/firewall cases, relay unavailable, connectivity loss, metadata disclosure, consent and fallback to local transport. M13.7 Publish explicit limitations; do not promise connectivity through every NAT/network. | M-3/M-4/M-5/M-6 accepted; owner-approved internet/relay policy and reviewed dependencies. | Cross-network test matrix and security review; opt-in/relay behavior documented; local-only mode still operates without internet. |
| M-14 — Post-release maintenance (ongoing) | M14.1 Triage user reports, defects and security reports under documented severity/response ownership. M14.2 Monitor OS/API, dependency, license and vulnerability advisories. M14.3 Reproduce and track defects with affected versions/devices and privacy-safe logs. M14.4 Patch through reviewed, tested changes with migration/rollback plans. M14.5 Re-run affected regression/security/device tests and publish update notes/known limitations. M14.6 Maintain signing-key custody, release provenance, support and incident response. M14.7 Reassess roadmap and compatibility after each maintenance release. | Begins after first owner-approved release; can proceed independently of M-13. | Each update has linked defect/security evidence, tests, review, versioned artifacts, user-facing notes and owner release approval. |

### Implementation milestone atomic task ledgers — M-1 and M-2 (detail)

The milestone rows above are summaries. Each milestone requires its own atomic task ledger before implementation; this section provides the full detail for M-1 and M-2 as the pattern. M-3 through M-14 must each receive their own atomic task ledger (prerequisites, affected files/modules, acceptance tests, measurable thresholds, evidence location, and acceptance criteria) before any task under that milestone may start.

| Task ID | Milestone | Prerequisite | Affected files/modules | Objective and acceptance evidence |
|---|---|---|---|---|
| M1-T.01 | M-1 | Gate A; Gate B; M0-11.01 approved toolchain | `settings.gradle.kts`, `build.gradle.kts` (root + app/core/modules), `gradle/wrapper/` | Initialize the owner-approved Gradle project and module skeleton only; clean build passes on supported JDK; no app source or network behavior enabled. |
| M1-T.02 | M-1 | M1-T.01 | `app/`, `core/`, `services/`, `transport/`, `features/` directory skeleton | Create approved module directories and dependency graph; module dependency enforcement check passes; no cross-feature direct access. |
| M1-T.03 | M-1 | M1-T.02; owner-approved CI config | `.github/workflows/documentation.yml` | Documentation validation CI runs on Markdown links/structure; invalid docs fail the workflow; valid docs pass. |
| M1-T.04 | M-1 | M1-T.02 | `SECURITY.md`, `CODEOWNERS` | Owner-approved security policy and code-owner routing exist; a sample PR demonstrates expected review routing. |
| M1-T.05 | M-1 | M1-T.03, M1-T.04 | Contribution/PR/issue templates | Templates require scope, tests, security/privacy impact, migrations and evidence fields; appear in a test PR/issue flow. |
| M1-T.06 | M-1 | M1-T.01–M1-T.05; M1-DB schema plan approved | `core/database/` skeleton | Initialize only the owner-approved database engine; fresh-install open/close lifecycle verified; explicit failure when initialization unavailable. |
| M1-T.07 | M-1 | M1-T.06; owner-approved F-024 v1 schema | `core/database/` schema/DAOs | Implement approved core entities/relationships with module ownership; primary/foreign keys, unique constraints, indexes and DB-level validation enforced by tests. |
| M1-T.08 | M-1 | M1-T.07; DB-DES.08 | `core/database/` migration runner | Versioned schema registration and deterministic migration runner; fresh-install and each supported upgrade path verified; no silent fallback on unknown schema version. |
| M1-T.09 | M-1 | M1-T.06–M1-T.08; approved DB-DES.05 | `core/database/` encryption layer | Integrate only owner-approved at-rest encryption/key-wrapping; wrong-key, missing-key and unavailable-provider cases fail closed. |
| M1-T.10 | M-1 | M1-T.04–M1-T.09; DB-DES.07 | `core/database/` transaction layer | Atomic multi-write commit, rollback on failure and idempotency proven by automated tests with representative data. Trust/outbox tables added in M-4. |
| M1-T.11 | M-1 | M1-T.06–M1-T.10; DB-DES.13 | Device/API test matrix | Query, migration, disk/WAL, queue and attachment budgets measured against owner-approved thresholds; baselines and regressions recorded. |
| M2-T.01 | M-2 | M-1 accepted; M0-02/M0-03 approved | `services/identity/` | Implement approved identity/device credential model; key roles, lifecycle and recovery boundaries consistent across 01/04/09. |
| M2-T.02 | M-2 | M2-T.01; approved provider | `services/identity/` keystore wrapper | Key generation using the approved provider per Android API; hardware-backed properties not assumed where unsupported. |
| M2-T.03 | M-2 | M2-T.02 | `services/identity/` storage | Protected storage/wrapping and capability checks; no key export outside approved flow. |
| M2-T.04 | M-2 | M2-T.03 | `services/identity/` rotation/invalidation | Identity/device key rotation, invalidation, compromise recovery and destruction implemented per approved APIs. |
| M2-T.05 | M-2 | M2-T.04 | `services/identity/` QR/display | LocalConnect ID/fingerprint display and QR import/export with validation and user confirmation. |
| M2-T.06 | M-2 | M2-T.05; F-001 protocol integration approved | `services/identity/` credential serialization | Credential serialization, signature verification, trust-anchor handling and error states from the selected protocol only — no ad-hoc primitives. |
| M2-T.07 | M-2 | M2-T.06 | Device/API matrix test suite | Invalid keys, unsupported providers/API levels, key invalidation, backup boundary, identity mismatch and recovery failure tested; Security Engineer review completed. |

### Implementation milestone atomic task ledgers — M-3 through M-14 (template)

M-3 through M-14 each require their own atomic task ledger before implementation. For each milestone, create a table with the same columns as above (Task ID, Milestone, Prerequisite, Affected files/modules, Objective and acceptance evidence), covering every numbered subtask in Section 5 as an independent task. Prerequisites must reference accepted upstream milestones/tasks only. No task under M-3 through M-14 may start until its milestone's atomic ledger is complete and owner-reviewed.

**Important:** Atomic task ledgers for M-3 through M-14 are implementation-ready artifacts; they may be drafted in parallel with M-0 documentation work but must not be executed (no code, Gradle setup, or dependency adoption) until Gate A and explicit M-1 authorization are recorded.

## 6. Deferred and unassigned feature work

The requirements package identifies features that do not yet have an approved milestone assignment. Keep them out of implementation scope until `FEATURE-REGISTER.md` is completed and the owner accepts the release plan.

| Requirement | Feature | Planning action before implementation |
|---|---|---|
| R-15 | Message editing/deletion | `DF-R15.01`; candidate M-5 only after owner scope approval. Define edit history, local vs. remote deletion, retention, UX and test semantics; align with data-erasure limits. Evidence: approved lifecycle/recipient behavior, deletion limits and regression cases. |
| R-16 | Replies/reactions | `DF-R16.01`; candidate M-5 only after owner scope approval. Define parent references, reaction authorization, ordering, privacy and offline reconciliation. Evidence: approved wire/data semantics, abuse bounds and deterministic tests. |
| R-17 | Voice messages | `DF-R17.01`; candidate M-5 messaging plus M-7 transfer only if separately approved. Define format, size/duration, encryption, consent, storage and transfer behavior. Evidence: threat/resource/retention design and interruption/integrity test plan. |
| R-18 | Conversation search | `DF-R18.01`; candidate M-5 only after owner scope approval. Define local indexing, deletion/index consistency and privacy; exclude quarantined or unauthorized content. Evidence: approved index lifecycle, privacy boundaries and deletion tests. |
| R-19 | Message forwarding | `DF-R19.01`; candidate M-5 only after owner scope approval. Define attribution, disclosure, consent and metadata preservation. Evidence: approved UX/wire behavior and forwarding privacy tests. |
| R-20 | Pinned/starred messages | `DF-R20.01`; candidate M-5 only after owner scope approval. Define local vs. shared state and synchronization. Evidence: approved ownership/sync semantics and consistency tests. |
| R-21 | User reporting/abuse | `DF-R21.01`; candidate M-4 trust and/or M-11 hardening, placement unapproved. Define local report export, sensitive-data inclusion, consent, block behavior and absence of central reporting. Evidence: owner-approved abuse/privacy policy, redaction/export tests and retention limits. |
| R-22 | Backup/restore | `DF-R22.01`; owner decision M0-01.05/M0-07.08 and DB-DES.10 precede any M1-DB.09 implementation. Separate identity recovery from readable-history vs. ciphertext-only recovery. Evidence: approved recovery/key format, UX, wrong-key/interrupted-restore tests and stated anti-rollback limits. |

`DF-Rxx.01` items are planning records, not approved feature IDs or milestone authorization. The candidate placement is not a commitment; the owner must accept scope, dependencies, release placement and measurable acceptance criteria in `FEATURE-REGISTER.md` before implementation.

## 7. Cross-document alignment register

The roadmap does not override these source documents. Reconcile each item through M-0 or the named milestone and record evidence in the active finding/decision/traceability registers.

| Cross-document concern | Required roadmap treatment |
|---|---|
| 01 J-01 key-generation/provider statements vs. 04/09 key-lifecycle proposals | Treat key algorithms, provider/API support and export/recovery as unresolved until F-001 and owner approval; reconcile before M-2. |
| 02 module tree vs. PROJECT-MAP | 02 is the selected source map (OD-15); D-010 architecture style is owner-approved. F-023 detailed contracts remain open; M-1 must use the selected map after Gate A and explicit authorization. |
| 03 transport pseudocode exposes `send` before `authenticate` | Require an authenticated-channel boundary and non-sendable unauthenticated type before M-3. |
| 03a payload schemas and protocol-specific tests | Current wire layouts are non-canonical; replace only after protocol/serialization decisions. Do not implement custom X3DH/Double-Ratchet tests as if approved. |
| 04/04a crypto, identity, recovery and revocation | Proposals do not constitute a protocol or product decision; explicitly remove the contradiction describing the custom protocol as both non-normative and “complete and self-contained”; use F-001, R-22 and F-015/F-016 acceptance evidence. |
| 05 delivery state and R-05/R-06 | Preserve the distinction between local persistence, queued, transmitted, delivered and read; test actual guarantees. |
| 06 feature sequencing vs. M-7/M-9/M-10 | File, call and group work each needs independent approval and acceptance; group cryptography is not assumed to be MLS until selected. |
| 07 background and API 37 behavior | Re-verify target-SDK-specific policy before release; compiling against API 37 alone is not the trigger. No always-on or immediate-delivery promise when stopped/force-stopped. |
| 08 release checklist and test catalog | Verify the stated 48 items are T-01–T-47 plus T-41b; reconcile IDs, conditional protocol tests, test levels and planned/executed status before Gate A. Ensure the API 29 matrix requirement is documented before Gate A; record actual app execution only after implementation is authorized. |
| 09 data/recovery/security claims | R-22 and F-010–F-012 remain blockers; no unsupported anti-rollback, secure-erasure or history-recovery promise. |
| 10 UX and permission flows | Approve screen journeys, permission timing, background controls and accessibility alongside the feature being implemented; do not expose unapproved features in navigation. |
| 12 threat model and review | Update with the selected protocol and actual implementation; retain discovery correlation, supply-chain, resource-exhaustion and recovery threats. Independent human review is not replaced by internal review. |
| dependency-register | The listed Kotlin 2.5.0 / Gradle 8.5 / AGP 8.2.0 combination is marked incompatible in the register. Do not use it; verify a coherent supported matrix and licenses before M-1 setup. |
| FEATURE-REGISTER and traceability-matrix | Both are incomplete/proposed. Complete dependencies and requirement→design→test mapping before treating features as authorized or complete. |
| PROJECT-OVERVIEW and M0-REMEDIATION-STATUS | Review-start local and GitHub `main` match at `cbe197c` (`cbe197cf8923bee80b0a5b6cebb18ca517a6318a`); later commits require a new baseline record. |
| 00 decision summary and `decision-register.md` | Current owner approvals, evidence-gated preferences and open clarifications must agree across both registers; individual approval never closes M-0. |
| Governance and legacy docs (`AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `WORKING-METHODOLOGY.md`, `DOCUMENTATION-MAP.md`, `ROADMAP-ARCHITECTURE.md`, Master Project Plan) | Reconcile authority, status, links and legacy labels; governing rules remain above the roadmap, and legacy plans cannot authorize implementation. |

### Finding-to-task traceability (canonical register F-001–F-031)

The active status and full acceptance criteria remain in `M-0-CLOSURE-PLAN.md`; this table is the roadmap crosswalk, not a second findings register. Apply the register's exact acceptance criteria. The A/B/C classification and milestone dependencies for each finding are in `M-0-CLOSURE-PLAN.md` section 9 (WP-5). For each OPEN row, the acceptance-evidence column states what must support its eventual owner/reviewer disposition; do not treat the current status as completion. If F-001 makes a legacy custom-protocol item obsolete, record an explicit owner/reviewer disposition and remove the obsolete claim rather than repairing or implementing that custom protocol. F-017 is a historical reference to F-009 and is not a separate blocker.

| Finding | Responsible source document(s) | Roadmap correction task(s) | Acceptance evidence to attach | Blocking gate / milestone | Current status / disposition required |
|---|---|---|---|---|---|
| F-001 | `04-Identity-Trust-and-Security-Protocol.md`, `03a-Wire-Protocol.md`, `dependency-register.md`, `F-001-Cryptographic-Protocol-Decision.md` | M0-02.01–M0-02.07; M0-DOC.04, .07, .16, .24 | Owner-recorded protocol/library decision, primary-source compatibility and license evidence, qualified independent written review, reconciled specifications. | M-0 Gate A; blocks M-1 authorization and protocol-dependent milestones. | Open; owner and reviewer disposition pending. |
| F-002 | `04-Identity-Trust-and-Security-Protocol.md` | M0-02.07, M0-04.05; M0-DOC.04, .13, .24 | Explicit reviewed retirement of the legacy construction and non-normative vector treatment, or selected-protocol vector evidence. | M-0 Gate A (disposition); legacy vector implementation is not approved. | Open. |
| F-003 | `04-Identity-Trust-and-Security-Protocol.md` | M0-02.07, M0-04.05; M0-DOC.04, .13, .24 | Reviewed retirement of legacy directional-state defects and selected-protocol directional-state specification. | M-0 Gate A (disposition); legacy construction implementation is not approved. | Open. |
| F-004 | `04-Identity-Trust-and-Security-Protocol.md` | M0-02.07, M0-04.05; M0-DOC.04, .13, .24 | Legacy transcript defect is retired or replaced by the selected protocol's actual exchanged transcript. | M-0 Gate A (disposition); legacy handshake implementation is not approved. | Open. |
| F-005 | `04-Identity-Trust-and-Security-Protocol.md` | M0-02.07, M0-04.05; M0-DOC.04, .13, .24 | Selected protocol's normative behavior, limits and persistence contract are accurately referenced and reviewed; no piecemeal custom-ratchet repair. | M-0 Gate A (disposition); legacy ratchet implementation is not approved. | Open. |
| F-006 | `03a-Wire-Protocol.md` | M0-04.01–M0-04.05; M0-DOC.07, .13, .24 | Per-phase/per-transport authentication table, malformed-input handling and protocol-appropriate T-38 plan meet the active register criteria. | M-0 Gate A; blocks M-3 transport. | Open. |
| F-007 | `03a-Wire-Protocol.md` | M0-02.07, M0-04.01–M0-04.05; M0-DOC.07, .13, .24 | SESSION_INIT phase and complete payload/nonce/AEAD/signature encoding are unambiguous and verified against selected-protocol vectors. | M-0 Gate A; blocks M-2/M-3/M-5 protocol implementation. | Open. |
| F-008 | `04-Identity-Trust-and-Security-Protocol.md` | M0-02.07, M0-03.01–M0-03.02; M0-DOC.04, .15, .24 | Identity and device-key roles, exportability, protected wrapping and recovery flow are consistent and independently reviewed. | M-0 Gate A; blocks M-2 identity implementation. | Open. |
| F-009 | `03-Network-and-Transport-Architecture.md` | M0-03.03, M0-05.01; M0-DOC.06, .24 | One standards-verified certificate profile, key usage/provider/API behavior and T-39 plan are internally consistent and reviewed. | M-0 Gate A; blocks M-3 authenticated transport. | Open; sole active certificate-profile finding. |
| F-010 | `09-Database-and-Data-Lifecycle.md`, `08-Testing-and-Release-Acceptance.md` | M0-07.09; DB-DES.09–.12; M0-DOC.12, .13, .24 | Claim no anti-rollback protection now; before any later recovery feature, verify an independent mechanism or retain the unsupported status. T-33/T-41 must match demonstrated guarantees. | M-0 Gate A disposition; mechanism decision before a later recovery/restore feature. | Owner direction recorded; mechanism decision deferred. |
| F-011 | `01-Requirements-and-Product-Specification.md`, `09-Database-and-Data-Lifecycle.md`, `08-Testing-and-Release-Acceptance.md` | M0-01.05, M0-07.08; DB-DES.10, M0-DOC.03, .12, .13, .24 | Record the first-release backup/restore exclusion and future readable-history goal; before a later feature, obtain the final owner policy, matching UX/key lifecycle and T-22/T-40/T-41b plans. | M-0 Gate A disposition; detailed recovery planning before a later recovery feature. | Owner direction recorded; detailed R-22 policy deferred. |
| F-012 | `09-Database-and-Data-Lifecycle.md`, `04-Identity-Trust-and-Security-Protocol.md` | M0-03.01, M0-07.05, .08; DB-DES.05, .10; M0-DOC.04, .12, .24 | Record owner-directed first-release exclusion and future readable-history goal; before a later recovery feature, review the key hierarchy, archive format, KDF/nonce/AAD, enrollment, failure and unrecoverable cases. | M-0 Gate A disposition; detailed recovery design before a later recovery feature. | Owner direction recorded; detailed design deferred. |
| F-013 | `03a-Wire-Protocol.md` | M0-04.02–M0-04.04, M0-05.02; M0-DOC.07, .24 | Complete bounded control/data schemas, IDs/context, metadata, counters, fragmentation, replay and resource limits; updated tests and protocol review. | M-0 Gate A; blocks M-3/M-5/M-8 wire implementation. | Open. |
| F-014 | `03a-Wire-Protocol.md` | M0-02.07, M0-04.01–M0-04.03; M0-DOC.07, .24 | Canonical field encoding, lengths/order, domain separation, signature preimage and authenticated transcript are independently reviewable. | M-0 Gate A; blocks protocol-dependent implementation. | Open. |
| F-015 | `04a-Mutual-Approval-State-Machine.md`, `08-Testing-and-Release-Acceptance.md` | M0-06.01–M0-06.03, M0-07.06; M0-DOC.08, .13, .24 | Atomic ACCEPTED/outbox contract, bounded quarantine, retries/restarts and transaction/send crash tests are specified. | M-0 Gate A; blocks M-4 trust implementation. | Open. |
| F-016 | `04a-Mutual-Approval-State-Machine.md`, `03a-Wire-Protocol.md` | M0-06.04, M0-04.02–M0-04.03; M0-DOC.07, .08, .24 | Separate block/relationship/device/identity revocation semantics cover signatures, offline propagation, queued/in-flight traffic, replay and reconnect tests. | M-0 Gate A; blocks M-4 trust/revocation implementation. | Open. |
| F-017 | Historical source reference: `03-Network-and-Transport-Architecture.md`; canonical owner: F-009 | M0-DOC.06 and F-009 tasks; M0-DOC.24 | F-009 contains the sole certificate-profile acceptance evidence; preserve F-017 only as a historical cross-reference and exclude it from independent blocker counts. | No separate blocker; follows F-009 at M-0 Gate A. | Consolidated into F-009; not independently open. |
| F-018 | `01-Requirements-and-Product-Specification.md`, `07-Android-Permissions-Background-and-Battery.md` | M0-05.03; M0-DOC.03, .11, .24 | Official platform behavior and minimum/target/compile SDK distinction agree across requirements, permissions, README and tests; manual endpoint exchange does not imply a local-transport permission exception. | Class B before first-release Wi-Fi/hotspot transport and permission implementation; automatic discovery deferred. | Scope recorded; platform evidence pending. |
| F-019 | `dependency-register.md` | M0-11.01; M1-GOV.06; M0-DOC.16, .24 | Every adopted candidate has verified compatible toolchain/version, license, maintenance, CVE and Android/ABI evidence; rejected/unknown entries are explicit. | M-1 entry (Gate B); blocks dependency adoption and M-1 setup. | Open. |
| F-020 | `08-Testing-and-Release-Acceptance.md` | M0-09.03–M0-09.04; M1-GOV.01, .04; M0-DOC.13, .24 | Each applicable test has owner, fixtures, API/device/network matrix, reproducible steps and evidence format; actual results are recorded only when run. | M-1 planning and each applicable feature entry; execution evidence is required for feature acceptance, not fabricated at M-1 entry. | Open. |
| F-021 | `05-Messaging-and-Offline-Delivery.md`, `03a-Wire-Protocol.md` | M0-04.03, M0-09.01; M0-DOC.07, .09, .24 | Application/control ID scopes, original sender/reply/ACK context, collision handling and idempotency are explicit and consistent. | M-0 Gate A; blocks M-5/M-6 messaging. | Open. |
| F-022 | `05-Messaging-and-Offline-Delivery.md`, secure-messaging/offline-first skills, `decision-register.md` | M0-09.01, .03; M0-DOC.01, .09, .13, .24 | Owner approved four user-visible states; repository-wide scan passed. Created is internal; the superseded master plan's "Sent" label is historical/non-normative. | M-0 Gate A (four-state terminology decision); Class B (repository-wide verification before delivery-state implementation). | Accepted. |
| F-023 | `02-System-Architecture.md`, `PROJECT-MAP.md`, `03-Network-and-Transport-Architecture.md` | M0-05.01, M0-08.01–M0-08.02; M0-DOC.05, .06, .24 | Owner-approved module map and dependency graph; authenticated-channel boundary and M-1 API/lifecycle/error/backpressure contracts. | M-0 design Gate A and M-1 entry; blocks module creation until approved. | Open. |
| F-024 | `09-Database-and-Data-Lifecycle.md` | M0-07.01–M0-07.07, M0-11.02; DB-DES.01–.13; M1-DB.01–.10; M0-DOC.12, .24 | Approved v1 schema/ownership/keys/indexes/encryption/migration plan before M-1; M-1 entities/DAOs and migration tests after authorization. | M-1 entry; blocks database foundation and M-4 transaction substrate. | Open. |
| F-025 | `traceability-matrix.md`, `08-Testing-and-Release-Acceptance.md` | M0-09.05; M1-GOV.01, .04–.06; M0-DOC.18, .24 | Every applicable requirement maps to a valid test and owner; execution evidence is reproducible and retained. | M-1 and release acceptance; blocks acceptance claims without evidence. | Open. |
| F-026 | `skills/project-planner/SKILL.md` | M0-DOC.01, .24; M1-GOV.01 | Rule references match `AGENTS.md`; review result and documentation CI evidence are recorded. | M-1 hygiene; blocks M-1 readiness if unresolved. | Open. |
| F-027 | `skills/performance-optimization/SKILL.md` | M0-DOC.01, .24; M1-GOV.01 | Rule references use existing `AGENTS.md` rules; validation evidence is recorded. | M-1 hygiene; blocks M-1 readiness if unresolved. | Open. |
| F-028 | `skills/identity-management/SKILL.md` | M0-03.01, M0-DOC.01, .24; M1-GOV.01 | Skill accurately distinguishes identity-key export/recovery from non-exportable device keys and agrees with approved security design. | M-1 hygiene; security-sensitive content remains blocked by M-0 decisions. | Open. |
| F-029 | secure-messaging/offline-first skills | M0-09.01, M0-DOC.01, .09, .24; M1-GOV.01 | Current normative user-facing terms use Queued/Transmitted/Delivered/Read consistently; internal Created is separately labeled. | M-1 hygiene; messaging implementation remains blocked by M-4/M-5 gates. | Accepted. |
| F-030 | `DOCUMENTATION-MAP.md`, `M-0-CLOSURE-PLAN.md`, `traceability-matrix.md` | M0-09.05, M0-DOC.18, .24–.25 | Active/archive links, test IDs, counts and finding crosswalk resolve; each current finding/test is represented once in its canonical mapping. | M-0 Gate A; blocks closure evidence acceptance. | Open. |
| F-031 | `03-Network-and-Transport-Architecture.md`, `03a-Wire-Protocol.md`, `07-Android-Permissions-Background-and-Battery.md`, `12-Threat-Model-and-Security-Review.md` | M0-04.01–M0-04.04, M0-05.02; M0-DOC.06, .07, .11, .15, .24 | No stable identifier in passive discovery; rotating identifier encoding/lifetime, invitation-time identity exchange, visibility, abuse limits and residual correlation risk reviewed. | M-0 Gate A; blocks M-3 discovery and transport. | Open. |

## 8. Provisional feature-to-milestone crosswalk

This crosswalk corrects sequencing conflicts for planning only. It does not complete or authorize `FEATURE-REGISTER.md`; the owner must accept the full dependency graph before implementation.

| Existing feature ID | Roadmap placement | Dependency correction to verify | Minimum feature acceptance evidence |
|---|---|---|
| FEAT-001 Android project skeleton | M-1 | Requires Gate A and explicit M-1 authorization. | Reproducible clean build, approved toolchain, no unauthorized network/security behavior. |
| FEAT-002 Gradle module structure | M-1 | Depends on FEAT-001 and owner-approved canonical module map. | Build graph enforces approved module boundaries; dependency-direction checks pass. |
| FEAT-003 Core module interfaces | M-1 | Depends on FEAT-002 and approved architecture contracts. | Public APIs, lifecycle/errors/cancellation, DI and test ownership match approved contracts. |
| FEAT-004 Database infrastructure (Room candidate; engine not yet approved) | M-1, before M-4 | Depends on FEAT-003 and approved F-024 schema design; engine selection must pass F-019. Provides atomic transaction substrate needed by M-4. | M1-DB.01–.08 and .10–.11 evidence: initialization, approved schema/keys/indexes, repositories, migrations, encryption, atomic transaction, failure/corruption tests and performance results. |
| FEAT-005 Identity manager | M-2 | Depends on approved identity/key design and M-1 database/core interfaces where needed. | Supported provider/API matrix, identity/device lifecycle, verification and recovery-boundary tests; no key exposure. |
| FEAT-006 Trust/connection manager | M-4 | Depends on identity, authenticated transport and M-1 transaction/outbox substrate; FEAT-005 alone is insufficient. | Deterministic approval state tests, atomic ACCEPTED/outbox crash recovery, idempotency, revocation and no-preapproval-send evidence. |
| FEAT-007 Network manager | M-3 | Depends on approved transport APIs; avoid false dependency on trust implementation where only transport authentication is required. | Authenticated-channel capability boundary, cancellation/backpressure/error tests, discovery privacy and resource-bound evidence. |
| FEAT-008 Wi-Fi transport | M-3 | Depends on FEAT-007 and approved authenticated-channel contract. | Two-device LAN/hotspot/manual fallback tests, authentication negative tests, API/permission and malformed-frame evidence. |
| FEAT-009 Bluetooth transport | M-8 | Depends on approved transport abstraction and core trust/session policy; not a prerequisite for Wi-Fi core messaging. | Real-device/API coverage, bounded fragmentation/reassembly, denied-permission and no-trust-bypass tests. |
| FEAT-010 Messaging engine | M-5 and M-6 split | Separate online message/session/persistence from offline queue/retry/ACK; depend on M-4 trust and M-1 database contracts. | M-5 encrypted persistence/order/dedup/receipt evidence plus M-6 reconnect, retry, authenticated ACK and exactly-once user-visible delivery evidence. |
| FEAT-011 Messaging feature UI | M-5 | Depends on messaging engine's approved public contract; UI must not own transport or database internals. | Approved user journeys, accessibility, error/empty states and correct Queued/Transmitted/Delivered/Read display. |
| FEAT-012 onward / R-15–R-22 | Unassigned pending scope review | Create stable feature IDs and edges only after scope and owner approval; use the `DF-Rxx.01` planning rows above meanwhile. | Owner-approved feature contract, dependencies, milestone/release placement, tests and traceability entry. |

## 9. Milestone dependency map

```text
M-0 Gate A (approved requirements, protocol, security and architecture)
  -> separate written M-1 authorization
  -> M-1 foundation
  -> M-2 identity/security
  -> M-3 authenticated Wi-Fi/hotspot transport
  -> M-4 mutual approval
  -> M-5 online one-to-one messaging and persistence
  -> M-6 sender-side offline delivery
  -> M-7 file sharing
  -> M-8 Bluetooth fallback
  -> M-9 voice, then video
  -> M-10 groups
  -> M-11 hardening for the owner-approved release scope
  -> M-12 release gate for the owner-approved release scope
  -> M-13 optional Internet P2P, only if separately approved
  -> M-14 ongoing maintenance after first release, independent of M-13
```

M-14 maintenance begins after the first owner-approved release and continues independently of M-13; it does not wait for Internet P2P. This is the default dependency order, not an instruction to include every milestone in one release. M-7–M-10 and the placement of unassigned R-15–R-22 features relative to the first release require explicit scope confirmation.

## 10. Task-level execution, testing, debugging, and change verification

Before starting any milestone microtask, create or update its tracking entry with:

- Work-package ID and exact objective.
- Permanent unique task ID; do not reuse retired IDs.
- Prerequisite findings, decisions, APIs, modules, and approvals.
- In-scope and explicitly out-of-scope behavior.
- Affected documents/modules and module owner.
- Security/privacy impact and required reviewer.
- Acceptance tests, test environment, measurable thresholds, and evidence location.
- Migration, failure, rollback, and user-data impact where relevant.
- Status: NOT STARTED / IN PROGRESS / BLOCKED / ACCEPTED, with reviewer and date.

Each numbered subtask (for example `M4.3` or `M7.5`) is a separate task record with its own prerequisites, one deliverable, acceptance check and evidence. Milestone rows are grouping summaries; they cannot be accepted as one omnibus task. Split any subtask that still combines independently testable deliverables before implementation.

### Standard task execution sequence

Apply this sequence to each implementation task; research/documentation tasks use the same plan, review, evidence, and status controls without writing application code.

1. **Plan:** State one objective, measurable acceptance criteria, scope/exclusions, affected modules, risks, prerequisites, and required reviewer.
2. **Inspect:** Read the existing implementation and tests; map call sites, module/API dependencies, data ownership, and regression surface before editing.
3. **Design:** Choose the smallest approved change; identify security/privacy boundaries and migration/user-data impact; obtain approval before architecture, protocol, schema-breaking, dependency, or security changes.
4. **Implement:** Make one bounded change following approved interfaces; validate untrusted input and authorization at the receiving boundary.
5. **Unit-test:** Run the smallest targeted unit suite; retain command, environment, result and relevant output.
6. **Integrate:** Run integration/contract tests for affected module boundaries, persistence, transactions and network behavior.
7. **Debug failures (mandatory procedure):**
   1. Stop and preserve the failed run: record task/defect ID, commit, command, build, device/API, configuration and exact failure output. Classify severity and security, privacy, availability and data-loss impact; escalate suspected security or data-integrity incidents through the approved route.
   2. Reproduce on the recorded revision and environment; compare expected and actual behavior, identify required state/preconditions, and reduce to a deterministic minimal reproduction where possible. Record non-reproducible/flaky results without declaring them fixed.
   3. Capture only privacy-safe logs and relevant traces. Redact credentials, message contents, identifiers and private keys; never collect more user data than needed to reproduce.
   4. Perform root-cause analysis across the changed code, callers, module contracts, persistence/transaction boundaries, concurrency, lifecycle, network input and environment. Record evidence and distinguish root cause from symptoms or correlation.
   5. Propose a bounded fix and assess regressions, migrations, data recovery, protocol/architecture/security impact. Obtain required human/security approval before changing approved architecture, schema, dependencies, protocol or security behavior.
   6. Add or identify a regression test that fails on the unfixed revision, implement the root-cause fix, then rerun the reproduction and targeted unit/integration tests. Run affected regression suites and broader checks required by impact; retain exact commands, environment and results.
   7. Complete peer review and independent security review when required; inspect failure paths, logs, resource limits and data effects. Do not delete, weaken, skip or quarantine a failing test merely to make CI green.
   8. Close the defect only with root cause, fix revision, regression evidence, rerun results, review, residual risk, owner disposition and date. If unresolved, keep it linked and BLOCKED with owner and next action; do not mark the task ACCEPTED.
8. **Review:** Complete code review and, where required, independent security review; check authorization, input validation, error paths, resource limits, logging, cancellation and compatibility.
9. **Document:** Update the source specification, test plan/results, feature status, traceability and project overview as applicable.
10. **Verify change:** Review the complete diff; run formatter/static checks and `git diff --check`; confirm only intended files changed and no secret or generated artifact was added.
11. **Commit:** Under the approved repository workflow, commit only after required tests/reviews pass; record the commit ID and verify its file list and parent. Do not claim a push or merge unless confirmed.
12. **Merge/close:** Verify required PR approvals and CI on the actual target branch; after merge, verify the resulting commit and worktree. A merge alone does not satisfy milestone acceptance.
13. **Accept:** Record evidence, reviewer/owner, date and disposition; only then unblock dependent tasks.

### Defect record

Every failed acceptance check that is not immediately resolved in the same task must have a linked defect with: defect ID; reproduction steps; expected and actual behavior; commit/build/device/API/network environment; severity and security/privacy impact; privacy-safe logs; root-cause analysis; fix commit; regression test; rerun results; reviewer and closure date. A failing test cannot be deleted, weakened, or marked fixed without this evidence.

Mark a task ACCEPTED only when its required evidence exists and the appropriate owner/reviewer has accepted it. Keep blocked work visible with the specific decision or evidence required. Update `PROJECT-OVERVIEW.md`, `FEATURE-REGISTER.md`, `traceability-matrix.md`, and the active findings/decision registers when their status changes.

## 11. Approval status and legacy mapping

**Coding NOT authorized.** M-0 is OPEN. No milestone beyond documentation-only M-0 work may start until Gate A and explicit M-1 authorization are both recorded.

The original 15-phase plan in `LocalConnect – Master Project Plan.md` is legacy and superseded where it conflicts with the gated milestones and approved requirements. The approximate phase mapping formerly listed here is not a delivery commitment; use this roadmap and the owner-approved feature/release scope instead.

## 12. Project-wide acceptance and audit checklist

Use this checklist for milestone handoffs and project status reviews. Evidence must be linked to the active register and its exact revision. A planned test, checked-in workflow, or completed document is not a passing implementation test or owner approval.

| Gate | Required project-wide verification | Evidence / disposition |
|---|---|---|
| Before M-0 closure (Gate A) | Every F-001–F-031 has a current owner disposition and mapped correction/evidence; M-0 blockers are resolved or explicitly risk-accepted, later-gate items remain assigned to their entry gate, and F-017 is consolidated into F-009 rather than counted as an independent blocker. | `M-0-CLOSURE-PLAN.md`, this roadmap's finding crosswalk, dated owner disposition. |
| Before M-0 closure (Gate A) | Requirements, decisions, selected protocol, identity/trust/revocation, wire format, architecture, data/recovery and threat model agree; all unresolved choices remain visibly OPEN rather than inferred. | Approved decision entries and reviewed source documents; qualified independent human security review and finding resolutions/risk acceptances. |
| Before M-0 closure (Gate A) | Test catalog count is understood as T-01 through T-47 plus T-41b (48 IDs; 47 distinct scenarios, with T-35 a retired duplicate of T-26); protocol-dependent tests are conditional on the selected protocol; API 29 is represented in the matrix without claiming unrun app execution. | Reconciled test catalog, requirement mapping, planned/executed labels and API/device matrix. |
| Before M-0 closure (Gate A) | Documentation/register links, IDs, finding mapping, delivery-state terminology, legacy labels and repository governance plans have been audited; no stale remote/local baseline claims are copied forward. | M0-DOC.01–M0-DOC.25 evidence and final diff/reviewer record. |
| Before M-1 implementation (Gate B) | Gate A has been accepted and the owner separately records M-1 scope, exclusions, date and conditions; compatible toolchain/dependencies and F-024 schema/migration/test plan are approved. The schema plan is an M-1 entry deliverable, not an M-0 closure condition. | Written M-1 authorization, M0-11.01–M0-11.03 and DB-DES.01–DB-DES.13 records; no authorization inferred from a roadmap edit, merge or Gate A. |
| M-1 completion | M1-DB.01–M1-DB.11 are accepted for the approved scope; M1-DB.09 is implemented only if R-22 includes backup/restore, otherwise explicitly deferred by the owner. All M1-GOV.01–M1-GOV.07 items are evidenced or explicitly owner-accepted as deferred, including actual branch-protection status. | Test reports, CI runs, dependency/SBOM evidence, owner/admin branch rules evidence (or UNKNOWN disposition), migration/performance results and recorded R-22 scope. |
| Each feature/milestone | Approved scope, module owner, dependencies, acceptance tests, security/privacy review, migrations and rollback are recorded; no feature starts while its required upstream milestone or owner decision is blocked. | Updated feature register, traceability, test result/evidence references, review and milestone owner approval. |
| Before release | Only owner-approved release features are included; all applicable requirements map to passing tests and reproducible evidence; security, accessibility, battery, privacy, device/API, signing, support and known limitations are dispositioned. | M-11/M-12 release evidence, independent security review, owner go/no-go, artifact provenance and user-facing notes. |
| After each release | Defects/security reports, OS/dependency advisories, compatibility, data migrations, incident response and user-facing release notes are maintained under M-14. | Linked maintenance task/defect, reviewed patch, regression evidence, versioned artifact and owner release approval. |
