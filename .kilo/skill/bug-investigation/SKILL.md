---
name: bug-investigation
description: Diagnose problems systematically in LocalConnect. Use to investigate bugs, security issues, or failures with root-cause analysis and reproducible steps.
license: Proprietary
compatibility: LocalConnect project; Android; Kotlin
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: bug-investigation

Responsibility: Diagnose problems systematically

## When to use

- Investigating a reported bug or failure.
- Diagnosing security issues or connection failures.
- Analyzing test failures or crashes.

## Behavior

1. Reproduce the problem with clear steps.
2. Inspect the relevant implementation and affected modules.
3. Identify root cause (not just symptoms).
4. Check for rule violations or regressions (Rule 2).
5. Propose a fix with tests to prevent recurrence.
6. Verify the fix does not break unrelated modules.

## Outputs

- Bug investigation report (steps to reproduce, root cause, fix).
- Test added to prevent recurrence.
- Regression test results for affected modules.

## Constraints

- Do not claim functionality works without verification (Rule 5).
- Report incomplete work honestly; record known limitations.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.