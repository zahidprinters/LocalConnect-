# Rule: Testing

Testing must be continuous throughout development.

## Requirements

1. Do not claim tests passed without running them.
2. Do not claim functionality works without verification.
3. Every implementation must be tested (unit and integration).
4. Run regression tests after every change.
5. Report incomplete work honestly; record known limitations.

## Test coverage areas

- Network: same-Wi-Fi, hotspot, Bluetooth-only, disconnection, switching, weak conditions.
- Messaging: online delivery, offline queue, reconnection, duplicate prevention, ordering, database recovery.
- Connection: accept, reject, cancel, repeated requests, blocked users, identity mismatch.
- Calling: incoming/outgoing, microphone/camera permissions, interruption, network changes, screen lock, background operation.
- Security: unauthorized connection, impersonation, replay attacks, invalid QR identities, key changes, malicious files, unauthorized group access.

## Enforcement

A task is not complete until its tests have been run and pass, and affected-module regression tests pass.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.