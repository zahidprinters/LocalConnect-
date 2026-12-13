---
description: Run project checks (lint, typecheck, tests, doc validation, build matrix)
agent: code
subtask: true
---
Run all project validation checks.

## Current Phase: M-0 Planning (Coding NOT authorized)

### Documentation Validation (available now)
- Check Markdown links in all `.md` files
- Validate document cross-references
- Verify decision register consistency
- Check requirement traceability

### Build Matrix Validation (M-0 — no project yet)
```bash
# Verify Kotlin 2.5.0 + Gradle 9.8.1 + AGP 9.4.1 + compileSdk 37 compatibility
# Run when Gradle 9.8.1 is installed:
gradle --version
# Expected: Gradle 9.8.1, Kotlin 2.5.0, JDK 17

# Check Android SDK platforms
sdkmanager --list_installed | grep "platforms;android-37"
# Expected: android-37 installed for compileSdk 37
```

### When Android Project Exists (Phase 1+)
```bash
# Build & lint
./gradlew lint
./gradlew ktlintCheck
./gradlew detekt

# Tests
./gradlew test
./gradlew connectedAndroidTest

# Dependency checks
./gradlew dependencyCheckAnalyze
./gradlew dependencyUpdates

# Verify build matrix
./gradlew dependencies --configuration releaseRuntimeClasspath | grep -E "(kotlin|agp|room|sqlcipher|compose)"
```

### Gates Check
- Gate A: M-0 design acceptance (independent review + owner decisions)
- Gate B: Explicit M-1 implementation authorization

If no Android project exists, report: "M-0 Planning phase — no build system configured. Gate A and M-1 authorization required before implementation."