---
name: android-device-testing
description: Real-device compatibility testing for LocalConnect across Android manufacturers and network conditions. Use for regression and compatibility validation.
license: Proprietary
compatibility: Android; real devices; multiple manufacturers; hotspot; Wi-Fi; Bluetooth
metadata:
  author: LocalConnect
  version: "1.0"
---

# Skill: android-device-testing

Responsibility: Real-device compatibility

## When to use

- Testing on real Android devices across manufacturers.
- Validating hotspot isolation and network behavior variance.
- Testing Bluetooth-only and Wi-Fi disconnection scenarios.
- Validating background execution and battery behavior on real devices.

## Behavior

- Test two phones on same Wi-Fi.
- Test two phones on one mobile hotspot.
- Test different Android manufacturers.
- Test Bluetooth-only communication.
- Test Wi-Fi disconnection and network switching.
- Test weak network conditions.
- Record device-specific limitations.

## Outputs

- Real-device test results.
- Device compatibility matrix.
- Record of manufacturer-specific issues.

## Constraints

- Follow Rule 2 (Never damage existing functionality): run regression tests.
- Hotspot operation must be tested across different Android manufacturers.

## LocalConnect Evidence and Authorization

- Research and examples are not protocol selection, dependency approval or implementation authorization.
- Never invent cryptographic algorithms, key formats, wire fields or test results.
- Use the canonical M-0-CLOSURE-PLAN.md for M-0 status and AGENTS.md for agent authority.
- Mark research, owner preference, owner approval and independent-review evidence separately.
- Do not claim a test passed unless an exact command and reproducible result are recorded.
- Do not adopt third-party code or dependencies without license, maintenance, security, compatibility and human approval evidence.

## LocalConnect feature-plan alignment
For LocalConnect tasks, use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for capability inventory and feature order, [11-Development-Roadmap.md](../../11-Development-Roadmap.md) for authoritative milestone gates, and [AGENTS.md](../../AGENTS.md) for authorization. APP/FEAT planning entries and this skill never authorize implementation; preserve owner-decision, independent-review, implementation, and test evidence as distinct states.