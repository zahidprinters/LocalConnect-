---
name: file-transfer-engineering
description: Secure file transfer engine for LocalConnect. Use for direct device-to-device file sharing, integrity verification, progress, cancellation, resume, and user acceptance.
license: Proprietary
compatibility: Android; file transfer; integrity verification; storage
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: file-transfer-engineering

Responsibility: Secure file sharing

## When to use

- Implementing direct device-to-device file transfer.
- Photos, videos, documents, audio files, large file transfers.
- Transfer progress, pause/resume, integrity verification.
- User acceptance before receiving files.

## Behavior

- Transfer files directly whenever possible.
- Verify file integrity; support cancellation and resume after interruption.
- Manage temporary files; use safe file naming.
- Enforce storage quotas and file size restrictions.
- Require user acceptance before receiving files.
- Receiving a file must not automatically execute or open it.

## Outputs

- File transfer engine (reusable independent service).
- Progress reporting and integrity verification.
- Pause/resume and temporary file management.

## Constraints

- Follow Rule: user acceptance before receiving files; no auto-execute.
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