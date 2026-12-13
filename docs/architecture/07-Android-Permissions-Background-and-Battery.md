# 07-Android-Permissions-Background-and-Battery

LocalConnect — Android Permissions, Background Operation, and Battery

## Permissions requested when needed

| Feature | Permission / capability |
|---------|------------------------|
| Local Wi-Fi communication | Internet/network permissions and applicable local-network access |
| Automatic Wi-Fi discovery | Later-release scope; NSD/mDNS access and applicable multicast handling, pending approval |
| Bluetooth discovery | BLUETOOTH_SCAN |
| Bluetooth advertising | BLUETOOTH_ADVERTISE |
| Bluetooth connection | BLUETOOTH_CONNECT |
| Voice recording | RECORD_AUDIO |
| Video calls | CAMERA |
| Notifications | POST_NOTIFICATIONS (applicable Android versions) |
| Ongoing operations | Foreground-service declarations and permissions |
| File access | Storage Access Framework where possible |

**Android Bluetooth permissions differ by target SDK version.**

### Android local-network permission by target SDK (verified against Android Developers)

| Target SDK | Android version | Local-network (LAN) access permission | Internet access | Notes |
|------------|-----------------|---------------------------------------|-----------------|-------|
| API 29–32 | Android 10–12L | `ACCESS_FINE_LOCATION` (and `ACCESS_COARSE_LOCATION` for Bluetooth scan) | `INTERNET` | Wi-Fi scan/discovery gated on location permission |
| API 33–36 | Android 13–16 | `NEARBY_WIFI_DEVICES` for Wi-Fi management/discovery; `ACCESS_FINE_LOCATION` only if deriving physical location from Wi-Fi (set `maxSdkVersion="32"`) | `INTERNET` | Location no longer needed for plain Wi-Fi access if location is not derived from Wi-Fi |
| API 37+ | Android 17+ | `ACCESS_LOCAL_NETWORK` (NEARBY_DEVICES permission group) | `INTERNET` | LAN gated by `ACCESS_LOCAL_NETWORK`; Internet works without it; granted/denied via Settings > Apps > Permissions > Nearby devices |

**Behavior when local-network permission is denied (API 37+):** outbound/inbound LAN requests fail (TCP timeouts; UDP `EPERM`); Internet requests continue to work. Denial must not crash the app. NsdManager operations outside the app process are not affected by the app-compat restriction toggle.

LocalConnect's first-release target SDK is not yet fixed (test matrix covers API 29 minimum and API 36 target; API 37 is forward-compatibility only). The target-SDK decision must be recorded before implementation, because it determines which local-network permission applies to the Wi-Fi/hotspot transport.

## Background operating modes (user-selectable)

| Mode | Behavior |
|------|----------|
| Battery Saver (default) | No continuous discovery. Scan when app opens or user requests nearby devices. Stop unnecessary network activity. Queue messages until next connection. |
| Nearby Availability (later discovery scope) | If later approved, user enables nearby discovery. Controlled discovery intervals. Ongoing notification when required. Reduce scanning when idle. |
| Active Communication | Maintain active session during ongoing transfer or call. Appropriate foreground service. Show user what is running. Release resources immediately when operation ends. |

D-012 approves these three product-level modes, not automatic discovery, Android permission behavior, or a particular background-service implementation. Nearby Availability remains a later/optional scope; first-release manual/QR endpoint exchange and local Wi-Fi/hotspot transport do not imply continuous discovery.

**D-014 clarification required:** The owner-approved direction for stable identifiers in later discovery conflicts with the existing privacy requirement for rotating, expiring discovery identifiers and the prohibition on continuous stable identity advertisements. Do not implement stable discovery IDs or expose identity during passive discovery until this conflict is explicitly resolved and independently reviewed. Discovery remains deferred.

## Background execution tools

- Kotlin Coroutines for normal async work.
- WorkManager for persistent, deferrable tasks and retryable work.
- Foreground services for user-visible ongoing operations that qualify.
- Lifecycle-aware components to stop work no longer needed.

**WorkManager is not a replacement for continuously running real-time messaging connection.**

Foreground services have type, permission, and launch restrictions. Microphone access is subject to while-in-use restrictions; an app cannot freely start a microphone foreground service from background.

## Critical product decision: what LocalConnect promises when app is closed

| App state | Promise |
|-----------|---------|
| App open | User-mediated QR/manual connection setup and communication work where the selected transport and permissions allow |
| App backgrounded | Permitted active operations continue |
| App process stopped | No promise of continuous discovery or immediate message delivery |
| Device rebooted | Restore eligible scheduled work; no always-on connection assumption |
| User force-stops | No background delivery promise until user relaunches |

**Reliable incoming calls and immediate notifications while devices are disconnected may require optional infrastructure** (push notification services or external signaling/relay service).

### Android 17 (API 37) local network permission decision

**First-release scope:** Automatic NSD/mDNS discovery is deferred. Manual QR/endpoint exchange does not by itself establish an exception from local-network access restrictions for the subsequent Wi-Fi/hotspot connection.

**Proposed future design choice (not an Android requirement for target SDK 36):** If LocalConnect targets API 37 or higher, evaluate the **NSD service picker** (system-mediated discovery) for a later automatic-discovery feature. The first-release local Wi-Fi/hotspot transport permission behavior remains open under F-018 and must be verified against the selected target SDK and connection APIs before implementation.

**Rationale:**
- NSD picker lets users select a specific device without granting broad local network access
- More privacy-preserving; aligns with LocalConnect's security-first principle
- Android 17 enforces `ACCESS_LOCAL_NETWORK` for apps targeting API 37+ that need local-network access outside applicable picker exceptions

**Fallback if targeting API 37+:** If the selected local Wi-Fi/hotspot transport requires `ACCESS_LOCAL_NETWORK`, requesting it requires verified platform guidance, an owner-approved product decision and a clear explanation to the user. Permission denial must not crash the app.

**Permission denial handling:**
- If local-network access is denied: the QR/manual exchange may still convey peer details, but a local Wi-Fi/hotspot connection cannot proceed unless access is granted or another approved transport is available.
- If permission is revoked: ongoing discovery stops; existing connections unaffected
- Permission rationale shown before requesting.

### Local connection behavior (first release)
First-release setup uses manual/QR endpoint exchange; automatic discovery is deferred (OD-12). The QR/manual flow conveys peer connection details (transport type, IP address or host, port) out of band. The app then opens a local Wi-Fi/hotspot TCP socket to the peer:
- **Hosting a hotspot:** the app starts a local hotspot (or local-only hotspot where supported) and the peer joins it; both devices use the exchanged endpoint details.
- **Joining a hotspot:** the app connects the device to the peer's hotspot SSID, then opens a TCP socket to the exchanged peer address/port.
- The socket connection requires the applicable local-network permission for the selected target SDK (see matrix above). If local-network access is denied, the socket fails (timeout/EPERM) and the app reports a clear transport-unavailable error to the user; it does not crash and does not fall back to background scanning.
- Bluetooth fallback (BLE/GATT/RFCOMM) is a later-release scope (M-8) and is not part of first-release local-network permission behavior.

- Continuous stable identity advertisements are prohibited.
- Discovery must use rotating, expiring identifiers and may expose only a minimal public profile.
- Identity disclosure, public-key exchange and fingerprint verification occur during invitation or explicit verification, not as part of passive discovery.
- Automatic nearby discovery is deferred from the first release; any later discovery feature requires a user-controlled visibility setting.
- Discovery scans and advertisements are bounded by rate limits, expiry windows and battery-saving intervals.
- Android 17 system-mediated discovery or permission denial must degrade to manual invitation or QR exchange, not broad background scanning.

## Deliverable status

Permission flows, service lifecycles, background behavior, battery targets, and Android version compatibility specified during Milestone 1 (Android core) and refined throughout.
