---
name: impact-analysis
description: Identify what a proposed change might break by inspecting affected modules, dependencies, and the dependency graph. Use before modifying any existing code.
license: Proprietary
compatibility: LocalConnect project
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: impact-analysis

Responsibility: Identify what a proposed change might break

## When to use

- Before modifying any existing implementation.
- When changing shared interfaces.
- When adding or removing a dependency.

## Behavior

1. Inspect the existing implementation.
2. Identify every module that imports, calls, or depends on the code being changed.
3. Check the dependency graph for transitive impacts.
4. Document affected modules and required regression tests.
5. Preserve existing working behavior.

## Outputs

- Impact analysis report listing affected modules, dependencies, and test requirements.
- Regression test plan for affected areas.

## Constraints

- Follow Rule 2 (Never damage existing functionality).
- Changes to shared interfaces require impact analysis and human approval.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.