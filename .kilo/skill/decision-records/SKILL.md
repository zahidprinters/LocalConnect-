---
name: decision-records
description: Record and track architectural decisions with context, alternatives considered, rationale, and consequences. Use when making any technical decision that affects architecture, APIs, or security.
license: Proprietary
compatibility: LocalConnect project
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: decision-records

Responsibility: Record and track architectural decisions

## When to use

- When making a technical decision affecting architecture, APIs, databases, or security.
- When selecting a library, transport, or cryptographic construction.
- When changing an approved design.

## Behavior

1. Create a decision record (see templates/decision-record.md).
2. Document context, problem, requirements driving the decision.
3. List alternatives considered with pros/cons.
4. Record chosen option and rationale.
5. Record consequences (positive and negative/risks).
6. Obtain human approval for the decision.

## Outputs

- Decision record file stored with project documentation.
- Link from related module specification or AGENTS.md if applicable.

## Constraints

- Follow Rule 6 (Documentation): record architectural decisions.
- Architecture changes require human approval (Rule 7).

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.