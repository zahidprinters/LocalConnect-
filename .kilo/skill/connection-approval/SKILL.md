---
name: connection-approval
description: Mutual connection approval and trust system for LocalConnect. Use for connection requests, states, acceptance/rejection, blocking, and revocation.
license: Proprietary
compatibility: Android; connection state machine; trust model
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: connection-approval

Responsibility: Mutual approval and trust

## When to use

- Implementing connection requests and mutual approval workflow.
- Managing connection states (discovered, pending, accepted, rejected, blocked, disconnected, revoked).
- Implementing cancel, reject, block, unblock, remove, report.
- Rate-limiting invitations and expiring old pending requests.

## Behavior

- Neither user can establish a trusted connection without the other's explicit approval.
- Until approval: no private messages, calls, or private profile access.
- Centrally manage connection states via Connection Manager module.
- Support cancel outgoing, reject, block, unblock, remove, report.
- Prevent repeated connection spam; rate-limit invitations; expire old pending requests.
- Removing a connection revokes its communication permissions.

## Outputs

- Connection Manager module with state machine.
- Connection request flow implementation.
- Blocking/revocation logic.

## Constraints

- Follow Rule 4 (Security first): respect mutual connection approval.
- Follow mutual connection approval rules: both users must explicitly approve before trusted connection.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.