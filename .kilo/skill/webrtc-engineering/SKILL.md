---
name: webrtc-engineering
description: Candidate-specific guidance for voice and video calling using WebRTC. Use only if WebRTC is approved for the relevant milestone.
license: Proprietary
compatibility: Android; WebRTC, STUN/TURN and ICE are unapproved candidates pending scope and architecture decisions
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: webrtc-engineering

Responsibility: Voice and video calling

## When to use

- Implementing incoming/outgoing voice and video calls.
- Audio and video capture, real-time transmission.
- Call signaling and ICE connectivity checks.
- Call history, mute, speaker, camera controls, termination.

## Behavior

- If WebRTC is owner-approved, use its documented media and connectivity mechanisms; do not treat it as the selected call transport beforehand.
- For local calls, signaling happens directly between devices.
- Calling module independent of messaging module (calls work with notifications disabled).
- Initial local-network implementation should not depend on STUN or TURN.
- For internet P2P: investigate STUN, TURN, IPv6, port forwarding, manual connection exchange.
- A TURN server relays media but is not a central messaging server.

## Outputs

- Calling module (voice/video).
- Call signaling implementation.
- Call history and controls.

## Constraints

- Follow Rule: calls independent of messaging module.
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