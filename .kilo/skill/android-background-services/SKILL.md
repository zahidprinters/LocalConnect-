---
name: android-background-services
description: Background execution for LocalConnect using Foreground Services and WorkManager. Use for persistent connections, reconnection, and battery-efficient operation under Android restrictions.
license: Proprietary
compatibility: Android; Foreground Services; WorkManager; background execution
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: android-background-services

Responsibility: Background execution

## When to use

- Implementing persistent connection management where permitted.
- Implementing reconnection logic after process termination.
- Handling Android background execution restrictions.

## Behavior

- Use Foreground Services / WorkManager for background work.
- Handle graceful process termination.
- Implement reconnection logic.
- Use battery-efficient discovery.
- Provide clear notification controls.
- Do not promise always-on notifications without push service or active connection.

## Outputs

- Foreground service configuration.
- WorkManager tasks for background operations.
- Reconnection and process-termination handling.

## Constraints

- Follow Rule: Android-specific background limitations.
- Do not promise WhatsApp-like always-on notifications without push service.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.