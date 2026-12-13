# Rule: Change management

Require explicit authorization before:

1. Changing approved architecture.
2. Removing existing functionality.
3. Making breaking database changes.
4. Introducing major dependencies.
5. Changing security protocols.
6. Starting implementation while the project is still in planning.

## Additional controls

- Each feature must have its own specification.
- Changes to shared interfaces require impact analysis.
- Dependencies must be documented (maintenance status, licensing, security history, Android compatibility).
- Git commits and release tags must preserve working versions.
- A new feature must not silently break an existing feature.
- Each completed milestone must be documented.

## Enforcement

The human project owner must explicitly approve any item in this list before work begins.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.