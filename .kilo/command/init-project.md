---
description: Initialize minimal Android project skeleton (requires Gate A + M-1 authorization)
agent: android
subtask: true
---
Initialize the minimal LocalConnect Android project skeleton.

## Prerequisites (MUST be satisfied)
- [ ] Gate A: M-0 design acceptance with evidence
- [ ] Independent cryptographic/security review completed
- [ ] Owner explicitly authorizes M-1 in writing (date, scope, exclusions)
- [ ] Compatible toolchain verified (Kotlin 2.5.0 + Gradle 9.8.1 + AGP 9.4.1 + JDK 17)

## Approved Technology Stack (D-023 through D-032)
| Area | Selection |
|------|-----------|
| Language | Kotlin 2.5.0 |
| UI | Jetpack Compose |
| Build | Gradle 9.8.1 + Kotlin DSL + Version Catalogs (`libs.versions.toml`) |
| DI | Manual initially (Hilt deferred) |
| Database | Room 2.6.1/3.x + SQLCipher 4.21.0 Community |
| Discovery | NSD/mDNS primary (system picker) |
| Transport | TCP + TLS 1.3 only |
| Crypto | MLS (RFC 9420) direction; library pending spike |
| Background | WorkManager (deferrable) + Foreground Services (active) |
| SDK | minSdk 29, targetSdk 36, compileSdk 37 |

## Project Structure (per 02-System-Architecture.md)
```
LocalConnect/
├── settings.gradle.kts
├── build.gradle.kts (root)
├── gradle.properties
├── libs.versions.toml (Version Catalog)
├── gradle/
│   └── wrapper/
├── app/
│   ├── build.gradle.kts
│   └── src/
│       ├── main/
│       │   ├── AndroidManifest.xml
│       │   ├── java/com/localconnect/
│       │   │   └── MainApplication.kt
│       │   └── res/
│       └── test/
├── core/
│   ├── common/
│   ├── models/
│   ├── database/
│   ├── crypto/
│   ├── logging/
│   ├── feature-registry/
│   ├── hooks/
│   └── testing/
├── services/
│   ├── identity/
│   ├── trust/
│   ├── secure-session/
│   ├── network/
│   ├── discovery/
│   ├── messaging-engine/
│   ├── transfer-engine/
│   └── notification/
├── transport/
│   ├── transport-api/
│   ├── wifi/
│   ├── bluetooth/
│   └── internet-p2p/
└── features/
    ├── splash/
    ├── developer/
    ├── onboarding/
    ├── profile/
    ├── contacts/
    ├── nearby/
    ├── messaging/
    ├── groups/
    ├── calling/
    ├── file-sharing/
    └── settings/
```

## Initial M-1 Shell Scope (per roadmap)
- Splash/startup screen
- Safe core/database initialization
- Module registry + universal hooks
- Redacted diagnostics
- Debug-only feature controls (disabled in release)
- NO messaging, discovery, calls, or file transfer enabled

## Build Configuration Requirements (Validated Matrix)
```toml
# libs.versions.toml (Version Catalog)
[versions]
kotlin = "2.5.0"
agp = "9.4.1"
gradle = "9.8.1"
compileSdk = 37
targetSdk = 36
minSdk = 29
room = "2.6.1"
sqlcipher = "4.21.0"
compose-bom = "2026.11.00"
coroutines = "1.8.0"
lifecycle = "2.8.0"
junit = "5.10.0"
```

```kotlin
// Root build.gradle.kts
plugins {
    id("com.android.application") version "9.4.1" apply false
    id("org.jetbrains.kotlin.android") version "2.5.0" apply false
    id("org.jetbrains.kotlin.ksp") version "2.5.0" apply false  // when needed
}
```

```kotlin
// app/build.gradle.kts
android {
    namespace = "com.localconnect"
    compileSdk = 37
    defaultConfig {
        minSdk = 29
        targetSdk = 36
    }
    kotlinOptions { jvmTarget = "17" }
}

dependencies {
    implementation(libs.androidx.core.ktx)
    implementation(libs.androidx.activity.compose)
    implementation(libs.androidx.compose.bom)
    implementation(libs.androidx.room.runtime)
    implementation(libs.sqlcipher)
    kapt(libs.androidx.room.compiler)
}
```

## After Creation
1. Run `./gradlew assembleDebug` — verify build
2. Run `./gradlew lint` — verify no issues
3. Run `./gradlew test` — verify test infrastructure
4. Commit to Git with message: `feat(M1): initialize project skeleton`

**If prerequisites not met**: Report which gates are blocking and do not create any files.

**Reminder**: M-1 authorization is SEPARATE from technology selections (AGENTS.md Rule 7). These selections are PROVISIONAL pending ADR formalization.