---
name: performance-optimization
description: Memory, CPU, and battery optimization for LocalConnect on ordinary Android phones. Use when implementing background work, discovery, or connection logic.
license: Proprietary
compatibility: Android; Kotlin Coroutines; Foreground Services; WorkManager
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: performance-optimization

Responsibility: Memory, CPU and battery

## When to use

- Implementing network discovery or connection management.
- Implementing background services or WorkManager tasks.
- Optimizing memory, CPU, or battery usage.

## Behavior

- Design for low idle battery consumption.
- Use efficient network discovery; limit unnecessary background wakeups.
- Implement connection retry with backoff.
- Manage memory carefully; handle low storage gracefully.
- Avoid duplicate message delivery; ensure message ordering.

## Outputs

- Battery-efficient discovery and connection logic.
- Background work configuration (WorkManager / Foreground Service).
- Performance test results.

## Constraints

- Follow Rule 2 (Never damage existing functionality): preserve performance and battery behavior.
- Do not promise always-on notifications without push service.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.