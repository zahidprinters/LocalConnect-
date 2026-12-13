# Feature Dependency & Feature Tracking Register

## Purpose

This register tracks every feature in LocalConnect, its current state, its dependencies, and what depends on it. No feature may begin implementation until all its dependencies are in DONE state. No feature may be marked DONE until its tests pass and documentation is updated.

## Feature ID Format

`FEAT-<number>` — e.g., `FEAT-001`, `FEAT-002`

Feature IDs are assigned sequentially as features are planned. Once assigned, an ID is never reused. Feature IDs use `FEAT-` prefix to distinguish from finding IDs (`F-<number>`) used in the closure register.

## Feature Register

**Status: PLANNING REGISTER.** `APP-###` IDs in `LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md` identify product capabilities; `FEAT-###` IDs here identify delivery work/dependency records and are not a one-to-one identifier mapping. This register tracks implementation state, while the master plan tracks planned scope/order. Neither authorizes work. No feature may begin until Gate A and separate M-1 authorization are recorded.

| Feature ID | Feature Name | Module | Depends On | Blocked By | State | Started | Completed | Notes |
|------------|-------------|--------|------------|------------|-------|---------|-----------|-------|
| FEAT-001 | Android project skeleton | app/ | Gate A acceptance + M-1 authorization | None | PLANNED | - | - | Requires M-0 closure + Gate A acceptance + M-1 authorization |
| FEAT-002 | Gradle module structure | core/, services/, transport/, features/ | FEAT-001 | None | PLANNED | - | - | |
| FEAT-003 | Core module interfaces | core/ | FEAT-002 | None | PLANNED | - | - | |
| FEAT-004 | Encrypted database infrastructure (provider-neutral) | core/database/ | FEAT-003 | F-024 | PLANNED | - | - | SQLite with whole-database encryption approved in principle (D-016); provider/edition/version, key hierarchy, ABI and recovery design remain open. F-024 schema approval is a prerequisite before database implementation. |
| FEAT-005 | Identity manager | services/identity/ | FEAT-004 | None | PLANNED | - | - | |
| FEAT-006 | Trust/connection manager | services/trust/ | FEAT-005, FEAT-007 | None | PLANNED | - | - | Requires identity and authenticated transport; Trust comes after Network (M-4 vs M-3). |
| FEAT-007 | Network manager | services/network/ | FEAT-004 | None | PLANNED | - | - | Network layer provides authenticated transport; does not depend on Trust. |
| FEAT-008 | Wi-Fi transport | transport/wifi/ | FEAT-007 | None | PLANNED | - | - | Bluetooth is M-8 |
| FEAT-009 | Bluetooth transport | transport/bluetooth/ | FEAT-007 | None | PLANNED | - | - | Bluetooth is M-8; depends on transport/network abstraction, not Wi-Fi implementation. |
| FEAT-010 | Messaging engine | services/messaging-engine/ | FEAT-004, FEAT-006, FEAT-007 | None | PLANNED | - | - | Requires database, trust and network contracts; no messaging before mutual acceptance. |
| FEAT-011 | Messaging feature UI | features/messaging/ | FEAT-010, FEAT-006 | None | PLANNED | - | - | UI depends on messaging engine and mutual acceptance gate. |
| FEAT-012 | App splash and startup shell | app/splash/ | M-1 foundation | None | PLANNED | - | - | First shell milestone; no network or feature activation by default. |
| FEAT-013 | Developer/Debug Mode | features/developer/ | FEAT-012, core/logging | None | PLANNED | - | - | Disabled in release; no private-key or plaintext-log export. |
| FEAT-014 | Universal Feature Registry and Hook System | core/feature-registry/, core/hooks/ | FEAT-012 | None | PLANNED | - | - | Independent enable/disable and lifecycle hooks. |
| FEAT-015 | Diagnostics database and redacted logging | core/logging/, core/database/ | FEAT-014 | None | PLANNED | - | - | Error, warning, crash, startup and module-health records only. |
| FEAT-016 | Network capability monitor | services/network/ | FEAT-002, FEAT-015 | None | PLANNED | - | - | Wi-Fi/LAN/hotspot/mobile-data capability reporting. |
| FEAT-017 | Wi-Fi/LAN transport pilot | transport/wifi/ | FEAT-016 | None | PLANNED | - | - | Manual/QR endpoint setup; no unauthenticated application send. |
| FEAT-018 | Mobile hotspot route pilot | transport/wifi/ | FEAT-017 | None | PLANNED | - | - | Host/join behavior and permission failure tests. |
| FEAT-019 | Identity/profile foundation | services/identity/, features/profile/ | FEAT-015 | None | PLANNED | - | - | Protocol/key and provider approval required. Identity is M-2; Wi-Fi transport is M-3 — identity must not depend on transport pilot. |
| FEAT-020 | Mutual approval/trust | services/trust/ | FEAT-019, FEAT-017 | None | PLANNED | - | - | Invitation, accept/reject and local block; D-015 revocation target/scope semantics require clarification before design completion. |
| FEAT-021 | Text messaging and offline queue | features/messaging/, services/messaging-engine/ | FEAT-020, FEAT-010 | None | PLANNED | - | - | Queued/Transmitted/Delivered/Read states only. |
| FEAT-022 | File transfer engine and sharing UI | services/transfer-engine/, features/file-sharing/ | FEAT-021 | None | PLANNED | - | - | Resumable, accepted, integrity-checked transfers. |
| FEAT-023 | Bluetooth fallback | transport/bluetooth/ | FEAT-017, FEAT-020 | None | PLANNED | - | - | Later transport; permission and fragmentation tests. |
| FEAT-024 | Voice calling | features/calling/ | FEAT-021, FEAT-020 | None | PLANNED | - | - | M-9; signaling and media lifecycle remain to be approved. |
| FEAT-025 | Video calling | features/calling/ | FEAT-024 | None | PLANNED | - | - | M-9 after voice; camera/bandwidth/switching tests required. |
| FEAT-026 | Group text/voice/video | features/groups/ | FEAT-021, FEAT-024, FEAT-025 | None | PLANNED | - | - | M-10; requires established reviewed group security protocol. |
| FEAT-027 | Internet/mobile-data P2P route | transport/internet-p2p/ | FEAT-017, FEAT-020 | None | PLANNED | - | - | M-13; optional; no relay or central server implied. |
| FEAT-028 | Backup/restore | core/database/ | FEAT-015, FEAT-019 | None | PLANNED | - | - | First-release scope under consideration; implementation remains blocked on R-22 mechanism, independent recovery review and explicit milestone authorization. |
Add new features by appending rows. Update the State column as work progresses.

The master plan's APP IDs describe planned capabilities, not feature completion. FEAT status may advance only with reproducible implementation/test evidence after authorization; no plan-only row may be marked DONE.

## Feature Dependency Rules

1. A feature may not start (IN_PROGRESS) until all features in its "Depends On" column are DONE.
2. A feature may not be marked DONE until:
   - Its implementation is complete
   - Its tests pass (unit + integration)
   - Regression tests for all "Blocked By" features pass
   - Its documentation is updated
   - Its entry in this register is updated to DONE with completion date
3. If a feature is BLOCKED, no feature that lists it in "Depends On" may start.
4. If a feature is SKIPPED or CANCELLED, all features listing it as a dependency must be re-evaluated.

## Work Template (Per Feature)

For each feature, follow this template:

```
FEATURE ID: FEAT-XXX
FEATURE NAME: <name>
MODULE: <module path>
DEPENDS ON: <list of feature IDs>
BLOCKED BY: <list of feature IDs that block this one>

STEP 1 - PLAN:
  - What this feature does:
  - Which files it creates/modifies:
  - Which modules it affects:
  - Human approval required? (Yes/No + who)

STEP 2 - CHECK:
  - Existing code inspected: (list files)
  - Dependencies identified: (list modules)
  - Regression tests identified: (list tests)
  - No conflicts found: (Yes/No)

STEP 3 - IMPLEMENT:
  - Code written: (list files)
  - Module boundaries respected: (Yes/No)

STEP 4 - TEST:
  - Unit tests written: (Yes/No + file names)
  - Integration tests written: (Yes/No + file names)
  - Regression tests run: (Yes/No + results)
  - All tests pass: (Yes/No)

STEP 5 - REVIEW:
  - Rule compliance checked: (Yes/No + which rules)
  - Self-review completed: (Yes/No)

STEP 6 - MARK:
  - Final state: (DONE / BLOCKED / SKIPPED / CANCELLED)
  - Reason if not DONE:

STEP 7 - DOCUMENT:
  - AGENTS.md updated: (Yes/No)
  - PROJECT-OVERVIEW.md updated: (Yes/No)
  - DOCUMENTATION-MAP.md updated: (Yes/No if needed)
  - PROJECT-MAP.md updated: (Yes/No if needed)
  - Affected SKILL.md updated: (Yes/No if needed)
  - traceability-matrix.md updated: (Yes/No if needed)
```

## Commit Rules

- Commit after every accepted atomic task (per `11-Development-Roadmap.md` change discipline).
- One commit per accepted atomic task only; never commit unverified, broken, or unreviewed changes.
- Commit message format: `docs(F-XXX): <description>` for documentation/remediation work before M-1 authorization; `feat(F-XXX): <description>` or `fix(F-XXX): <description>` only after Gate B explicit M-1 authorization.
- Never leave uncommitted work at the end of a session.
- Never commit broken code.
- A commit does not mean a feature is complete; a feature becomes DONE only when all its tasks are ACCEPTED, tests pass, documentation is updated, and this register reflects the completion date.
