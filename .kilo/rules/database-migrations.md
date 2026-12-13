# Rule: Database migrations

Database migration requirements for LocalConnect.

## Requirements

- Database migrations must be versioned.
- A new feature must not require deleting existing user conversations or resetting the database.
- Migrations must preserve existing data.
- Each feature should have controlled access to its own data.
- Document every migration with before/after schema and rollback considerations.

## Logical data areas

- User profiles, Device identities, Trusted contacts, Connection requests, Conversations, Messages, Groups, Group membership, Call records, File transfers, Encryption metadata, Application settings.

## Enforcement

Any database change must include a versioned migration and be reviewed for data preservation.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.