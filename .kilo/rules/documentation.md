# Rule: Documentation

1. Update documentation when behavior changes.
2. Record architectural decisions.
3. Maintain module specifications.
4. Document database migrations.
5. Maintain a change history.

## Requirements

- When a feature's behavior changes, update the relevant specification and AGENTS.md rules if needed.
- Record every architectural decision with context, alternatives considered, and rationale (decision records).
- Each feature module must maintain its own specification and public API documentation.
- Database migrations must be versioned and documented; a new feature must not require deleting existing user conversations or resetting the database.
- Maintain a change history for every completed milestone.

## Enforcement

No change is considered complete until affected documentation is updated.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.