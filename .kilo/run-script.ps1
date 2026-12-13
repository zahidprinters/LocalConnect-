#!/usr/bin/env pwsh
<#
.SYNOPSIS
    LocalConnect Agent Manager Run Script
.DESCRIPTION
    Starts the development environment for Agent Manager worktrees.
    Runs from the worktree directory.
#>

param(
    [string]$WorktreePath = (Get-Location).Path,
    [string]$RepoPath = (Get-Item "D:\LocalConnect").FullName
)

# Load environment
. "$RepoPath\.kilo\setup-env.ps1"

Write-Host "LocalConnect Agent Manager Run Script" -ForegroundColor Green
Write-Host "Worktree: $WorktreePath" -ForegroundColor Cyan
Write-Host "Repo:     $RepoPath" -ForegroundColor Cyan

# Check if Android project exists
$projectRoot = if (Test-Path "$WorktreePath\build.gradle.kts") { $WorktreePath } elseif (Test-Path "$WorktreePath\build.gradle") { $WorktreePath } elseif (Test-Path "$RepoPath\build.gradle.kts") { $RepoPath } elseif (Test-Path "$RepoPath\build.gradle") { $RepoPath } else { $null }

if ($projectRoot) {
    Write-Host "Project found at: $projectRoot" -ForegroundColor Green
    Set-Location $projectRoot
    
    # Start emulator if AVD exists
    $avdName = "localconnect-test"
    $avdExists = & "$env:ANDROID_HOME\cmdline-tools\latest\bin\avdmanager.bat" list avd 2>$null | Select-String $avdName
    if ($avdExists) {
        Write-Host "Starting emulator: $avdName" -ForegroundColor Yellow
        Start-Process "$env:ANDROID_HOME\emulator\emulator.exe" -ArgumentList "-avd $avdName -no-snapshot-load" -NoNewWindow
        Start-Sleep 10
    }
    
    # Run Gradle tasks (example: assembleDebug)
    Write-Host "Running ./gradlew assembleDebug..." -ForegroundColor Yellow
    & "./gradlew.bat" assembleDebug
} else {
    Write-Host "No Android project found. Run Phase 1 setup first." -ForegroundColor Red
    Write-Host "See ROADMAP.md Phase 1: 'Create minimal buildable Android project'" -ForegroundColor Cyan
}