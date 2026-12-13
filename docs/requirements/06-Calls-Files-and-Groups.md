# 06-Calls-Files-and-Groups

LocalConnect — Calling, File Sharing, and Group Communication

## Do not implement all three simultaneously

Different engineering challenges; each uses shared security and network infrastructure.

## A. Calling

### Recommended progression

| Stage | Capability |
|-------|------------|
| 1 | One-to-one local voice calls |
| 2 | Call recovery and network switching |
| 3 | Local video calls |
| 4 | Internet P2P calls |
| 5 | Group voice/video |

### Calling module responsibilities
- Call state machine
- Signaling protocol
- Audio and video session management
- Microphone and camera permissions
- Connection-quality monitoring
- Network recovery logic
- Call history

**Calls only between trusted users.**

### Important limitation
Incoming calls while the app is completely stopped are difficult without a reachable signaling or notification mechanism. Do not promise WhatsApp-like incoming-call reliability in a purely serverless design.

## B. File sharing

Use a separate **Transfer Engine**, not inside the chat module.

### Capabilities
- Photos, videos, documents, audio
- User acceptance before receiving
- File size limits
- Transfer progress
- Cancellation
- Pause and resume
- Chunked transmission
- Integrity verification
- Temporary storage
- Safe file naming
- Storage quota management

### Safety rules
- Write to temporary location, verify, then move to final location.
- Never automatically execute or open received files.
- Large files: design resumable transfer from the beginning; disconnected transfer must not restart from zero.

**Recommended first** — builds on existing secure transport, easier to validate than real-time media.

## C. Group communication

Groups are more complicated than one-to-one messaging in a serverless app.

### Requirements
- Group membership model
- Authority model
- Group state synchronization
- Secure group key-management protocol

### Recommendations
- Group creator initially becomes administrator.
- Administrators manage invitations and membership.
- Membership changes require authenticated group events.
- New members cannot read pre-admission messages unless explicitly granted history.
- Removed members cannot decrypt future messages.
- Group key state updated on membership changes.
- Conflicting group changes detected and resolved deterministically.

Evaluate established group-security protocols during the protocol decision. MLS (RFC 9420) is one candidate only; it is not selected. Do not invent a group-encryption scheme.

## Development order

Follow the gated order in `11-Development-Roadmap.md` and `LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md`:

1. Establish the M-1 shell and approved database/logging foundations.
2. Complete identity and authenticated local transport, then mutual approval.
3. Complete one-to-one text messaging and offline delivery.
4. Add file/photo/document transfer under M-7 consent, quota, integrity and resume contracts.
5. Add Bluetooth fallback under M-8.
6. Add one-to-one voice then video within M-9 after media signaling/security review.
7. Add groups in M-10 only after the group protocol and membership/revocation design are independently reviewed.

Feature flags may hide or disable unfinished UI, but cannot simulate security, trust, permissions, encryption or test completion.

## Deliverable status

Separate specifications and measurable acceptance criteria are not yet complete. Implementation remains blocked until the shared protocol, trust, transport and feature-specific contracts are approved.

Before implementation begins, each later feature must define:

1. **File sharing:** exact size limits, chunk format, integrity and authenticity rules, cancellation/resume semantics, retry bounds, partial-file cleanup and final-path promotion.
2. **Calling:** signaling messages, call states, authentication, timeout/retry behavior, permission timing, media-key lifecycle, network switching and reachable-device limitations.
3. **Groups:** selected group security protocol, membership event format, administrator authority, conflict reconciliation, history-for-new-members policy and removal guarantees.
4. **Feature acceptance:** real-device or reproducible test coverage, pass/fail thresholds, resource limits, privacy disclosure and rollback/cleanup behavior.
