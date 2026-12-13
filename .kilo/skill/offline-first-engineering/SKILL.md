---
name: offline-first-engineering
description: Offline queues and synchronization for LocalConnect messaging and file transfers. Use for pending operations, message retry, and local-first data persistence.
license: Proprietary
compatibility: Android; approved persistence provider; offline queue; synchronization
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: offline-first-engineering

Responsibility: Offline queues and synchronization

## When to use

- Implementing offline message queue and retry delivery.
- Implementing file transfer pause/resume and interrupted transfer recovery.
- Storing data locally for offline use.
- Synchronizing when connectivity returns.

## Behavior

- Store messages locally in encrypted database.
- Retain outgoing messages in pending queue; retry when recipient reachable.
- Distinguish message states: Queued / Transmitted / Delivered / Read.
- Support file transfer cancellation, resume after interruption, integrity verification.
- Recover after temporary network interruptions.
- No duplicate message delivery; ensure message ordering.

## Outputs

- Offline queue and retry mechanism.
- File transfer resume/recovery logic.
- Local-first data persistence layer.

## Constraints

- Follow Rule 2 (Never damage existing functionality) and Rule 5 (No fake completion).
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