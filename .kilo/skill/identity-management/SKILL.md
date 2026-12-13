---
name: identity-management
description: User identity, unique LocalConnect ID, QR codes, public-key fingerprints, and secure key storage for LocalConnect. Use for identity creation, verification, backup, and recovery.
license: Proprietary
compatibility: Android; protocol-neutral identity; approved key provider; QR codes
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: identity-management

Responsibility: User identity and verification

## When to use

- Creating user profiles, usernames, display names, profile pictures.
- Generating unique LocalConnect IDs and QR codes.
- Managing public/private identity keys and fingerprints.
- Identity backup, recovery, and device migration.

## Behavior

- Do not select Ed25519, X25519 or another primitive before F-001.
- Identity and device credential roles must be separated and approved under F-008.
- Recovery exportability, wrapping, hardware backing and backup behavior remain owner/security decisions.
- Unique ID must not depend on IP, MAC, or Bluetooth address.
- Support QR code generation and scanning.
- Support identity verification and backup/recovery.
- Never expose private keys in logs.

## Outputs

- Identity module (profiles, IDs, keys, QR codes).
- Key storage and provider behavior are unselected; follow the owner-approved key-role, exportability and lifecycle design once established.
- Identity backup/recovery procedure.

## Constraints

- Never expose credentials or private keys.
- Follow Rule 4 (Security first).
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