# LocalConnect — Master Feature and Implementation Plan

**Status:** Planning and architecture only. This document does not close M-0, approve dependencies, or authorize implementation.
**Project owner:** Nadeem Abbas
**Platform:** Android
**Language:** Kotlin
**Coding status:** NOT AUTHORIZED until Gate A and a separate M-1 authorization are recorded.

## 1. Purpose

This is the simple master plan for a modular LocalConnect application. The first implementation is a running application shell, not a feature-complete messenger.

The first shell must contain:

- Splash screen
- Empty app/navigation shell
- Core database
- Safe logging and diagnostics
- Developer/Debug Mode
- Feature registry and feature enable/disable controls
- Universal feature hooks
- Module health and network state screens
- No user-facing messaging, calling, discovery or file feature enabled by default

## 2. Feature inventory

| Feature ID | Feature | First status | Default | Module |
|---|---|---|---|---|
| APP-001 | Splash/startup screen | Skeleton | Enabled | app/splash |
| APP-002 | App shell/navigation | Skeleton | Enabled | app |
| APP-003 | Developer/Debug Mode | Skeleton | Disabled for release | features/developer |
| APP-004 | Feature enable/disable registry | Skeleton | Enabled | core/features |
| APP-005 | Universal module hooks | Skeleton | Enabled | core/hooks |
| APP-006 | Diagnostics, logs and error database | Skeleton | Enabled | core/logging |
| APP-007 | Network capability monitor | Skeleton | Enabled internally | services/network |
| APP-008 | Wi-Fi/LAN transport | M-3 pilot | Disabled | transport/wifi |
| APP-009 | Mobile hotspot transport | M-3 user-mediated route | Disabled | transport/wifi |
| APP-010 | Mobile-data/internet transport | Later | Disabled | transport/internet-p2p |
| APP-011 | Bluetooth transport | Later | Disabled | transport/bluetooth |
| APP-012 | Identity/profile module | M-2 | Disabled | services/identity |
| APP-013 | Local username/profile | Later | Disabled | features/profile |
| APP-014 | Cryptographic LocalConnect ID | M-2 | Disabled | services/identity |
| APP-015 | QR/manual endpoint exchange and explicit identity verification | M-3 | Disabled | features/nearby |
| APP-016 | Automatic discovery | Later | Disabled | services/discovery |
| APP-017 | User search/nearby list | Later | Disabled | features/contacts |
| APP-018 | Connection invitation | M-4 | Disabled | services/trust |
| APP-019 | Mutual approval UI | M-4 | Disabled | features/contacts |
| APP-020 | Local block | M-4 | Disabled | services/trust |
| APP-021 | Explicitly scoped relationship/device/identity revocation (one user action, typed target — pending owner clarification per D-015 clarification status: Open) | M-4 | Disabled | services/trust |
| APP-022 | One-to-one text messaging | M-5 | Disabled | features/messaging |
| APP-023 | Offline outgoing queue | M-6 | Disabled | services/messaging-engine |
| APP-024 | Delivery states | M-5 | Disabled | features/messaging |
| APP-025 | Replies/reactions | Later | Disabled | features/messaging |
| APP-026 | Pin/unpin message | Later | Disabled | features/messaging |
| APP-027 | Edit/delete message | Later | Disabled | features/messaging |
| APP-028 | Emojis | Later | Disabled | features/messaging |
| APP-029 | Voice messages | Later | Disabled | features/messaging |
| APP-030 | Conversation search | Later | Disabled | features/messaging |
| APP-031 | Message forwarding | Later | Disabled | features/messaging |
| APP-032 | File sharing | M-7 | Disabled | services/transfer-engine |
| APP-033 | Photo/video sharing | M-7 | Disabled | features/file-sharing |
| APP-034 | Document sharing | M-7 | Disabled | features/file-sharing |
| APP-035 | Location sharing | Later | Disabled | features/file-sharing |
| APP-036 | One-to-one voice call | M-9 | Disabled | features/calling |
| APP-037 | One-to-one video call | M-9, after voice | Disabled | features/calling |
| APP-038 | Group text chat | M-10 | Disabled | features/groups |
| APP-039 | Group voice chat | Later | Disabled | features/groups |
| APP-040 | Group video chat | Later | Disabled | features/groups |
| APP-041 | Call history | Later | Disabled | features/calling |
| APP-042 | User reporting/export | Later | Disabled | features/settings |
| APP-043 | Backup/restore | First-release scope under consideration; implementation gated by R-22 mechanism, independent recovery review and explicit milestone authorization | Disabled | core/database |
| APP-044 | Multiple-device identity | Later | Disabled | services/identity |

## 3. App skeleton and screen order

### Startup sequence

1. Native splash
2. Core configuration load
3. Database open or fail-safe error screen
4. Developer mode configuration load
5. Feature registry load
6. Security and permission capability report
7. Main shell

The splash module must fail safely:

- No network discovery
- No private data request
- No identity or key export
- No feature starts before core initialization
- A startup error is stored locally and shown once on a diagnostics screen

### Initial screens

- Splash
- Main shell
- Developer/Debug Mode
- Module Health
- Network Diagnostics
- Database/Storage Diagnostics
- Feature Toggles
- Startup/Crash/Warning Log

## 4. Connectivity options

| Transport | First role | Android implementation direction | Status |
|---|---|---|---|
| Wi-Fi/LAN | Direct TCP/UDP transport after endpoint exchange | Native sockets plus NetworkCallback | Candidate for M-3 |
| Mobile hotspot | Host/join route using user-visible setup | Native Android Wi-Fi/Hotspot APIs | Candidate for M-3 |
| Wi-Fi Direct | Optional local peer transport | Android Wi-Fi P2P API | Later candidate |
| Wi-Fi Aware | Optional discovery/transport | Android Wi-Fi Aware API | Later candidate |
| Bluetooth Classic | Reliable byte streams | BluetoothSocket/RFCOMM | Later M-8 |
| BLE | Small control/data only | GATT/notifications | Later M-8 |
| Mobile data/internet | Optional internet P2P, relay or rendezvous | Native sockets/QUIC/HTTP only after architecture approval | Later M-13 |
| Nearby Connections | Candidate discovery/transport abstraction | Google Play services | Requires privacy, license, analytics and dependency review |
| QR/manual endpoint | First-release setup fallback | Android camera/URI or manual text entry | M-3 candidate |

Transport rules:

- A transport adapter provides bytes and lifecycle only.
- The Network Manager owns routing and switching.
- Application features never open sockets or Bluetooth APIs directly.
- Private application data is never sent before authentication and mutual approval.
- Mobile data is never required for local Wi-Fi/hotspot operation.
- Automatic discovery and stable discovery IDs remain disabled until D-014's conflict with rotating-ID privacy controls is resolved and independently reviewed.
- Revocation must retain explicit typed target/scope; D-015's “single action” is not permission for an untyped operation or implicit target.

## 5. Universal feature hook system

Every module must register a feature descriptor:

| Field | Meaning |
|---|---|
| `featureId` | Stable unique identifier |
| `moduleId` | Owning Gradle module |
| `defaultEnabled` | Default production state |
| `debugEnabled` | Developer Mode state |
| `requires` | Dependencies and enabled modules |
| `permissions` | Point-of-use Android permissions |
| `lifecycle` | Start, stop, pause, resume |
| `healthCheck` | Module readiness and failure state |
| `diagnostics` | Redacted diagnostic event types |
| `testCaseIds` | Required unit/integration/device tests |

Universal lifecycle hooks:

- `onAppStart`
- `onCoreReady`
- `onFeatureEnabled`
- `onFeatureDisabled`
- `onFeatureError`
- `onPermissionGranted`
- `onPermissionDenied`
- `onNetworkAvailable`
- `onNetworkLost`
- `onNetworkChanged`
- `onProcessResume`
- `onProcessPause`
- `onProcessStop`
- `onUserTrustChanged`
- `onDatabaseMigrated`
- `onProcessCrashOrRestart (durable startup recovery only; Android does not guarantee crash callbacks — model as previous-exit diagnostics)`
- `onShutdown`

The feature hook system must:

- Start only enabled modules
- Cancel async work on disable or process stop
- Stop cleanly without crashing dependent modules
- Emit typed errors and redacted diagnostic events
- Prevent disabled modules from exposing public APIs or UI routes
- Persist feature state locally
- Lock security-sensitive features to approved dependencies
- Treat absent, invalid or incompatible feature configuration as a visible error; never assume a security-sensitive feature is enabled or disabled based on a silent fallback

## 6. Developer/Debug Mode

Developer Mode must be disabled for normal release builds.

| Developer capability | Purpose |
|---|---|
| Feature toggles | Enable/disable each module at runtime |
| Transport lab | Test Wi-Fi, LAN, hotspot, Bluetooth and internet adapters |
| Two-device test mode | Coordinate tests across two known devices |
| Network diagnostics | Permission, route, IP, socket, latency and packet-status diagnostics |
| Database inspector | Read non-sensitive schema and counts; never expose private keys or plaintext secrets |
| Message lifecycle simulator | Test queued/transmitted/delivered/read states |
| Trust simulator | Test invitation, acceptance, block and revocation transitions |
| Crash/restart injector | Test process stop and transaction boundaries |
| Permission state | Show actual grant/denial state and rationale |
| Log level | Error/warning/info/debug/trace |
| Log export | User-approved, sanitized export only |
| Redaction | Never export private keys, passwords, message plaintext or tokens |
| Test fixture seed | Add deterministic local test data only in Debug builds |
| Reset app state | Explicit confirmation; preserve or remove database according to the migration policy |

Reset is available only in a debuggable build, requires explicit confirmation, and may not destroy production user data. The final reset/migration behavior requires owner-approved policy.

## 7. Database scope

Owner direction: SQLite with whole-database encryption is approved in principle (D-016). The provider/edition/version, key hierarchy, ABI, migration behavior and recovery contract remain unselected; SQLCipher for Android is a candidate only, not an adopted dependency or implementation approval.

Planning entities:

- `AppConfig`
- `FeatureFlag`
- `FeatureHealth`
- `DiagnosticEvent`
- `WarningRecord`
- `ErrorRecord`
- `CrashRecord`
- `StartupRecord`
- `IdentityProfile`
- `IdentityCredentialMetadata`
- `DeviceCredentialMetadata`
- `PeerIdentity`
- `ConnectionInvitation`
- `TrustRelationship`
- `RevocationRecord`
- `Conversation`
- `Message`
- `MessageDeliveryEvent`
- `OutgoingQueueItem`
- `AcknowledgementRecord`
- `Attachment`
- `Transfer`
- `TransferChunk`
- `CallSession`
- `CallParticipant`
- `CallEvent`
- `Group`
- `GroupMember`
- `GroupEvent`
- `LocationShare`
- `BackupMetadata`
- `MigrationRecord`
- `TestFixtureRecord`

Database rules:

- One module owns each entity family.
- Features do not access another feature's private tables.
- Use versioned migrations.
- Use transactions for invitation/outbox and message/session updates.
- Store ciphertext/protocol state only under the approved protocol/key lifecycle.
- Store logs with size limits, rotation and redaction.
- Define and test retention, deletion, storage bounds and crash-loop behavior before implementation.
- Do not store private keys or recovery passwords in ordinary log tables.
- Record no plaintext secret or user message in diagnostics.
- Retention and deletion behavior is separate for local, remote and backup copies.

## 8. Messaging and media behavior

Text:

- Queued
- Transmitted
- Delivered
- Read

Internal persistence state `Created` is internal only and must not become a fifth user-visible state.

Media and calls:

- Calls require mutual acceptance and an authenticated session.
- File transfers require explicit acceptance.
- Received files are quarantined until size/type integrity checks complete.
- Location sharing requires point-of-use permission and explicit user action.
- Voice/video calls require point-of-use microphone/camera permissions.
- Group text/group media uses an independently reviewed established group protocol.
- No call or media feature can bypass the trust gate.

## 9. Implementation order

| Phase | Deliverable | Entry condition | Exit test |
|---|---|---|---|
| 0 | Finish M-0 and Gate A evidence | Independent review and owner closure | Written evidence and owner closure record |
| 1 | Android foundation, minimal shell, registry, hooks, diagnostics and database migration base | Separate M-1 authorization | Reproducible build; startup/failure/migration tests |
| 2 | Identity/profile foundation | Approved M-2 design, protocol/key decisions and M-1 base | Local identity, QR/manual exchange, key invalidation tests |
| 3 | Wi-Fi/LAN and user-mediated hotspot pilot | Approved M-3 scope | Permission denial, host/join, timeout, reconnect and malformed-input tests |
| 4 | Mutual approval/trust | M-2 identity and M-3 authenticated transport | Invitation, accept/reject, block and typed revocation tests |
| 5 | One-to-one text messaging | M-4 trust accepted; F-001 integration approved | Encrypted two-device send/receive, persistence and crash tests |
| 6 | Offline queue and acknowledgements | M-5 messaging accepted | Reconnect, duplicate, lost acknowledgement and restart tests |
| 7 | File/photo/document sharing | M-6 accepted and transfer limits approved | Resume, integrity, consent, cancellation and cleanup tests |
| 8 | Bluetooth fallback | Approved scope and permission design | Real-device fragmentation, MTU and reconnect tests |
| 9 | Voice then video calling | M-8 trust/transport stable; media contracts approved | Permission, signaling, timeout, switching and quality tests |
| 10 | Group text, then group voice/video | Independently reviewed group protocol and M-9 media | Membership, removal, replay and history-policy tests |
| 11 | Hardening and diagnostics | M-10 feature milestones accepted | Security, performance, battery, privacy and logging tests |
| 12 | Release acceptance | M-11 accepted | Signed release evidence and owner approval |
| 13 | Internet P2P/mobile-data route | Separate architecture and NAT policy | Two-network, relay fallback and privacy tests |
| Later, separately authorized | Backup/restore feature work | Approved R-22 design, independent recovery review and explicit scope authorization | Identity/history, wrong key, interruption and restore tests |

## 10. Module dependency order

The allowed dependency direction is:

```text
features/* -> services/* -> core/* -> Android platform APIs
transport/* -> services/network -> core/*
```

Skeleton modules:

```text
app/
core/
  common/
  models/
  database/
  crypto/
  logging/
  testing/
  feature-registry/
  hooks/
services/
  identity/
  trust/
  secure-session/
  network/
  discovery/
  messaging-engine/
  transfer-engine/
  notification/
transport/
  transport-api/
  wifi/
  bluetooth/
  internet-p2p/
features/
  splash/
  developer/
  onboarding/
  profile/
  contacts/
  nearby/
  messaging/
  groups/
  calling/
  file-sharing/
  settings/
```

## 11. External technology candidates

These are planning references only. They are not selected or adopted. Internal agent/reference material is not copied into LocalConnect; evaluate upstream project and license directly.

| Candidate | Use | Primary source | Review required |
|---|---|---|---|
| libsignal | Established Signal protocol implementation | https://github.com/signalapp/libsignal | License, Android artifact, pinned release, CVE/audit and integration |
| MLS RFC 9420 | Group security standard | https://www.rfc-editor.org/rfc/rfc9420 | Library maturity, Android/ABI support and independent integration review |
| SQLCipher for Android | Whole-database encryption candidate | https://www.zetetic.net/sqlcipher/sqlcipher-for-android/ | Exact edition/release, license, ABI, key lifecycle and CVE |
| Android Wi-Fi and Network APIs | LAN/hotspot/permission/native sockets | https://developer.android.com/develop/connectivity/wifi/wifi-permissions | Target-SDK and real-device matrix |
| Android Wi-Fi scan APIs | Local network capability | https://developer.android.com/develop/connectivity/wifi/wifi-scan | API 29–37 and throttling behavior |
| Google Nearby Connections | Fully-offline discovery/payload candidate | https://developers.google.com/nearby/connections/overview | Play dependency, analytics, license, stability and identity binding |
| AndroidX/Compose | UI candidate | https://developer.android.com/compose | UI selection and toolchain compatibility |
| OWASP MASTG | Mobile security test baseline | https://github.com/OWASP/mastg | Map applicable tests to LocalConnect acceptance |
| OSV-Scanner | Dependency vulnerability analysis | https://github.com/google/osv-scanner | Installation only after M-1 authorization |
| Detekt/KtLint/Semgrep | Static analysis candidates | Project dependency register | Toolchain compatibility and ownership |

## 12. Feature acceptance rules

A feature is not complete until:

- It is listed in this plan and `FEATURE-REGISTER.md`
- It has no prohibited dependency
- Its feature descriptor is registered
- It is disabled by default unless explicitly approved
- Unit, integration and real-device tests are reproducible
- Permission denial and denial-to-degraded-mode are tested
- Logs contain no private key, password or plaintext secret
- Mutually approved trust state is enforced
- Database writes are atomic where required
- Cleanup and disable behavior do not crash dependent modules
- Documentation and traceability are updated

## 13. Stop conditions

Implementation must stop if:

- Gate A or M-1 authorization is missing
- A module bypasses mutual approval
- A custom cryptographic protocol is needed
- A private key or credential is logged
- A dependency is adopted without audit and approval
- A feature can send private data before authentication
- A disabled feature remains active or crashes the app
- A test is reported passed without a reproducible result
- The worktree contains unrelated or unapproved changes

