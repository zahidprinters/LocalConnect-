---
description: Show project status, gates, and next steps
agent: code
subtask: true
---
Show LocalConnect project status, gate status, and next steps.

## Project: LocalConnect
**Phase**: M-0 Planning — **Coding NOT authorized**

## Gate Status
- **Gate A (M-0 Design Acceptance)**: NOT SATISFIED
  - F-001: Protocol selection + independent review → OPEN (MLS library spike + audit)
  - F-008: Identity/device key lifecycle → OPEN
  - F-009: TLS certificate profile → OPEN
  - F-013: Wire payload semantics → OPEN
  - F-015: Mutual approval atomic outbox → OPEN
  - F-016: Revocation scopes → OPEN
  - F-023: Architecture contracts → OPEN
  - F-024: Database schema → OPEN
  - D-014: Stable discovery-ID privacy conflict → CLARIFICATION NEEDED
  - D-015: Single revocation action semantics → CLARIFICATION NEEDED
  - D-026: MLS implementation library (OpenMLS vs mls-rs) → PENDING SPIKE
  - D-027: Room + SQLCipher 4.21.0 integration → PENDING VERIFICATION

- **Gate B (M-1 Authorization)**: NOT GRANTED
  - Requires: Gate A satisfied + explicit owner authorization with scope/exclusions
  - **Technology selections (D-023–D-032) do NOT grant M-1**

## Technology Baseline (PROVISIONAL — Owner Approved 13 Dec 2026)
| # | Area | Selection | Status |
|---|------|-----------|--------|
| 1 | Language | Kotlin 2.5.0 | ✅ Approved |
| 2 | UI | Jetpack Compose | ✅ Approved |
| 3 | Build | Gradle 9.8.1 + Kotlin DSL + Version Catalogs | ✅ Approved |
| 4 | Crypto | MLS (RFC 9420) direction | ✅ Approved (library pending) |
| 5 | Database | Room + SQLCipher 4.21.0 Community | ✅ Approved (verify) |
| 6 | DI | Manual initially | ✅ Approved |
| 7 | Discovery | NSD/mDNS primary (picker) | ✅ Approved |
| 8 | Transport | TCP + TLS 1.3 only | ✅ Approved |
| 9 | Background | WorkManager + Foreground Services | ✅ Approved |
| 10 | SDK | minSdk 29, targetSdk 36, compileSdk 37 | ✅ Approved |

## Next Required Actions (M-0)
1. **Spike MLS library** — Compare OpenMLS vs mls-rs on Android (build, test vectors, crypto provider)
2. **Verify Room + SQLCipher 4.21.0** — Integration, key management, migration
3. **Complete identity/key/certificate design** (F-008, F-009)
4. **Freeze wire/security contract** (F-013, F-014)
5. **Finalize trust/mutual-approval behavior** (F-015, F-016)
6. **Complete architecture contracts** (F-023)
7. **Decide data/backup/recovery policy** (F-010, F-011, F-012)
8. **Reconcile requirements/features/tests/docs** (F-020, F-021, F-025, F-030)
9. **Conduct independent security review** (Gate A requirement)
10. **Owner records M-0 closure**
11. **Owner grants explicit M-1 authorization** (separate from Gate A)

## First-Release Scope (APPROVED)
- Identity + QR exchange
- Manual/QR endpoint exchange
- Wi-Fi/hotspot transport
- Mutual approval
- Encrypted messaging + offline queue
- Local persistence

## DEFERRED
- Auto discovery, Bluetooth, files, calls, groups, internet P2P, backup/restore mechanism
- QUIC transport, Wi-Fi Direct, BLE proximity

## Environment Ready
- JDK 17 (Temurin 17.0.13) ✅
- Android SDK API 34 ✅
- **Gradle 9.8.1 REQUIRED** (current 8.7 incompatible with Kotlin 2.5.0)
- AVD `localconnect-test` (pixel_7, API 34) ✅
- Project-local caches: `.gradle/`, `temp/` (artifact isolation active)