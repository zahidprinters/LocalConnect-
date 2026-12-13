---
name: dependency-auditing
description: Inspect third-party libraries for maintenance status, licensing, security history, and Android compatibility before adoption. Use when adding any dependency.
license: Proprietary
compatibility: LocalConnect project; Gradle; Android libraries
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: dependency-auditing

Responsibility: Inspect third-party libraries

## When to use

- Adding a new dependency to LocalConnect.
- Reviewing existing dependencies for maintenance or security issues.
- Evaluating library licensing and Android compatibility.

## Behavior

1. Check dependency maintenance status (active, recent releases).
2. Review license for compatibility with project.
3. Check security history (known vulnerabilities).
4. Verify Android compatibility and version requirements.
5. Document the dependency and approval decision.

## Outputs

- Dependency audit report (approved / rejected / conditions).
- Updated dependency documentation.

## Constraints

- All dependencies must be checked before adoption.
- Major dependencies require human approval (Rule 7).

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.