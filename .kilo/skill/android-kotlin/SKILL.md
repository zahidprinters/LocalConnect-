---
name: android-kotlin
description: Android and Kotlin standards for LocalConnect. Use only after M-1 authorization. Approved implementation choices and dependency versions must come from owner-approved registers.
license: Proprietary
compatibility: Android; Kotlin; UI toolkit and build-tool choices pending architecture approval
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: android-kotlin

Responsibility: Android and Kotlin standards

## When to use

- For any Kotlin code or Android implementation in LocalConnect.

## Standards

- Language: Kotlin.
- UI: use only the UI toolkit approved in the architecture decision; Jetpack Compose remains a candidate.
- Architecture: Clean Architecture + modular MVVM.
- Dependency injection: candidate DI technology only; no DI dependency is approved until M-1.
- Async: Kotlin Coroutines and Flow.
- Local database: candidate persistence technology only; no database dependency is approved until F-024 and Gate B.
- Build system: Gradle / Kotlin DSL.
- Permissions requested only when the relevant feature is used.
- Background work: Foreground Services / WorkManager.

## Behavior

- Follow idiomatic Kotlin and Android conventions.
- Keep modules independent; communicate through documented interfaces.
- Request permissions at point of use, not upfront.
- Handle Android background restrictions (process termination, battery optimization).
- Validate all incoming data.

## Constraints

- Coding is not yet authorized for LocalConnect (planning phase).
- Do not introduce major dependencies without human approval.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.