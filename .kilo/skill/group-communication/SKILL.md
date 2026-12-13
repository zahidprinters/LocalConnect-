---
name: group-communication
description: Group messaging and encryption for LocalConnect peer-to-peer groups. Use for group creation, membership, invitations, administration, and group key management.
license: Proprietary
compatibility: Android; group encryption; key management; peer-to-peer
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: group-communication

Responsibility: Group messaging and encryption

## When to use

- Implementing group creation, membership, and invitations.
- Implementing group administration and member permissions.
- Implementing group messages and encryption/key management.
- Handling group membership changes with key rotation.

## Behavior

- Peer-to-peer group has no central server to coordinate delivery (special architectural treatment).
- Group membership changes must trigger encryption key updates (removed members cannot access future messages).
- Support group creation, membership, invitations, administration, member permissions.
- Support group messages.

## Outputs

- Group module with P2P delivery logic.
- Group encryption and key management.
- Membership and administration logic.

## Constraints

- Follow Rule: group security key updates on membership change.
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