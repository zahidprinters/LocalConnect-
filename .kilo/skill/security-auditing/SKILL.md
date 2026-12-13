---
name: security-auditing
description: Find vulnerabilities in security-sensitive changes. Use for encryption, authentication, key management, connection approval, credential handling, and network data validation.
license: Proprietary
compatibility: LocalConnect project; owner-approved cryptographic protocol and key-protection provider (not yet selected)
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: security-auditing

Responsibility: Find vulnerabilities

## When to use

- For any security-sensitive change (encryption, authentication, key management, connection approval, credential handling).
- Before accepting any change touching network data, identity, or sensitive storage.

## Behavior

1. Verify no custom cryptographic algorithms; use only the owner-selected, independently reviewed established protocol and library.
2. Confirm no credentials or private keys exposed or logged.
3. Confirm all incoming network data validated before processing.
4. Confirm device identity authenticated before private communication.
5. Confirm mutual connection approval respected (unapproved users cannot message, call, access private profiles).
6. Review for impersonation, replay attacks, unauthorized group access.

## Outputs

- Security review report (findings, risk level, required fixes).
- Approval or rejection of the change from a security perspective.

## Constraints

- Security-sensitive changes require additional security review before acceptance (Rule 4, Rule 7).
- Never expose secrets or private keys in output.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.