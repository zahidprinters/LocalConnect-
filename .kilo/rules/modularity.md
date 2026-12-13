# Rule: Modular development

1. Keep feature modules independent.
2. Avoid unnecessary dependencies between modules.
3. Use documented interfaces.
4. Do not modify unrelated modules.
5. Support future expansion.

## Module independence rules

1. A module must not directly modify another module's private database.
2. Modules must communicate through documented interfaces.
3. A feature must not depend on UI implementation details of another feature.
4. Shared services must have stable contracts.
5. Database changes must support migrations.
6. Feature-specific permissions must be requested only when necessary.
7. Removing or disabling an optional feature must not crash the rest of the application.
8. Every feature must have independent unit and integration tests.
9. Public module APIs must be versioned and documented.

## Enforcement

When adding or modifying a feature, verify that no unrelated module is touched and that all interactions cross module boundaries only through documented interfaces.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.