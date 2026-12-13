---
name: automated-testing
description: Unit and integration tests for LocalConnect features. Use to write and run tests for every implementation, ensuring no fake completion claims.
license: Proprietary
compatibility: Android; JUnit; AndroidX Test; Kotlin; Coroutines
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: automated-testing

Responsibility: Unit and integration tests

## When to use

- Writing tests for every new feature or module.
- Running tests after any change.
- Verifying functionality works before claiming completion.

## Behavior

- Write unit and integration tests for every feature.
- Test network scenarios (same-Wi-Fi, hotspot, Bluetooth-only, disconnection, weak conditions).
- Test messaging (online delivery, offline queue, reconnection, duplicates, ordering, DB recovery).
- Test connection states (accept, reject, cancel, repeated, blocked, identity mismatch).
- Test calling (incoming/outgoing, permissions, interruption, network changes, screen lock, background).
- Test security (unauthorized connection, impersonation, replay, invalid QR, key changes, malicious files, group access).

## Outputs

- Test source files (JUnit / AndroidX Test).
- Test run results (pass/fail).
- Record of known limitations.

## Constraints

- Do not claim tests passed without running them (Rule 5).
- Every feature must have independent unit and integration tests.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.