# 10-UI-UX-and-User-Journeys

LocalConnect — UI/UX and User Journeys

**Status:** Planning draft. D-010 approves Clean Architecture, modular MVVM and feature modules. The UI toolkit remains unselected; Jetpack Compose and Compose-specific guidance below are candidates only.

## UI principles

- Modern, lightweight, responsive, accessible.
- Use the UI toolkit selected through the approved architecture decision.
- Clean Architecture + modular MVVM with feature modules (D-010 owner-approved; detailed module/API contracts remain open under F-023).
- If Jetpack Compose is selected, prefer stateless composables with hoisted state.

## Main navigation

1. Chats
2. Contacts
3. Calls
4. Nearby
5. Settings

## Main screens

### Initial shell screens (M-1 planning)

- Splash/startup and initialization failure
- Minimal app shell/navigation
- Developer Mode (debuggable builds only)
- Feature registry/toggles (optional features only; security controls cannot be disabled)
- Module health and redacted diagnostics
- Database/storage and network capability status

Developer Mode must not expose message plaintext, credentials, private keys or tokens. Release builds must not contain controls that bypass authorization, trust, permissions or validation.

- Welcome and setup
- Profile creation
- Identity and QR code
- Nearby users
- Connection requests
- Trusted contacts
- Chat list
- Individual chat
- Group chat
- Incoming call
- Active voice call
- Active video call
- File transfer
- Privacy and security settings
- Network diagnostics

## Permission UX

Permissions requested at point of use, not upfront. Clear explanation of why each permission is needed.

## Background mode UX

Ongoing notification when foreground service is active. User can see what is running and stop operations.

## Deliverable status

Compose UI screens, navigation graph, permission dialogs, and background notifications specified during feature implementation milestones.
