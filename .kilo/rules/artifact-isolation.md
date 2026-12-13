# Rule: Build Artifacts and Temporary Files Isolation

## Purpose
Prevent build outputs, logs, temporary files, and compilation artifacts from polluting the project directory or OS temp locations outside controlled paths.

## Requirements

### 1. Project Directory Hygiene
- **No build outputs in source tree**: `build/`, `out/`, `bin/`, `obj/`, `*.class`, `*.dex`, `*.apk`, `*.aar` must not exist in the project root or module directories except under `*/build/` (Gradle standard) which is gitignored.
- **No logs in project root**: `*.log`, `*.tmp`, `*.temp`, `hs_err_pid*.log` must not be written to project directories.
- **No IDE/config leakage**: `.idea/`, `.vscode/`, `*.iml`, `.classpath`, `.project` must be gitignored and not committed.

### 2. Gradle Configuration (when project exists)
```kotlin
// settings.gradle.kts or root build.gradle.kts
rootProject.buildDir = layout.buildDirectory.dir("root-build")

allprojects {
    buildDir = layout.buildDirectory.dir(project.name)
}

// Ensure wrapper uses project-local cache
gradle.properties:
org.gradle.caching=true
org.gradle.daemon=true
org.gradle.parallel=true
```

### 3. Environment Isolation
- **Gradle caches**: Use `GRADLE_USER_HOME` = `D:\LocalConnect\.gradle` (project-local) NOT `%USERPROFILE%\.gradle`
- **Android SDK caches**: Use `ANDROID_SDK_ROOT` = `D:\Android\Sdk` (already configured)
- **Kotlin daemon**: `kotlin.daemon.jvm.options` directed to project-local temp
- **Temp directories**: All tool temp output directed to `D:\LocalConnect\temp\` (project-controlled)

### 4. Shell Environment (setup-env.ps1)
```powershell
# Project-local Gradle cache
$env:GRADLE_USER_HOME = "D:\LocalConnect\.gradle"

# Project-local temp for all tools
$env:TEMP = "D:\LocalConnect\temp"
$env:TMP = "D:\LocalConnect\temp"

# Kotlin compiler temp
$env:KOTLIN_DAEMON_TEMP = "D:\LocalConnect\temp\kotlin"

# Java temp
$env:JAVA_TMPDIR = "D:\LocalConnect\temp\java"
```

### 5. Git Ignore Rules (mandatory when project created)
```gitignore
# Build outputs
*/build/
*/out/
*.apk
*.aar
*.class
*.dex

# Gradle
.gradle/
gradle/wrapper/gradle-wrapper.jar
!gradle/wrapper/gradle-wrapper.properties

# Local caches
.gradle/
.kotlin/
.local/
.temp/

# IDE
.idea/
.vscode/
*.iml
*.iws
*.ipr

# OS
.DS_Store
Thumbs.db

# Logs
*.log
*.tmp
*.temp
hs_err_pid*.log

# Project temp (controlled)
temp/
!temp/.gitkeep
```

### 6. Enforcement
- **Pre-commit hook** (when project exists): Scan for prohibited files in staged changes
- **CI check**: Fail if build artifacts detected outside `*/build/`
- **Agent rule**: AI agents must never write to project root except source/docs/config

### 7. Current Project State
- `D:\LocalConnect\temp\` — **Authorized** project temp folder (extracted archive, test work)
- `D:\LocalConnect\LocalConnect_temp\` — **Authorized** extraction staging (can be removed after review)
- `.kilo/tools.json` — Records all authorized paths
- `.kilo/setup-env.ps1` — Configures isolated environment per session

## Violation Response
If artifacts appear outside authorized locations:
1. Identify source (misconfigured tool, bad script, agent error)
2. Fix configuration (Gradle buildDir, env vars, IDE settings)
3. Clean up and add to gitignore
4. Document in decision register if new pattern discovered