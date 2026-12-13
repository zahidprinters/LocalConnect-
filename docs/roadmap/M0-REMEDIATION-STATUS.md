# M-0 Remediation Status and Final Entry Gate

**Status:** OPEN — NOT READY TO CLOSE  
**Review baseline:** Local `main` and GitHub `main` both point to `cbe197cf8923bee80b0a5b6cebb18ca517a6318a` (cbe197c), independently verified via `git rev-parse origin/main`. Feature branch `feature/complete-plan-remediation` HEAD is `1963733df483664ac0028bf162f08fc1473ab8d1` (1963733), verified via `git rev-parse feature/complete-plan-remediation`. Historical audit baselines (superseded): `fca9861ecaa46ec2ea93e5c4f307e00598693243`, `b5b16b4c98915bb0c6bbc0119da992d5ebd907b2`, `35d229475696a5adcf43b97aed325c8b602d7c68`, `38804700ea5158631d3f6eb437bf7a774b4a24ea`, `32a9a17d81df8cbaf2d88af1836da82145d8bc86`, `dc3bbd9`, `bcfe9d9`, `3e54eaf`, `2d1e6f1`, `45cb2ec`, `f49e568`, and `9a101efca4e3434cdd134440fc982a022d4bbe1c`. **Working branch:** `feature/complete-plan-remediation`; local and `origin/main` baselines are recorded separately above. Subsequent review corrections are uncommitted and documentation-only.
**Purpose:** Authoritative status clarification for M-0 remediation. This document does not approve architecture, cryptography, dependencies, or M-1.

## 1. Non-negotiable implementation gate

M-0 design acceptance and M-1 implementation authorization are separate decisions.

- No application source, Gradle project, wrapper, build configuration, production protocol implementation, or M-1 implementation work may be added until Gate A is accepted.
- Passing Gate A does not itself authorize M-1. The human project owner must separately record explicit M-1 authorization.
- Tests that require application code are planned at Gate A and executed in their implementation milestone; they are not fabricated as preconditions to create that code.
- This remediation work is documentation-only. Do not present it as a declaration that M-0 is closed.

## 2. Items that cannot be closed by an editor

The following require a real decision, evidence, or qualified reviewer. They remain OPEN even if their documentation is clarified.

| Gate | Required owner/evidence | Why it cannot be marked complete here |
|---|---|---|
| Cryptographic protocol (F-001) | Owner selects an established protocol/library after a documented comparison; qualified independent cryptographer reviews the selected integration and threat model | An editor cannot approve a protocol or impersonate an independent cryptographer |
| Identity/history recovery (F-011/F-012 and R-22) | Nadeem Abbas approved first-release backup/restore scope on 10 December 2026; readable-history promise, archive/key design and independent review remain pending | The approved scope is not a mechanism or implementation approval |
| Architecture (D-010/F-023) | D-010 architecture style approved; `02-System-Architecture.md` is the selected source map and `PROJECT-MAP.md` is reconciled | F-023 dependency graph, authenticated-channel boundary and detailed M-1 contracts remain open; no implementation is authorized |
| Dependency/toolchain (F-019) | Owner accepted only the verified incompatibility finding for Kotlin 2.5.0 / Gradle 8.5 / AGP 8.2.0; full version, compatibility, license, CVE, ABI and reproducibility review remains required | No replacement toolchain is selected or approved; F-019 remains open |
| Certificate and key lifecycle (F-008/F-009) | Exact key roles, certificate constraints, provider/API support and independent review | Current specifications do not establish a complete verified profile |
| Protocol/wire format (F-006/F-007/F-013/F-014/F-031) | Selected protocol integrated into a canonical, bounded, authenticated encoding; vectors and review evidence | Current wire document expressly says its payload proposals are non-canonical |
| Mutual approval and revocation (F-015/F-016) | Nadeem Abbas approved atomic ACCEPTED + signed CONFIRM_RECEIVED outbox persistence and a “single revocation action” on 10 December 2026; the latter's typed target/scope meaning remains unclear | Formal contracts, rationale, tests and independent review remain absent; do not implement revocation from an untyped action |
| Independent security review | Written review by a qualified human reviewer, findings and disposition | Internal AI review is not independent external review |
| M-1 authorization | Explicit owner approval recorded with date and scope | No such authorization is implied by this remediation request |

## 3. Corrections required in the existing documentation

The following are verified cross-document defects from the 5 December audit. They must be corrected in the affected source documents and rechecked before Gate A.

### 3.1 Cryptography and identity
- Mark all custom X3DH/ratchet algorithms, pseudo-code, and dependent tests as historical/non-normative. Do not repair or implement them piecemeal. Replace them only after F-001 selects a protocol.
- Remove the statement that a draft is both non-normative and "complete and self-contained".
- Reconcile D-007 and D-009: no custom protocol; distinguish protocol from library and primitive provider; record exact release/tag, supported Android/JDK/NDK toolchain, license review, maintenance and independent audit evidence.
- Do not state that a primitive library alone supplies a secure messaging protocol.
- Define identity-key wrapping, device-key lifecycle, recovery, rotation and destruction only after the protocol/key-role decision.
- Correct certificate BasicConstraints/keyUsage/EKU/SAN and TLS profile as a single reviewed profile. Do not assign keyAgreement to Ed25519.

### 3.2 Wire format and transports
- Choose one canonical serialization and byte-level encoding. Remove the contradiction between the frame overview and the payload section saying serialization is unselected.
- For every signature/MAC, make every signed field present in the payload or define the exact canonical context bytes. Resolve all missing identity, invitation, challenge, timestamp and sender fields.
- Define separate ID scopes for application messages and pre-session/control messages. Include original sender/conversation context in replies and ACKs.
- Define conversation IDs, ACK IDs, replay handling, read-receipt privacy and idempotency.
- Define counter exhaustion, frame/resource limits, error behavior, cleartext metadata disclosure, BLE fragmentation/reassembly/timeout/flow control and transport-switch lifecycle.
- Make authentication state a type-safe API boundary: no send-capable channel is exposed before authentication completes.
- Replace the inaccurate universal NSD fallback with an explicit user-mediated/manual endpoint exchange path when multicast discovery is unavailable.
- Keep stable identity/device identifiers out of passive discovery; specify rotating-ID encoding, lifetime, expiry and abuse controls only in the selected wire protocol.

### 3.3 Mutual approval and messaging
- Define B's ACCEPTED transition as one atomic durable transaction that stores both state and the CONFIRM_RECEIVED outbox item before transmission.
- Specify retry, retention, duplicate handling, restart recovery and bounds for outbox and pre-acceptance quarantine.
- Define simultaneous invitation coalescing and cancellation races deterministically.
- Define local block, relationship revocation, device revocation and identity revocation separately, including offline propagation and already queued/in-flight traffic.
- Specify message ordering and deduplication rather than merely requiring them.
- Correct D-013: it names four user-visible delivery states (Queued, Transmitted, Delivered, Read), not a five-state model. Internal Created state, if retained, must be explicitly separate from user-visible delivery states.

### 3.4 Database and recovery
- Keep R-22 as an explicit owner decision. Remove conflicting unconditional promises about restoring readable history.
- Define DEK/KEK wrapping format, KDF parameters, salt, nonce, AAD, password enrollment, wrong-password handling, rotation, biometric/lock-screen invalidation and unrecoverable cases.
- Do not claim anti-rollback protection without an actual independent rollback anchor.
- Do not promise forensic deletion from ordinary file/key deletion.
- Define historical ciphertext readability after ratchet checkpoint retirement and the exact bounded checkpoint semantics.

### 3.5 Architecture, requirements and tests
- Reconcile `02-System-Architecture.md` and `PROJECT-MAP.md` into one owner-approved module map; until approved, both remain non-normative.
- Define dependency direction, public contracts, DI scopes, event ownership, cancellation, backpressure, error mapping and test ownership before the affected modules are created.
- Add a standalone mandatory blocking requirement and its semantics.
- Reconcile optional STUN/TURN language with requirements that currently call it required.
- Define first-release multi-device behavior.
- Correct test claims: TLS packet capture is not proof of application-layer E2E encryption; random nonce uniqueness is probabilistic; fuzzing must assert bounded CPU/memory and no unintended state mutation.
- Separate planned device/API coverage from tests actually executed. API 29 device evidence is not claimed until a real device run is recorded.
- Align the test catalog and traceability IDs; distinguish test procedures from test cases and report counts consistently.

### 3.6 Registers and governance
- Update all baseline references to the exact verified local/remote current HEAD before Gate A; preserve only explicitly historical snapshots.
- Make `M-0-CLOSURE-PLAN.md` the sole active findings register and label older registers as archived inside the files themselves.
- Correct the archived `findings-register.md` header: the active set is F-001–F-031, not F-001–F-030.
- Reclassify F-026/F-027/F-029 where the skill files already contain the correction; verify every relevant file before accepting the finding.
- Reconcile F-021/F-022 with actual application/control-message ID scopes and skill terminology; do not retain obsolete descriptions as current defects.
- Make AGENTS.md the top-level instruction source. Mark the Master Project Plan as legacy and ensure rules/planning.md does not instruct agents to treat it as higher priority.
- Resolve MIT root LICENSE vs Proprietary skill metadata; define the exact scope of each license.
- Distinguish internal AI review from independent human security review in roles, templates and acceptance criteria.
- Maintain documentation validation CI, SECURITY.md, CODEOWNERS and PR templates; the user-provided audit reports documentation CI passed on its audit-start baseline, and this review independently ran the local validator.
- GitHub reports `main` as unprotected. Ruleset status has not been checked and remains unknown; obtain repository-admin evidence before Gate A.
- Use the A/B/C classification in `M-0-CLOSURE-PLAN.md` section 9 (WP-5) when prioritizing findings; every finding has exactly one primary classification and deferred findings carry a specific milestone dependency.

## 4. Dependency/toolchain correction

The dependency register lists Kotlin Gradle Plugin 2.5.0 alongside Gradle 8.5 and AGP 8.2.0. The official Kotlin compatibility table lists fully supported ranges of Gradle 8.14–9.8.1 and AGP 8.8.2–9.4.1; the registered combination is below both minimums, incompatible and must not be used. No replacement toolchain is selected.

Do not select a replacement version by guess. Before M-1, record the exact tested Kotlin/Gradle/AGP/JDK/Compose compiler or plugin matrix, Android SDK levels, KSP/serialization plugin versions, native NDK/Rust requirements if applicable, ABI coverage, dependency verification, SBOM, license scan and vulnerability scan. The chosen cryptographic library may change the required JDK/NDK toolchain.

## 5. Gate A acceptance evidence

Gate A can be considered only when all applicable items below have explicit evidence and owner disposition:

1. F-001 protocol/library decision is owner-approved and independently reviewed.
2. Identity, device, certificate, session, recovery and revocation models are internally consistent and reviewed.
3. Wire encoding is canonical, complete, bounded, versioned and transcript-authenticated.
4. Mutual approval, durable outbox, replay, offline revocation and simultaneous invitation behavior are deterministic.
5. Database/history recovery behavior reflects the owner's explicit R-22 decision.
6. One architecture/module map and dependency direction are owner-approved.
7. Requirements, tests, traceability, findings, decisions and documentation maps agree.
8. Dependency/toolchain candidates have evidence-backed compatibility and license/security review.
9. Documentation CI and repository governance controls are present and verified, or explicitly accepted as a scoped M-1 prerequisite by the owner.
10. Independent human security review findings are resolved or explicitly risk-accepted by the owner with rationale.

After Gate A, create a separate M-1 authorization record with owner, date, approved scope and exclusions. Until then, coding remains unauthorized.

## 6. Current repository facts at baseline

### 10 December 2026 re-audit

- Local working branch: `feature/complete-plan-remediation`
- Local HEAD: `3ea389ab1bd8f45e20c42c5624863b4580ac5fdd` (`3ea389a`)
- `origin/main`: `cbe197cf8923bee80b0a5b6cebb18ca517a6318a` (`cbe197c`)
- Worktree: clean
- Re-audit scope: documentation and repository history only
- Commit `e54a9b9` falsely changed the closure and decision registers to approved/closed and was reverted locally by `937cca7`; it is not evidence of owner approval or independent review.
- Owner decisions recorded on 10 December 2026: Nadeem Abbas approved D-002, D-003, D-004, D-010, D-014 stable later-discovery identifiers, D-015 a “single revocation action,” D-016 SQLite whole-database encryption direction, D-018 atomic mutual-approval outbox persistence, and first-release backup/restore scope. D-014 conflicts with rotating-ID privacy requirements; D-015 target/scope semantics need clarification. Protocol primitives, app-generated key preference, Signal preference and replacement-toolchain preference remain evidence-gated; no protocol, primitive profile, key provider or toolchain is Gate-A approved.
- Independent reviewer: unassigned. A neutral candidate evaluation and selected-integration Stage B review remain required.
- M-0 remains OPEN and M-1 remains unauthorized.
- Documentation validator: passed locally.

- Default branch: `main`; current local and GitHub HEAD: `cbe197cf8923bee80b0a5b6cebb18ca517a6318a` (cbe197c), independently verified via `git rev-parse origin/main`. Historical audit baselines (superseded) include `fca9861ecaa46ec2ea93e5c4f307e00598693243`, `b5b16b4c98915bb0c6bbc0119da992d5ebd907b2`, `35d229475696a5adcf43b97aed325c8b602d7c68`, `38804700ea5158631d3f6eb437bf7a774b4a24ea`, `32a9a17d81df8cbaf2d88af1836da82145d8bc86`, `dc3bbd9`, `bcfe9d9`, `3e54eaf`, `2d1e6f1`, `45cb2ec`, `f49e568`, `c6ef98dca68d71c00bb2477b79147790834e9fe6`, and `9a101efca4e3434cdd134440fc982a022d4bbe1c`.
- Repository is documentation-only: no app source, Gradle project/wrapper or application build workflow.
- The documentation validator passed locally at review start; the user-provided audit reports documentation CI passed on an earlier baseline. Current CI status was not checked.
- GitHub reports `main` as unprotected. Ruleset status was not checked.
- Re-audit branch is `feature/complete-plan-remediation`; the worktree is clean unless later changes are made after this record.

## 7. Change discipline

For every finding: edit the source document, update the canonical finding status with exact changed paths, record reviewer/owner and date where required, update traceability and maps, then re-read the final files. A wording change is not proof of protocol correctness, test execution or independent review.
