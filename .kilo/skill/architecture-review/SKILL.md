---
name: architecture-review
description: Review technical decisions and architecture changes for alignment with Clean Architecture, modularity, and project principles. Use before accepting any structural or interface change.
license: Proprietary
compatibility: LocalConnect project
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: architecture-review

Responsibility: Review technical decisions

## When to use

- Before accepting any structural change, new module, or layer boundary.
- When reviewing proposed architecture changes.
- When evaluating module independence and interface stability.

## Behavior

1. Verify Clean Architecture layering (Core / Shared Services / Independent Features).
2. Check module independence rules (no direct private DB access, documented interfaces only).
3. Confirm shared services have stable contracts.
4. Confirm no unrelated module is modified.
5. Confirm public module APIs are versioned and documented.

## Outputs

- Architecture review report (approved / rejected / changes required).
- List of affected modules and interfaces.

## Constraints

- Follow Rule 3 (Modular development).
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