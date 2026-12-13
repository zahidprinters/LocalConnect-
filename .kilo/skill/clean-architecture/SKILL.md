---
name: clean-architecture
description: Maintain architectural boundaries across Clean Architecture layers (Core / Shared Services / Independent Features). Use for any structural change, new module, or layer boundary.
license: Proprietary
compatibility: LocalConnect project; Kotlin, Clean Architecture + modular MVVM
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: clean-architecture

Responsibility: Maintain architectural boundaries

## When to use

- For any structural change, new module, or layer boundary in LocalConnect.
- When verifying module boundaries are respected.

## Layers

- Layer A: Core — application lifecycle, module interfaces, shared models, event interfaces, dependency injection, database infrastructure, security infrastructure.
- Layer B: Shared Services — network manager, connection manager, identity manager, encryption service, notification service, storage service, transfer engine.
- Layer C: Independent Features — messaging, contacts, groups, voice calling, video calling, file sharing, profiles, settings.

## Module independence rules

1. A module must not directly modify another module's private database.
2. Modules must communicate through documented interfaces.
3. A feature must not depend on UI implementation details of another feature.
4. Shared services must have stable contracts.
5. Database changes must support migrations.
6. Feature-specific permissions requested only when necessary.
7. Removing or disabling an optional feature must not crash the rest of the application.
8. Every feature must have independent unit and integration tests.
9. Public module APIs must be versioned and documented.

## Behavior

- Verify module boundaries are respected before any change.
- Ensure interactions cross boundaries only through documented interfaces.
- Confirm no unrelated module is modified.

## Constraints

- Follow Rule 3 (Modular development).
- Coding not yet authorized (planning phase).

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.