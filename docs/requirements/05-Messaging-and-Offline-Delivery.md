# 05-Messaging-and-Offline-Delivery

LocalConnect — Messaging and Offline Delivery

## Message lifecycle states

| State | Meaning |
|-------|---------|
| Created | Message saved to sender's local database (internal persistence state; not user-visible) |
| Queued | Recipient unreachable; message waits for connection |
| Transmitted | Encrypted message sent through transport |
| Delivered | Recipient authenticated, received, durably stored |
| Read | Recipient opened conversation and generated read acknowledgement (if enabled) |

**States must never be confused.** Saving a message on the sender's phone must not display a "delivered" checkmark.

**Owner approval (D-013, 8 December 2026):** Queued, Transmitted, Delivered and Read are the approved user-visible states; Created is internal only. The repository-wide terminology scan is recorded under F-022 in `M-0-CLOSURE-PLAN.md`. The superseded master project plan retains the historical label "Sent" and is not normative.

## Database design

Independent data models for:
- Conversations
- Messages
- Message attachments
- Delivery attempts
- Acknowledgements
- Outgoing queue
- Incoming message processing
- Trusted participants
- Encryption session metadata

Every message has:
- Message ID unique per sender-conversation pair (matching wire protocol 03a)
- Sender identity
- Conversation ID
- Creation timestamp
- Sequence information
- Authenticated encrypted content

## Reliability rules

1. Retry failed delivery using exponential backoff.
2. Never create duplicate messages when a retry succeeds.
3. Use message IDs and deduplication.
4. Authenticate acknowledgements.
5. Persist outgoing messages before attempting transmission.
6. Persist received messages before acknowledging delivery.
7. Handle device restarts and network changes.
8. Define how conflicting message histories are reconciled.
9. Do not delete queued messages simply because a retry failed.

## Serverless limitation

If the recipient is offline and no reachable relay or storage peer exists, the message cannot be delivered immediately. The sender retains it and retries when devices meet again.

**Recommendation:** Do not introduce relay peers in the first release. Optional encrypted store-and-forward relays considered later (adds relay storage, privacy, abuse, availability, key management questions).

## Deliverable status

**Planning status only — implementation specifications incomplete.**

The four delivery states and the local queue concept are described above, but the following contracts are not yet normative and must be completed before Milestone 5 or 6 implementation:

1. Exact ACK and read-receipt wire fields, authentication context and replay behavior.
2. Retry intervals, maximum attempts, backoff bounds, retry expiry and queue retention limits.
3. Duplicate detection, message ordering, concurrent-send ordering and conflict reconciliation.
4. Database transaction boundaries for create, enqueue, transmit, durable receive and acknowledgement.
5. Crash and process-termination behavior, including partial writes and restart recovery.
6. Expiry, soft deletion, remote deletion, queue purge and archive behavior.
7. Sender, conversation, control-message and acknowledgement identifier scopes.

No implementation or test may treat these open contracts as approved. Executed evidence is required after implementation begins.
