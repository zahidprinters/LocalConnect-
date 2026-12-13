# Mutual Approval State Machine

LocalConnect — Connection Approval Protocol

## Fundamental rule

**Communication is enabled only when the local device is in the ACCEPTED trust state.** Each device commits its own ACCEPTED state independently:

- **Device A (initiator)** commits ACCEPTED when it receives and verifies CONFIRM_RECEIVED from Device B.
- **Device B (receiver)** commits ACCEPTED when it atomically persists ACCEPTED trust state and the signed CONFIRM_RECEIVED outbox record in one durable transaction; transmission of CONFIRM_RECEIVED happens asynchronously from that durable outbox after the commit succeeds.

A device does not know whether the remote device has committed. The system does not claim that both devices simultaneously know the final acknowledgement was received. Each device enforces its own local acceptance state before sending any application message.

Every intermediate state (PENDING, INVITATION_SENT, INVITATION_RECEIVED, ACCEPTED_LOCAL, ACCEPTED_REMOTE) prohibits sending application messages and calls; received messages may be buffered but are not decrypted or displayed until ACCEPTED.

## Three separate state models

Trust state, transport state, and session state are independent:

| Model | States | Purpose |
|-------|--------|---------|
| Trust | Pending → Accepted → Blocked / Revoked | Relationship trust between two identities |
| Transport | Disconnected → Connecting → Authenticated → Connected | Network connection status |
| Session | Uninitialized → Active → Recovering → Expired | Cryptographic session status |

A device can be ACCEPTED in trust but DISCONNECTED in transport (e.g., Wi-Fi dropped). Trust persists across transport disconnections.

## Trust state machine

### Trust states

| State | Can send | Can call | Meaning |
|-------|-------------|----------|---------|
| PENDING | No | No | Discovery only; no approval yet |
| INVITATION_SENT | No | No | Local user sent invitation |
| INVITATION_RECEIVED | No | No | Remote user sent invitation |
| ACCEPTED_LOCAL | No | No | Remote accepted; local confirmation pending |
| ACCEPTED_REMOTE | No | No | Local accepted; remote confirmation pending |
| ACCEPTED | Yes | Yes | Local device has committed trust after completing its role in the handshake |
| REJECTED | No | No | Invitation rejected |
| BLOCKED | No | No | User blocked this contact |
| REVOKED | No | No | Trust revoked |
| EXPIRED | No | No | Invitation expired without action |

## Trust state transitions — Device A (initiator)

| Step | Trigger | Guard | Action | Trust state |
|------|---------|-------|--------|-------------|
| A1 | User sends invitation | Not blocked; not expired | Create signed INVITATION record | INVITATION_SENT |
| A2 | Remote accepts | Invitation not expired; signature valid | Store acceptance | ACCEPTED_LOCAL |
| A3 | User confirms | Acceptance signature valid | Send INVITATION_CONFIRM | ACCEPTED_REMOTE |
| A4 | Remote sends CONFIRM_RECEIVED | Confirmation signature valid | Store confirmation; commit trust | ACCEPTED |
| A5 | User blocks | — | Record block | BLOCKED |
| A6 | Remote revokes | Revocation valid | Trust terminated | REVOKED |
| A7 | Invitation expires | Expiry passed | Mark expired | EXPIRED |

## Trust state transitions — Device B (receiver)

| Step | Trigger | Guard | Action | Trust state |
|------|---------|-------|--------|-------------|
| B1 | Remote sends invitation | Not blocked | Store incoming invitation | INVITATION_RECEIVED |
| B2 | User accepts | Invitation signature valid; not expired | Send INVITATION_ACCEPT | ACCEPTED_REMOTE |
| B3 | Remote confirms | Confirmation signature valid | Atomically persist ACCEPTED trust state and signed CONFIRM_RECEIVED outbox record; transmit CONFIRM_RECEIVED asynchronously from durable outbox | ACCEPTED |
| B4 | User blocks | — | Record block | BLOCKED |
| B5 | Remote cancels | — | Delete invitation record | PENDING |
| B6 | Invitation expires | Expiry passed | Mark expired | EXPIRED |

## Complete mutual approval handshake

The full handshake requires 4 messages. Each device commits its local trust state independently when it has sent or received the final message in its role:

- **Device A** commits ACCEPTED when it receives and verifies CONFIRM_RECEIVED (step A4).
- **Device B** commits ACCEPTED when its durable ACCEPTED+CONFIRM_RECEIVED outbox transaction commits (step B3); transmission is asynchronous from that committed outbox record.

**Communication eligibility is local and requires both of the following:** (1) the local device has independently committed ACCEPTED trust state, and (2) an authenticated session/channel is active. Trust acceptance alone does not imply that an encrypted messaging session is ready; the authenticated channel must be established separately. Device B may send application messages after its durable ACCEPTED+CONFIRM_RECEIVED outbox transaction commits AND the authenticated session is active. Device A may send only after it receives and verifies CONFIRM_RECEIVED, commits ACCEPTED, AND the authenticated session is active. A device in ACCEPTED_LOCAL or ACCEPTED_REMOTE state must NOT send application messages; it may receive and buffer eligible traffic until it commits ACCEPTED and the session is active.

### Message flow

```
Device A                              Device B
  │                                       │
  │─── 1. INVITATION (signed) ───────────>│
  │   State: INVITATION_SENT              │
  │                                       │
  │<─── 2. INVITATION_ACCEPT (signed) ────│
  │   State: ACCEPTED_LOCAL               │
  │                                       │
  │─── 3. INVITATION_CONFIRM (signed) ───>│
  │   State: ACCEPTED_REMOTE              │
  │                                       │
  │<─── 4. CONFIRM_RECEIVED (signed) ─────│
  │   State: ACCEPTED (committed)         │  State: ACCEPTED (committed)
```

### Message definitions

| # | Message | Sender | Receiver | Purpose | Trust state after |
|---|---------|--------|----------|---------|-------------------|
| 1 | INVITATION | A | B | A requests connection; contains A's identity, nonce, expiry, signature | A: INVITATION_SENT, B: INVITATION_RECEIVED |
| 2 | INVITATION_ACCEPT | B | A | B accepts; contains B's identity, nonce, signature over invitation | A: ACCEPTED_LOCAL, B: ACCEPTED_REMOTE |
| 3 | INVITATION_CONFIRM | A | B | A confirms B's acceptance; contains A's identity, nonce, signature over acceptance | A: ACCEPTED_REMOTE |
| 4 | CONFIRM_RECEIVED | B | A | B confirms receipt of confirmation; contains B's identity, nonce, signature over confirmation | A: ACCEPTED, B: ACCEPTED |

### Trust establishment conditions

Communication is enabled on a device only when ALL of the following local conditions are true:

1. The local device has received and verified all handshake messages required for its role.
2. The local device has persisted its ACCEPTED trust state and any required outbound response atomically.
3. The local device has independently computed the expected approval transcript hash.
4. The local device has completed its own final step (A4 for Device A, B3 for Device B).

The protocol does not claim that either device can observe the other's local commit without a later message. A device must not require proof of remote durable commit beyond the defined handshake transcript.

### Approval transcript

The approval transcript is the hash of all handshake messages in order:

```
transcript_hash = SHA-256(INVITATION || INVITATION_ACCEPT || INVITATION_CONFIRM || CONFIRM_RECEIVED)
```

Both devices must compute the same transcript hash before enabling communication. A distributed handshake cannot make both devices know simultaneously that the other has received the last message. Each device commits its local trust state when its own final step is complete:

- Device A: commits ACCEPTED upon receiving CONFIRM_RECEIVED.
- Device B: commits ACCEPTED when its durable ACCEPTED+CONFIRM_RECEIVED outbox transaction commits (step B3); transmission of CONFIRM_RECEIVED happens asynchronously from that committed outbox record.

**Message sending eligibility:**
- Device A: May send application messages only after committing ACCEPTED (after step A4).
- Device B: May send application messages only after committing ACCEPTED (after step B3).
- Device A buffers application messages received from B until A commits ACCEPTED.
- Device B buffers application messages received from A until B commits ACCEPTED.
- A device in ACCEPTED_LOCAL or ACCEPTED_REMOTE state must NOT send application messages; it may receive and buffer them.

**Lost acknowledgement handling:**
If CONFIRM_RECEIVED is lost (Device A never receives it), Device A never commits ACCEPTED and cannot send application messages. Device B commits ACCEPTED after its durable ACCEPTED+CONFIRM_RECEIVED outbox transaction commits and may send application messages only after the authenticated session is active, but they will be buffered by Device A until Device A receives the acknowledgement (via retransmission) and commits.

## Simultaneous invitations (deterministic merge)

When both users send invitations at the same time:

1. Each device independently holds:
   - One **outgoing invitation record** (state: INVITATION_SENT)
   - One **incoming invitation record** (state: INVITATION_RECEIVED)
2. These are **independent records** — a device can be INVITATION_SENT on its outgoing invitation and INVITATION_RECEIVED on the incoming one simultaneously.
3. Each device processes the incoming invitation independently per the state machine.
4. **Deterministic merge rule:** When both sides have completed all 4 handshake messages for both invitation directions, both devices transition to ACCEPTED.
5. Either side can cancel its outgoing invitation or reject the incoming invitation at any time.

## Failure handling

### Durable final acknowledgement and pre-acceptance message buffer

Device B's B3 transition MUST atomically persist its ACCEPTED trust state and the signed `CONFIRM_RECEIVED` in a durable outbound outbox. The cached response must remain available for retransmission when Device A retries the matching `INVITATION_CONFIRM`, including after process death or device restart. Removing the outbox entry is allowed only after the acknowledgement condition is satisfied: the CONFIRM_RECEIVED has been transmitted and the matching INVITATION_CONFIRM retry window has elapsed without a duplicate request, or the receiving side has confirmed durable receipt. Default retention: retain the outbox record for at least 30 days or until the acknowledgement condition is met, whichever is later; this retention period and acknowledgement condition are pending owner/security review under F-015.

Device A commits ACCEPTED only after receiving and verifying `CONFIRM_RECEIVED`. Until then, it may receive Device B's application ciphertext only into a bounded, encrypted-at-rest quarantine buffer. It MUST NOT decrypt, index, notify about, display, or otherwise process that application content before local acceptance. Quarantine limits (pending owner/security review under F-015/F-016): maximum 50 messages, maximum 200 KiB per message, quarantined messages expire and are purged after 7 days, overflow drops the oldest message. After the local device commits ACCEPTED, quarantined messages become eligible for processing subject to the approved delivery contract.

The ACCEPTED state and queued outbound response must be committed in one durable transaction. Crash tests must cover failure before the transaction, after transaction commit but before send, during send, and after send but before local delivery tracking is updated. A retry of the same invitation confirmation must return the same cached signed acknowledgement; it must not create another trust relationship or a different response.

### Device restart during approval
- If a device restarts mid-handshake, it reloads persisted invitation records.
- If the device was in INVITATION_SENT, INVITATION_RECEIVED, ACCEPTED_LOCAL, or ACCEPTED_REMOTE, it resumes from that state.
- If the device was in ACCEPTED (all 4 messages exchanged and persisted), trust persists.
- The device sends any pending outbound messages on restart.

### One device disconnects during approval
- Trust state is separate from transport state.
- If transport disconnects before ACCEPTED, trust state remains at its last persisted value.
- When transport reconnects, pending handshake messages are resent.
- Device B may send after its own B3 commit. Device A does not send until its own A4 commit and buffers Device B's application messages until then.

### Duplicate acceptance and confirmation messages
- Each handshake message contains a unique nonce and references the previous message's ID.
- Duplicate messages with the same nonce are rejected (already processed).
- Duplicate CONFIRM_RECEIVED messages are idempotent; a valid duplicate is not blindly discarded if retransmission was requested. The receiver returns the cached CONFIRM_RECEIVED only in response to the corresponding duplicate INVITATION_CONFIRM.

### Replayed final confirmations
- CONFIRM_RECEIVED contains a nonce and timestamp.
- Nonces outside the acceptable window are rejected.
- Replayed CONFIRM_RECEIVED after already in ACCEPTED is a no-op.

### Revocation when remote device is offline

**D-015 clarification gate:** The owner approved a “single revocation action,” while this state-machine draft distinguishes local block, relationship revocation, device revocation and identity revocation because their targets and effects differ. It is unresolved whether “single action” means one user flow that requires an explicit typed target or one protocol operation. This proposed table is not approved implementation behavior; do not collapse scopes or infer a target until the owner clarifies and the security review accepts the contract.

The operations below have distinct scope and must not be encoded as one ambiguous “revoked identity” action:

| Operation | Scope | Immediate local enforcement | Remote propagation |
|---|---|---|---|
| Block contact | Local user policy for a peer identity | Reject new invitations/messages and terminate or disable local communication according to owner-approved policy | No remote notice is implied by a local block |
| Revoke relationship | Trust relationship between the two identities | Terminate existing sessions and reject new sessions/messages for that relationship | Send a signed revocation when reachable; remote effect begins on verified receipt |
| Revoke device | One identified peer device credential | Reject that device and terminate sessions bound to it; other devices require separate policy | Send typed, signed device-targeted revocation when reachable |
| Revoke identity | Peer identity and all associated devices | Reject all devices/sessions associated with the identity | Send typed, signed identity-targeted revocation when reachable |

Revocation signature and target binding (F-016): each revocation is typed (block / relationship / device / identity), signed by the revoking device's identity key, and bound to a target identifier (peer LocalConnect identity ID for relationship and identity revocation; peer device ID for device revocation; peer identity for block). The signature preimage covers {revocation type, target identifier, issuer identity ID, issuer device ID, nonce, timestamp}. Revocation messages carry a nonce and timestamp; nonces outside the acceptable window are rejected. A revocation already applied (target in REVOKED or BLOCKED state) is a no-op on replay; duplicate revocation messages with the same nonce are deduplicated.

Queued/in-flight message policy (F-016): messages sent before revocation may still be delivered; messages addressed to a revoked peer after revocation are rejected by the revoking device and are not queued for delivery. Queued outbound messages to a peer that becomes revoked are purged or held per owner-approved policy and are not delivered after revocation. Re-establishment after revocation requires a new handshake and fresh mutual approval; a revoked peer cannot resume an existing session.

Identity rotation is a separate operation requiring continuity/possession proofs and user verification; it is not equivalent to revocation.

Revocation propagation has two components:

1. **Immediate local revocation:** The revoking device immediately transitions to REVOKED state and rejects all new sessions from the revoked contact. Existing sessions are terminated.
2. **Remote notification:** The revocation message is sent when the remote device is next reachable. Until then, the remote device may still believe trust is established.
3. **Remote processing after reconnection:** When the revoked device reconnects and receives the revocation message, it transitions to REVOKED and terminates all sessions with the revoking device.
4. **Messages already queued or in flight:** Messages sent before revocation may still be delivered. Messages sent after revocation are rejected by the revoking device.

Revocation is eventually consistent — the revoking device enforces immediately; the revoked device enforces when it receives the revocation message.

### Invitation expiry
- Configurable expiry (default: 24 hours).
- Expired invitations cannot be accepted or confirmed.
- New invitation required after expiry.

### Replay protection
- Each invitation contains nonce + timestamp.
- Receiver tracks seen nonces per connection window.
- Replayed invitation rejected (nonce already seen).
- Timestamps outside acceptable window rejected.

## Identity change handling

### Device key change
1. New device key signed by Identity Signing Key.
2. Signed key change message sent to trusted contacts.
3. Contacts verify new fingerprint; update stored device key.
4. Old sessions terminated; new session established with new key.

### Identity key compromise
1. User generates new identity key pair.
2. All trusted contacts notified of new identity (out-of-band verification recommended).
3. Old identity revoked; new trust relationships established.
4. Message history encrypted with old keys remains decryptable (old keys retained).

## Deliverable status

Trust state machine corrected with complete 4-message handshake plus CONFIRM_RECEIVED acknowledgement. Trust state separated from transport state. This document records a proposed four-message local-commit model. It is not implementation-ready: F-015/F-016 remain open, and all unresolved persistence, retry, quarantine, revocation and wire semantics must be completed and reviewed before an M-4 implementation contract can be approved.
