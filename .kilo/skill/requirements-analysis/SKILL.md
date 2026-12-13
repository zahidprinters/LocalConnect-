---
name: requirements-analysis
description: Identify missing requirements, gaps, ambiguities, and conflicts in project documentation. Use when analyzing feature specs or the master project plan.
license: Proprietary
compatibility: LocalConnect project
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: requirements-analysis

Responsibility: Identify missing requirements

## When to use

- Analyzing feature specifications against the master project plan.
- Reviewing requirements for completeness and consistency.
- Preparing to implement a new feature or module.

## Behavior

1. Read the source requirements document.
2. Identify functional and non-functional requirements.
3. Flag missing information, gaps, ambiguities, or conflicting requirements.
4. Check alignment with LocalConnect principles: no central server, mutual approval, E2E encryption, modularity.
5. Produce a requirements analysis with recommended next steps.

## Outputs

- Requirements analysis document (see templates/requirements-template.md).
- List of open questions needing project owner resolution.

## Constraints

- Do not assume requirements; flag ambiguity for human clarification.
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