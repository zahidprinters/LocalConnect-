---
name: jetpack-compose
description: Candidate-specific Jetpack Compose guidance. Use only after Compose is approved for the applicable implementation milestone.
license: Proprietary
compatibility: Android; Kotlin; Jetpack Compose is not yet an approved UI choice
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: jetpack-compose

Responsibility: UI development

## When to use

- Implementing UI screens, components, or navigation.
- Creating Compose UI for chats, contacts, calls, nearby, settings.

## Behavior

- Follow Jetpack Compose best practices (stateless composables, hoisted state).
- Keep UI independent of feature implementation details.
- Support accessibility and responsive layouts.
- Request permissions at point of use (camera, microphone, notifications).
- Do not couple UI to another feature's UI implementation.

## Outputs

- Compose UI components and screens.
- Navigation graph entries.
- UI tests for Compose components.

## Constraints

- Coding not yet authorized (planning phase).
- A feature must not depend on UI implementation details of another feature.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.