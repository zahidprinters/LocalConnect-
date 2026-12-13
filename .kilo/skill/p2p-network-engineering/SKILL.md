---
name: p2p-network-engineering
description: Peer-to-peer networking for LocalConnect. Use for network discovery, connection establishment, transport selection, or any P2P communication code. No mandatory central messaging server.
license: Proprietary
compatibility: Android; peer-to-peer transports and discovery candidates pending architecture approval
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: p2p-network-engineering

Responsibility: Peer-to-peer networking

## When to use

- For network discovery, connection establishment, transport selection, or any P2P communication code.

## Technologies

- Discovery: Android NSD / mDNS, UDP broadcast.
- Transport: TCP initially; QUIC as future possibility.
- Bluetooth: BLE / GATT / RFCOMM as fallback.
- Real-time calls: use WebRTC only if it is approved for the applicable milestone; no call transport is selected.

## Behavior

- Detect available network transports and select the best available connection.
- Messaging and calling modules must not need to know the underlying transport (Network Manager abstraction).
- A device on the local network is not automatically trusted; authenticate before private communication.
- Mutual user approval required before trusted connections.
- Handle reconnection after network changes and Wi-Fi disconnection.
- No mandatory central messaging server; direct device-to-device preferred.

## Constraints

- Coding not yet authorized (planning phase).
- Initial local-network implementation should not depend on STUN or TURN.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.