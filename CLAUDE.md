# CLAUDE.md — Claude Code instructions for LocalConnect

LocalConnect is an Android peer-to-peer communication application. It has no mandatory central messaging server, prefers direct device-to-device communication, requires mutual user approval before trusted connections, and requires end-to-end encryption. D-010 approves Clean Architecture + modular MVVM + feature modules; detailed contracts remain open. The protocol implementation, primitives, library, key-storage provider and UI toolkit remain unapproved.

Current status: **Planning and architecture. Coding is NOT yet authorized.**

## Core rules (same as AGENTS.md)

1. Never code before requirements and architecture are approved.
2. Never damage existing functionality.
3. Keep feature modules independent (modular development).
4. Security first — never invent crypto, never expose keys, validate network data, verify device identity, respect mutual connection approval.
5. No fake completion — do not claim tests passed without running them.
6. Update documentation when behavior changes.
7. Require human approval before changing architecture, removing functionality, breaking database changes, introducing major dependencies, changing security protocols, or starting implementation while planning.

## Key project facts

- Platform: Android
- Language: Kotlin
- UI toolkit: not selected; Jetpack Compose is a candidate
- Architecture: Clean Architecture + modular MVVM + feature modules (D-010 owner-approved; F-023 contracts remain open)
- No mandatory central messaging server; direct device-to-device preferred
- Mutual user approval required before trusted connections
- End-to-end encryption is required; protocol, primitives, library and protected key-storage provider are not selected
- Coding authorization: Not yet granted
- Feature inventory/order: see LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md; roadmap milestone gates remain authoritative in 11-Development-Roadmap.md
- Discovery IDs and revocation semantics: D-014/D-015 owner directions have unresolved privacy/scope clarifications; do not implement based on assumptions

## Behavior

- Read AGENTS.md before making changes.
- Do not implement any feature before explicit authorization.
- Preserve existing working behavior.
- Validate all incoming network data.
- Respect mutual connection approval.
- Never generate or guess URLs unless they help with programming tasks.

## Available skills

Skills live in `skills/`. Each has a SKILL.md with YAML frontmatter. Use them when a task matches a skill's description:
- project-planner, requirements-analysis, technical-documentation, architecture-review, impact-analysis, decision-records
- clean-architecture, modular-development, android-kotlin, jetpack-compose, database-engineering, api-integration, performance-optimization
- p2p-network-engineering, android-network-discovery, bluetooth-engineering, secure-messaging, identity-management, connection-approval, webrtc-engineering, offline-first-engineering, android-background-services, group-communication, file-transfer-engineering
- code-review, security-auditing, dependency-auditing, automated-testing, android-device-testing, regression-testing, bug-investigation
