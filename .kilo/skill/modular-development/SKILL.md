---
name: modular-development
description: Keep feature modules independent, avoid unnecessary dependencies, use documented interfaces, and support future expansion. Use when adding or modifying features.
license: Proprietary
compatibility: LocalConnect project
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: modular-development

Responsibility: Independent feature development

## When to use

- Adding a new feature module.
- Modifying an existing feature.
- Evaluating dependencies between modules.

## Behavior

1. Keep the feature module independent.
2. Avoid unnecessary dependencies between modules.
3. Communicate through documented interfaces only.
4. Do not modify unrelated modules.
5. Design for future expansion (versioned, documented public APIs).
6. Ensure removing/disabling the feature does not crash the rest of the app.

## Outputs

- Feature module with documented public interface.
- List of module dependencies (if any).
- Unit and integration tests for the feature.

## Constraints

- Follow Rule 3 (Modular development).
- Do not modify unrelated modules.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.