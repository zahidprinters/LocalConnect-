# Rule: Never damage existing functionality

Before modifying anything:

1. Inspect the existing implementation.
2. Identify affected modules and dependencies.
3. Preserve existing working behavior.
4. Run regression tests after changes.

## Requirements

- Read the current code before editing it. Do not assume behavior from memory or documentation alone.
- Identify every module that imports, calls, or depends on the code being changed.
- Check the dependency graph for transitive impacts.
- Do not casually rewrite existing working functionality.
- After any change, run the full test suite and any affected module tests.
- Record any known limitations introduced by the change.

## Enforcement

No change may be considered complete until regression tests pass for all affected modules.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.