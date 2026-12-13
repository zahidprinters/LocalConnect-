---
name: secure-messaging
description: End-to-end encrypted one-to-one and group messaging for LocalConnect. Use for message storage, delivery status, read receipts, offline queue, and encryption.
license: Proprietary
compatibility: Android; approved protocol; approved database provider
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: secure-messaging

Responsibility: End-to-end encryption

## When to use

- Implementing one-to-one and group messaging.
- Message encryption, delivery status, read receipts.
- Offline message queue and retry delivery.
- Message editing, deletion, replies, reactions.

## Behavior

- Use only the owner-selected, independently reviewed established protocol and library.
- SQLite with whole-database encryption is approved in principle for LocalConnect (D-016); do not assume a provider/version, key hierarchy, message/session persistence or recovery behavior until separately evidenced and approved.
- Distinguish message states: Queued / Transmitted / Delivered / Read.
- A successful local write must not be reported as successful delivery.
- Retry delivery when recipient becomes reachable; prevent duplicates.
- Unapproved users cannot exchange private messages.

## Outputs

- Messaging module with E2E encryption.
- Offline queue and retry logic.
- Delivery/read receipt tracking.

## Constraints

- Never invent cryptographic algorithms.
- Follow Rule 4 (Security first).
- Follow Rule 4 (Security first) and Rule 5 (No fake completion).

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.