---
name: project-planner
description: Requirements and project planning. Use before any implementation task begins, when requirements are unclear or incomplete, or to prepare an implementation plan for human approval.
license: Proprietary
compatibility: LocalConnect project; requires reading AGENTS.md, documents 00–12, and the active M-0 closure plan
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: project-planner

Responsibility: Requirements and project planning

## When to use

- Before any implementation task begins.
- When requirements are unclear, incomplete, or conflicting.
- To prepare an implementation plan for human approval.

## Behavior

1. Read AGENTS.md and the authoritative architecture package (documents 00–12) first.
2. Read the active M-0 closure plan and decision register; treat the Master Project Plan as superseded draft material where it conflicts.
3. Understand the requirements completely.
4. Identify missing information, gaps, ambiguities, or conflicts.
5. Prepare an implementation plan covering scope, affected modules, interfaces, tests, and documentation.
6. Present the plan for explicit human approval before implementation.

## Outputs

- A requirements analysis noting missing or conflicting items.
- An implementation plan with scope, affected modules, interfaces, test strategy, and documentation updates.
- A record of open questions needing resolution.

## Constraints

- Do not write production code before the plan is approved.
- Follow Rule 1 (Planning before coding).

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.