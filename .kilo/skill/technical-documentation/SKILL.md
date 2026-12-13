---
name: technical-documentation
description: Maintain project documents, update documentation when behavior changes, and keep module specifications and change history current. Use when behavior, architecture, or APIs change.
license: Proprietary
compatibility: LocalConnect project
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: technical-documentation

Responsibility: Maintain project documents

## When to use

- When feature behavior changes.
- When architecture changes.
- When databases or APIs change.
- When completing a milestone.

## Behavior

1. Identify affected documentation (AGENTS.md, module specs, templates).
2. Update documentation to reflect the change.
3. Record architectural decisions in decision records (see templates/decision-record.md).
4. Document database migrations (see rules/database-migrations.md).
5. Maintain a change history for completed milestones.

## Outputs

- Updated AGENTS.md / module specifications if rules change.
- New or updated decision records.
- Documented database migrations.
- Updated change history.

## Constraints

- Follow Rule 6 (Documentation): update documentation when behavior changes.
- Do not consider a change complete until documentation is updated.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.