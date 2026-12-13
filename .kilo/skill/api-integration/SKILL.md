---
name: api-integration
description: API design and integration for LocalConnect network and service layers. Use for network transport, discovery, or service API contracts.
license: Proprietary
compatibility: Android; approved network transports and APIs (pending architecture approval)
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: api-integration

Responsibility: API design and integration

## When to use

- Designing network transport APIs (TCP initially, QUIC future).
- Implementing device discovery (NSD, mDNS, UDP broadcast).
- Integrating Bluetooth (BLE/GATT/RFCOMM) or WebRTC only if included in the approved first-release scope.
- Defining shared service contracts.

## Behavior

- Validate all incoming network data before processing.
- Define stable, versioned service contracts.
- Keep transport details abstracted behind the Network Manager.
- Use TLS-secured connections; do not invent crypto.
- Handle reconnection and network switching gracefully.

## Outputs

- API interface definitions and contracts.
- Network transport implementation.
- Integration tests for service contracts.

## Constraints

- Never invent cryptographic algorithms.
- Validate incoming network data.
- Follow Rule 4 (Security first).

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.