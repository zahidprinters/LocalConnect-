# Dependency Register

Third-party dependencies tracked with version, license, maintenance status, security history, and Android compatibility.

## Build toolchain

| Dependency | Purpose | Version | License | Maintenance | Security history | Android compatible | Approval status |
|------------|---------|---------|---------|-------------|------------------|--------------------|-----------------|
| Kotlin | Language | 2.5.0 | Apache 2.0 | Active (JetBrains) | Good | Yes | Valid candidate; incompatible with registered Gradle 8.5 / AGP 8.2.0 |
| Jetpack Compose | UI | 1.5.4 | Apache 2.0 | Active (Google) | Good | Yes | Proposed |
| Hilt | Dependency injection | 2.48 | Apache 2.0 | Active (Google) | Good | Yes | Proposed |
| Coroutines + Flow | Async | 1.7.3 | Apache 2.0 | Active (JetBrains) | Good | Yes | Proposed |
| Gradle (Kotlin DSL) | Build system | 8.5 | Apache 2.0 | Active | Good | Yes | Rejected (incompatible toolchain) |
| Android Gradle Plugin | Build | 8.2.0 | Apache 2.0 | Active (Google) | Good | Yes | Rejected (incompatible toolchain) |

## Build toolchain compatibility

The official [Kotlin Gradle plugin compatibility table](https://kotlinlang.org/docs/gradle-configure-project.html#apply-the-plugin), checked 8 December 2026, lists Kotlin Gradle Plugin 2.5.0 as fully supported with Gradle 8.14–9.8.1 and Android Gradle Plugin 8.8.2–9.4.1. It notes that newer versions may be used but can produce deprecation warnings or lack feature support. Registered Gradle 8.5 and AGP 8.2.0 are below the fully supported minimums and are therefore **incompatible** with Kotlin 2.5.0. Do not use that combination. No replacement toolchain is selected or approved; verify a complete, current compatibility matrix before M-1 setup.

### SDK version verification

| SDK component | Declared version | Verified? | Notes |
|---------------|-----------------|-----------|-------|
| Minimum SDK | API 29 | Unverified | Declared in `01-Requirements-and-Product-Specification.md` line 52 |
| Target SDK | API 36 | Unverified | Declared in `01-Requirements-and-Product-Specification.md` line 69 |
| Compile SDK | API 37 | Unverified | Declared in `01-Requirements-and-Product-Specification.md` line 69 |

**Note:** SDK versions are declared in the requirements document but have not been verified against actual Android SDK platform availability or build tool compatibility.


## Local database

| Dependency | Purpose | Version | License | Maintenance | Security history | Android compatible | Approval status |
|------------|---------|---------|---------|-------------|------------------|--------------------|-----------------|
| Room / SQLite | Local DB | 2.6.1 | Apache 2.0 | Active (Google) | Good | Yes | Proposed |
| SQLCipher | Encrypted database | 4.6.0 Community Edition | BSD-like with attribution | Active (Zetetic) | Good | Yes | Candidate |
| Android Keystore | Key storage | Platform | — | Google | Good | Yes | Proposed |

## Cryptography

| Dependency | Purpose | Version | License | Maintenance | Security history | Android compatible | Approval status |
|------------|---------|---------|---------|-------------|------------------|--------------------|-----------------|
| Libsodium | Crypto primitives | 1.0.18 | ISC | Active | Excellent | Yes (Android port) | Candidate |
| BouncyCastle | Crypto algorithms | 1.76 | MIT-like | Active | Good | Yes | Candidate |
| Signal Protocol lib | Double Ratchet | TBD | AGPLv3 (copyleft; licensing review required) | Active (Signal) | Excellent | TBD | Candidate |
| MLS library | Group key management | TBD | TBD | TBD | TBD | TBD | Candidate |

## Networking

| Dependency | Purpose | Version | License | Maintenance | Security history | Android compatible | Approval status |
|------------|---------|---------|---------|-------------|------------------|--------------------|-----------------|
| OkHttp | HTTP client | 4.12.0 | Apache 2.0 | Active (Square) | Good | Yes | Candidate |
| Conscrypt | TLS provider | 2.5.1 | Apache 2.0 | Active (Google) | Good | Yes | Candidate |
| WebRTC | Real-time media | TBD | BSD-like | Active (Google) | Good | Yes (Android SDK) | Candidate |

## Serialization and utilities

| Dependency | Purpose | Version | License | Maintenance | Security history | Android compatible | Approval status |
|------------|---------|---------|---------|-------------|------------------|--------------------|-----------------|
| Kotlinx Serialization | JSON/binary | 1.5.1 | Apache 2.0 | Active (JetBrains) | Good | Yes | Proposed |
| Moshi | JSON | 1.15.0 | Apache 2.0 | Active (Square) | Good | Yes | Candidate |
| ZXing | QR code scanning | 5.0.1 | Apache 2.0 | Active | Good | Yes | Proposed |

## Testing

| Dependency | Purpose | Version | License | Maintenance | Security history | Android compatible | Approval status |
|------------|---------|---------|---------|-------------|------------------|--------------------|-----------------|
| JUnit | JVM unit testing | 5.10.0 | EPL 2.0 | Active | Good | Yes | Proposed |
| AndroidX Test | Android instrumentation testing | 1.6.0 | Apache 2.0 | Active (Google) | Good | Yes | Proposed |
| Mockito | Mocking | 5.12.0 | MIT | Active | Good | Yes | Proposed |
| Turbine | Flow testing | 1.0.0 | Apache 2.0 | Active (CashApp) | Good | Yes | Proposed |

## Dependency audit rules

1. **No major dependency approved solely because it appears in this register.**
2. All dependencies must be checked for: maintenance status, licensing, security history, Android compatibility.
3. Security-sensitive dependencies (crypto, networking) require Security Engineer review.
4. Cryptographic libraries must be established and maintained — never custom implementations.
5. License compatibility must be verified before adoption.
6. Version must be pinned; no floating versions.
7. Dependency changes require impact analysis and human approval for major dependencies (Rule 7).

## Approval status summary

| Status | Count |
|--------|-------|
| Proposed | 11 |
| Candidate | 9 |
| Approved | 0 |
| Rejected | 3 |

**Total entries: 23**

**Version validation note:** All versions listed are unverified candidate versions. The dependency-auditing skill must verify each version against current 2026 releases, check for security advisories (CVE databases), and confirm license compatibility before any dependency is approved. Kotlin 2.5.0 (released Dec 2, 2026) is listed as a candidate and must be verified for Android Gradle Plugin compatibility before adoption.

**Serialization status:** The legacy wire draft contains encoding proposals, but no canonical wire encoding is selected. Kotlinx Serialization and Moshi remain unapproved candidates for non-wire data; their use for protocol framing must follow the selected protocol and approved wire contract. Do not treat the current draft as a serialization requirement.

No dependencies approved yet. All require security review and human approval before adoption.

**Signal library license note:** The Signal Protocol library is identified as AGPLv3, which introduces significant copyleft and distribution obligations. Combining or distributing software under different licenses requires legal compatibility analysis; the impact depends on how the library is integrated and distributed. Owner approval and licensing review are required before adoption. AGPLv3 is not automatically incompatible with MIT, but the specific integration model must be legally reviewed.

## 10 December 2026 primary-source research record

| Source | Verified finding | Evidence status |
|--------|------------------|-----------------|
| https://github.com/signalapp/libsignal | libsignal hosts the Signal Protocol and AGPL-3.0 license | Maintained library candidate only; exact Android artifact, release, ABI support and legal compatibility remain pending |
| https://www.rfc-editor.org/rfc/rfc9420 | RFC 9420 defines the MLS protocol; RFC 9420 is an IETF Proposed Standard | Standards evidence verified; implementation maturity and Android integration remain pending |
| https://kotlinlang.org/docs/gradle-configure-project.html | Kotlin 2.5.0 compatibility table requires Gradle 8.14–9.8.1 and AGP 8.8.2–9.4.1 | Directly verified; registered 8.5 / 8.2.0 combination is incompatible |
| https://developer.android.com/develop/connectivity/wifi/wifi-permissions | API 33+ apps may require `NEARBY_WIFI_DEVICES`; location/target-SDK behavior differs by API | Verified for Wi-Fi APIs; exact target SDK and runtime matrix remain pending |
| https://www.zetetic.net/sqlcipher/sqlcipher-for-android/ | SQLCipher for Android has commercial/community integration and native library requirements | Candidate evidence only; edition, exact release, license, ABI and CVE review remain pending |
| https://developer.android.com/studio/releases/gradle-plugin | AGP 9.5 release notes specify Gradle 9.6, JDK 17 and API 37 support | Current research snapshot; exact selected matrix remains pending |

This source record is research evidence, not owner approval, protocol selection, dependency adoption or security review.

## D-021 — Dependency/Toolchain Compatibility Decision

**Owner acceptance (8 December 2026):** The owner accepted the finding that the registered Kotlin 2.5.0 / Gradle 8.5 / AGP 8.2.0 combination is incompatible.

**Owner direction (10 December 2026):** Nadeem Abbas authorized replacement-toolchain selection, but no exact replacement, tested matrix, license, CVE or ABI evidence exists.

**Status:** Incompatibility accepted; replacement toolchain unapproved
**Approver:** Nadeem Abbas
**Date:** 10 December 2026
**Decision revision:** 2

**Decision:** Dependency/toolchain compatibility — Kotlin Gradle Plugin 2.5.0 is fully supported with Gradle 8.14–9.8.1 and Android Gradle Plugin 8.8.2–9.4.1; registered Gradle 8.5 / AGP 8.2.0 are outside those ranges and incompatible. This finding does not select a replacement toolchain. No dependency is approved until versions, licenses, security advisories and Android compatibility are verified.

**Dependencies:**
- F-001 (protocol selection): Only for cryptographic library selection. General build tooling (Kotlin, Gradle, AGP, Room, testing frameworks, CI) does not depend on F-001.
- F-019 (Dependency compatibility): This decision is part of F-019 resolution.

**Required owner actions:**
1. Select compatible toolchain (Kotlin version + Gradle + AGP + JDK)
2. Verify all dependency versions against 2026 releases
3. Resolve Signal Protocol lib AGPLv3 licensing concern
4. Approve or reject each dependency individually
5. Confirm SQLCipher edition (community vs commercial)
