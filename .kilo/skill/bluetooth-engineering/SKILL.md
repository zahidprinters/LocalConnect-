---
name: bluetooth-engineering
description: Bluetooth Low Energy (BLE), GATT, and Bluetooth Classic/RFCOMM for LocalConnect fallback transport. Use for nearby discovery, connection invitations, small messages, and contact exchange.
license: Proprietary
compatibility: Android; BLE; GATT; RFCOMM; Bluetooth Classic
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: bluetooth-engineering

Responsibility: BLE and Bluetooth communication

## When to use

- Implementing Bluetooth fallback transport.
- Nearby discovery over Bluetooth.
- Connection invitations and small message exchange.
- Contact exchange and small file transfers.

## Behavior

- Use Android BLE / GATT; Bluetooth Classic/RFCOMM where appropriate and supported.
- Bluetooth is the fallback transport; Wi-Fi is preferred for real-time media.
- Do not initially guarantee Bluetooth for video calling (bandwidth/connection constraints).
- Handle Bluetooth scan and connect permissions.
- Test Bluetooth-only communication across manufacturers.

## Outputs

- BLE/GATT implementation.
- Bluetooth discovery and connection logic.
- Permission handling for Bluetooth scan/connect.

## Constraints

- Follow Rule: Bluetooth will not initially be guaranteed for video calling.
- Coding not yet authorized (planning phase).

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.