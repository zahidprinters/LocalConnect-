---
name: code-review
description: Review changes before acceptance for LocalConnect. Use to inspect code quality, rule compliance, modularity, security, and test coverage before approving any change.
license: Proprietary
compatibility: LocalConnect project; Kotlin; Android
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: code-review

Responsibility: Review changes before acceptance

## When to use

- Reviewing any proposed code change before acceptance.
- Verifying rule compliance (AGENTS.md, rules/).
- Checking modularity, security, and test coverage.

## Behavior

1. Inspect the change against AGENTS.md rules (1–7).
2. Verify module independence and documented interfaces (Rule 3).
3. Verify security practices: no custom crypto, no key exposure, validate input, verify identity, mutual approval (Rule 4).
4. Verify tests exist and pass for the change (Rule 5).
5. Verify documentation is updated (Rule 6).
6. Confirm human authorization if required (Rule 7).

## Outputs

- Code review report (approved / rejected / changes required).
- List of rule violations or concerns.

## Constraints

- Do not accept changes that violate AGENTS.md rules.
- Security-sensitive changes require additional security review.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.