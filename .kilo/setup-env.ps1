#!/usr/bin/env pwsh
<#
.SYNOPSIS
    LocalConnect Development Environment Setup Script
.DESCRIPTION
    Configures the shell environment for LocalConnect Android development.
    Enforces artifact isolation per .kilo/rules/artifact-isolation.md
    Run this in each new PowerShell session, or add to your profile.
#>

# Tool paths
$androidSdk = "D:\Android\Sdk"
$jdk17 = "D:\Android\jdk-17\jdk-17.0.13+11"
$gradle = "D:\Android\gradle-8.7"
$projectRoot = "D:\LocalConnect"

# Project-local caches and temp (ARTIFACT ISOLATION)
$env:GRADLE_USER_HOME = "$projectRoot\.gradle"
$env:TEMP = "$projectRoot\temp"
$env:TMP = "$projectRoot\temp"
$env:KOTLIN_DAEMON_TEMP = "$projectRoot\temp\kotlin"
$env:JAVA_TMPDIR = "$projectRoot\temp\java"

# Ensure project-local directories exist
@(
    "$projectRoot\.gradle",
    "$projectRoot\temp",
    "$projectRoot\temp\kotlin",
    "$projectRoot\temp\java"
) | ForEach-Object {
    if (-not (Test-Path $_)) { New-Item -ItemType Directory -Path $_ -Force | Out-Null }
}

# Set environment variables
$env:JAVA_HOME = $jdk17
$env:ANDROID_HOME = $androidSdk
$env:ANDROID_SDK_ROOT = $androidSdk
$env:GRADLE_HOME = $gradle

# Prepend to PATH (order matters - JDK 17 before JDK 8)
$pathsToAdd = @(
    "$jdk17\bin",
    "$gradle\bin",
    "$androidSdk\cmdline-tools\latest\bin",
    "$androidSdk\platform-tools",
    "$androidSdk\emulator"
)

foreach ($p in $pathsToAdd) {
    if (-not ($env:Path -split ';' | Where-Object { $_ -ieq $p })) {
        $env:Path = "$p;$($env:Path)"
    }
}

# Verify
Write-Host "LocalConnect dev environment configured:" -ForegroundColor Green
Write-Host "  JAVA_HOME         = $env:JAVA_HOME"
Write-Host "  ANDROID_HOME      = $env:ANDROID_HOME"
Write-Host "  GRADLE_HOME       = $env:GRADLE_HOME"
Write-Host "  GRADLE_USER_HOME  = $env:GRADLE_USER_HOME (project-local)"
Write-Host "  TEMP/TMP          = $env:TEMP (project-local)"
Write-Host ""
Write-Host "Verifying tools..."
& "$env:JAVA_HOME\bin\java" -version 2>&1 | Select-Object -First 1
& "$env:GRADLE_HOME\bin\gradle.bat" --version 2>&1 | Select-Object -First 3
& "$env:ANDROID_HOME\platform-tools\adb.exe" version 2>&1 | Select-Object -First 1

Write-Host ""
Write-Host "Run 'avdmanager list' to see available AVDs" -ForegroundColor Cyan
Write-Host "Run 'emulator -avd localconnect-test' to start emulator" -ForegroundColor Cyan
Write-Host ""
Write-Host "Artifact isolation ACTIVE — all caches/temp directed to project-local paths" -ForegroundColor Green