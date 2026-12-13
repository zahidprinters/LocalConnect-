# Rule: Security first

1. Never invent cryptographic algorithms or protocols.
2. Never expose credentials or private keys.
3. Validate and bound all incoming network data before processing.
4. Authenticate device identity before private communication.
5. Enforce mutual user approval; discovery never establishes trust.
6. Require documented security review for sensitive changes.
7. Never claim an independent human review based on an AI-generated review.

## Cryptography and key custody

- Use an established, maintained, reviewed protocol implementation; a primitive library alone is not a messaging protocol.
- Do not implement custom encryption, hashing, key exchange, signatures, ratchets or group key management.
- Distinguish key classes in the design:
  - Identity keys may be software-generated/exportable only if an owner-approved recovery design explicitly protects them (for example, wrapped under a Keystore-protected key). Do not imply Android Keystore private keys are exportable.
  - Device-bound keys may be generated and retained as non-exportable Keystore keys where the selected algorithm/provider and API level support the required operation.
  - Prekeys, session state, recovery material and certificates have separate lifecycle and destruction rules; do not assume they share one storage model.
- Do not finalize the above key roles or algorithms until F-001 and the identity/key-lifecycle review are complete.
- Never log private keys, credentials, recovery secrets or sensitive plaintext.
- Do not claim anti-rollback or forensic deletion unless the actual mechanism and threat boundary are demonstrated.

## Network data and trust

- Validate lengths, encoding, counters, state transitions and resource limits before allocation or processing.
- Authenticate the other device before private communication.
- A device appearing on the local network is not automatically trusted.
- No send-capable application API may be available before transport and peer authentication complete.

## Connection approval

- Neither user may establish a trusted connection without the other user's explicit approval.
- Unapproved users cannot send private messages, initiate calls, or access private profile information.
- Blocking, relationship revocation, device revocation and identity revocation must not be treated as interchangeable.

## Review and enforcement

Security-sensitive changes (cryptography, authentication, key management, connection approval, recovery, certificate profiles and network protocol) require a qualified review before acceptance. Internal AI review is useful for finding issues but does not replace independent human cryptographic/security review.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.