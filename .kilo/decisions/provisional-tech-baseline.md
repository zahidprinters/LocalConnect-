# Architecture Decision Records — LocalConnect Provisional Technology Baseline

**Status**: PROVISIONAL — Owner-approved selections pending ADR formalization and M-1 authorization
**Date**: 13 December 2026
**Owner**: Nadeem Abbas

---

## ADR-001: Language — Kotlin 2.5.0

**Decision**: Use Kotlin 2.5.0 as the primary language.

**Context**: Kotlin is Google's recommended language for Android. Kotlin 2.5.0 (released 2 Dec 2026) adds stable Wasm support and 18-month support lifecycle.

**Compatibility Matrix (verified)**:
| Component | Version Range | Selected |
|-----------|---------------|----------|
| Kotlin | 2.5.0 | 2.5.0 |
| Gradle | 8.14 – 9.8.1 | 9.8.1 (max supported) |
| AGP | 8.8.2 – 9.4.1 | 9.4.1 (max supported) |
| JDK | 17+ | 17 (Temurin 17.0.13) |
| compileSdk | 37 | 37 |
| targetSdk | 36 | 36 |
| minSdk | 29 | 29 |

**Consequences**:
- Kotlin 2.5.0 compiler requires JDK 17+ runtime
- `kotlin-android` plugin deprecated in AGP 9+; use built-in Kotlin support
- KSP preferred over KAPT for annotation processing

**Status**: PROVISIONAL — Pending ADR formalization

---

## ADR-002: UI Framework — Jetpack Compose

**Decision**: Use Jetpack Compose as the UI framework.

**Context**: Google's "Compose First" strategy (May 2026). Compose 1.13+ requires compileSdk 37.1.

**Consequences**:
- ~30-50% larger APK, +30-40% build time vs XML
- Declarative UI = ~50% less code
- Live Preview/Live Edit in Android Studio
- Material 3, adaptive layouts built-in
- Interop with Views via `ComposeView`/`AndroidView`

**Status**: PROVISIONAL — Pending ADR formalization

---

## ADR-003: Build System — Gradle Kotlin DSL + Version Catalogs

**Decision**: Use Gradle 9.8.1 with Kotlin DSL (`build.gradle.kts`) and Version Catalogs (`libs.versions.toml`). Use KSP only when a selected library requires it.

**Context**: Kotlin 2.5.0 requires Gradle 8.14+. Kotlin DSL provides type-safe build scripts with IDE autocomplete.

**Consequences**:
- Type-safe build scripts, compile-time error detection
- Version catalogs centralize dependency versions
- KSP adds 8-15s clean build; only enable when needed

**Status**: PROVISIONAL — Pending ADR formalization

---

## ADR-004: Cryptographic Protocol — MLS (RFC 9420) Direction

**Decision**: Adopt MLS (RFC 9420) as the protocol direction. Final implementation library selection (OpenMLS vs mls-rs) deferred pending Android integration testing and security audit review.

**Context**: 
- Signal Protocol (libsignal) is AGPLv3 — incompatible with Apache 2.0 project license
- MLS is the only modern group protocol with permissive licensing (Apache 2.0 / MIT)
- One-to-one session and identity model must be defined alongside MLS

**Open Questions**:
- OpenMLS: MIT licensed, builds for Android targets but not fully tested on CI
- mls-rs: Apache-2.0/MIT, RFC 9420 conformant, audit status needs review
- Both require JNI/Rust integration; spike needed

**Status**: PROVISIONAL — Direction approved; implementation library pending spike

---

## ADR-005: Database — Room + SQLCipher Community Edition

**Decision**: Use Room 2.6.1/3.x with SQLCipher for Android Community Edition 4.21.0.

**Context**: Room is Google's official ORM. SQLCipher provides AES-256 encryption as drop-in SQLite replacement.

**Implementation Pattern** (to be verified):
1. Generate random 32-byte database passphrase
2. Wrap with Android Keystore AES-256-GCM key (non-exportable, hardware-backed where available)
3. Store IV + ciphertext in DataStore/EncryptedSharedPreferences
4. On open: unwrap → pass raw 32-byte key to SQLCipher: `"x'<64 hex digits>'"`
5. Enable WAL mode: `PRAGMA journal_mode=WAL`

**Open Questions**:
- Verify Room 3.x + SQLCipher 4.21.0 integration
- Confirm key management with Keystore-wrapped raw key
- Test migration from plaintext DB

**Status**: PROVISIONAL — Pending integration verification

---

## ADR-006: Dependency Injection — Manual Initially

**Decision**: Start with manual dependency injection. Add Hilt when application complexity justifies it.

**Context**: Hilt provides compile-time safety and Jetpack integration but adds 8-15s clean build overhead and ~200-400KB APK. Manual DI has zero overhead for small scope.

**Trigger for Hilt adoption**:
- >30 bindings across modules
- Need for `@HiltViewModel` / WorkManager / Navigation integration
- Team decision

**Status**: PROVISIONAL — Pending ADR formalization

---

## ADR-007: Network Discovery — NSD/mDNS Primary

**Decision**: Use NSD/mDNS (NsdManager) with system picker as primary discovery for LAN. Defer Wi-Fi Direct and BLE to future releases.

**Context**: 
- Initial release targets devices on same Wi-Fi LAN/hotspot
- NSD system picker (API 34+) avoids `ACCESS_LOCAL_NETWORK` broad permission
- Wi-Fi Direct: no-AP fallback, not required for first release
- BLE: proximity trigger only, deferred

**Permissions (targetSdk 36)**:
- `CHANGE_WIFI_MULTICAST_STATE` (pre-Android 13)
- `ACCESS_FINE_LOCATION` (pre-Android 13 for Wi-Fi scan)
- NSD picker avoids `ACCESS_LOCAL_NETWORK` (required targetSdk 37+)

**Status**: PROVISIONAL — Pending ADR formalization

---

## ADR-008: Transport — TCP + TLS 1.3 Only (Initial)

**Decision**: Use TCP + TLS 1.3 for all transport initially. Defer QUIC to future release when network migration is required.

**Context**: 
- LAN-only initial design doesn't justify QUIC complexity
- QUIC battery standby claims (3-5x) need actual measurements
- TCP + TLS 1.3 is universal, kernel-optimized, lower CPU
- Connection migration not needed for static LAN

**Future QUIC trigger**: Multi-network handoff (Wi-Fi → cellular), 0-RTT requirement for call setup

**Status**: PROVISIONAL — Pending ADR formalization

---

## ADR-009: Background Execution — WorkManager + Foreground Services

**Decision**: Split strategy:
- **WorkManager**: Deferrable tasks (message retry, periodic sync, log upload, DB maintenance)
- **Foreground Services**: Active user-visible communication (calls, P2P keepalive, file transfer)

**API 34-36 Quotas to Respect**:
- Android 14+ (target 34+): FG service types mandatory
- Android 15+ (target 35+): `dataSync`/`mediaProcessing` capped 6hrs/24hr
- Android 16+ (target 36+): Job runtime quotas; user-initiated data transfer jobs exempt

**Status**: PROVISIONAL — Pending ADR formalization

---

## ADR-010: SDK Versions

**Decision**: 
| Setting | Value |
|---------|-------|
| minSdk | 29 (Android 10) |
| targetSdk | 36 (Android 16) — Play required from Aug 31, 2026 |
| compileSdk | 37 (Android 17) — integer API level |

**Context**: 
- `compileSdk 37` (not 37.1) — minor API levels only in compileSdk
- Target SDK 36 avoids mandatory `ACCESS_LOCAL_NETWORK` (target 37+)
- Must design for API 37 local-network permission migration

**Status**: PROVISIONAL — Pending ADR formalization

---

## Summary of All 10 Decisions

| # | Area | Selection | Status |
|---|------|-----------|--------|
| 1 | Language | Kotlin 2.5.0 | PROVISIONAL |
| 2 | UI Framework | Jetpack Compose | PROVISIONAL |
| 3 | Build System | Gradle 9.8.1 + Kotlin DSL + Version Catalogs | PROVISIONAL |
| 4 | Cryptography | MLS (RFC 9420) direction | PROVISIONAL |
| 5 | Database | Room + SQLCipher 4.21.0 Community | PROVISIONAL |
| 6 | Dependency Injection | Manual initially | PROVISIONAL |
| 7 | Network Discovery | NSD/mDNS primary (picker) | PROVISIONAL |
| 8 | Transport | TCP + TLS 1.3 only | PROVISIONAL |
| 9 | Background Execution | WorkManager + Foreground Services | PROVISIONAL |
| 10 | SDK Versions | minSdk 29, targetSdk 36, compileSdk 37 | PROVISIONAL |

---

## Next Steps

1. **Formalize ADRs** — Create individual ADR files in `.kilo/decisions/`
2. **Update decision-register.md** — Record owner approval with date
3. **Validate build matrix** — Test Kotlin 2.5.0 + AGP 9.4.1 + Gradle 9.8.1 + compileSdk 37
4. **Spike MLS library** — Compare OpenMLS vs mls-rs on Android
5. **Spike SQLCipher + Room** — Verify integration and key management
6. **Obtain M-1 Authorization** — Explicit owner approval per AGENTS.md Rule 7

**M-1 Authorization is NOT granted by these selections.** Per AGENTS.md Rule 7: "Require explicit authorization before... Starting implementation while the project is in planning."