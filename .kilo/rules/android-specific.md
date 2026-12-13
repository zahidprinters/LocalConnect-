# Rule: Android-specific development

Android platform requirements and constraints for LocalConnect.

## Permissions

- Request permissions only when the relevant feature is used (not upfront).
- Potential permissions: Nearby Wi-Fi devices, Network state, Internet, Bluetooth scan and connect, Microphone, Camera, Notifications, Foreground services, File access through Storage Access Framework.

## Background operation

- Android restricts background execution, network access, and automatic application startup.
- Use Foreground Services / WorkManager for background work.
- An incoming call or message may not be reliably received when Android has suspended or force-stopped the application.
- Include reconnection logic, battery-efficient discovery, graceful handling of process termination.
- Do not promise WhatsApp-like always-on notifications without a push service or active device connection.

## Version targeting

- Target API 29 minimum, API 36 target, API 37 compile SDK for forward compatibility.
- Test across different Android manufacturers (hotspot isolation and network behavior vary).

## Enforcement

All Android code must respect permission-at-point-of-use and background execution limits.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.