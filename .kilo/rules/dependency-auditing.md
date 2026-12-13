# Rule: Dependency auditing

Third-party dependency requirements for LocalConnect.

## Requirements

- All dependencies must be checked for maintenance status, licensing, security history and Android compatibility before adoption.
- Never introduce major dependencies without human approval (Rule 7).
- Document all dependencies.
- Cryptographic implementation must use established, maintained libraries rather than custom cryptographic algorithms.
- Evaluate platform-provided protected storage, including Android Keystore, only against the owner-approved key roles, exportability, recovery and API/provider requirements; do not treat a provider as selected.

## Enforcement

New dependencies require impact analysis and human approval before being added to the project.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.