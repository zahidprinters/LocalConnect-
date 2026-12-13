---
name: database-engineering
description: Database design and migration standards for LocalConnect. Use only after R-22 and database architecture decisions are approved and M-1 is authorized.
license: Proprietary
compatibility: Android; approved database provider; approved key storage
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: database-engineering

Responsibility: Database and migrations

## When to use

- Designing or modifying the local database schema.
- Creating or versioning database migrations.
- Implementing encrypted storage for sensitive data.

## Behavior

- SQLite with whole-database encryption is approved in principle for LocalConnect (D-016); do not assume Room, an encryption provider/version, key hierarchy or Android Keystore integration until separately evidenced and approved.
- Version all database migrations.
- Ensure migrations preserve existing data (no conversation deletion or DB reset).
- Give each feature controlled access to its own data.
- Document migration before/after schema and rollback considerations.

## Outputs

- Approved database schema, persistence interfaces and migration artifacts; do not assume Room or DAO patterns before provider approval.
- Versioned migration scripts.
- Encryption strategy for sensitive records.

## Constraints

- Follow Rule: Database migrations must be versioned and preserve data.
- A new feature must not require deleting existing conversations.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.