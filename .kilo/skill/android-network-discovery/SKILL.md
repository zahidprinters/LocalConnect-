---
name: android-network-discovery
description: Wi-Fi, NSD, and mDNS device discovery for LocalConnect. Use when implementing nearby user discovery over Wi-Fi or hotspot.
license: Proprietary
compatibility: Android; NSD; mDNS; UDP broadcast; Wi-Fi
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: android-network-discovery

Responsibility: Wi-Fi, NSD and mDNS

## When to use

- Implementing Wi-Fi or hotspot device discovery.
- Discovering nearby LocalConnect devices on the same LAN.
- Handling device announcements and availability.

## Behavior

- Use Android Network Service Discovery (NSD) and mDNS/DNS-SD.
- Use UDP broadcast where appropriate.
- Identify devices on the same LAN.
- Support discovery across different Android manufacturers (test hotspot isolation variance).
- Discovery must not automatically create trusted connections.

## Outputs

- Discovery service implementation.
- Device announcement and availability tracking.
- Discovery permission handling.

## Constraints

- Follow Rule: Discovery must not automatically create trusted connections.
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