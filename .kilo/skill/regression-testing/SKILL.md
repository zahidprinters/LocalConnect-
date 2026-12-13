---
name: regression-testing
description: Prevent existing features from breaking by running regression tests after every change. Use after modifying any code to confirm affected modules still work.
license: Proprietary
compatibility: LocalConnect project; JUnit; AndroidX Test
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: regression-testing

Responsibility: Prevent existing features breaking

## When to use

- After every code change.
- Before accepting any change into the codebase.
- When changing shared interfaces or dependencies.

## Behavior

1. Run the full test suite after changes.
2. Run tests for all affected modules.
3. Confirm existing working behavior is preserved.
4. Record any known limitations introduced.
5. Do not consider a change complete until regression tests pass.

## Outputs

- Regression test results (pass/fail by module).
- List of affected modules tested.
- Known limitations record.

## Constraints

- Follow Rule 2 (Never damage existing functionality).
- No change is complete until regression tests pass for affected modules.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.