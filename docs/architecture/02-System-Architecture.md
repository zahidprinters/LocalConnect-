# 02-System-Architecture

LocalConnect — System Architecture

## Architecture style

The owner approved Clean Architecture, modular MVVM and feature-based Gradle modules under D-010 on 10 December 2026. Kotlin is the project language. Jetpack Compose, DI libraries, async libraries and persistence providers remain candidate implementation choices unless separately approved.

The application starts as a minimal shell: splash/startup, safe initialization, module registry, health/diagnostics surfaces and developer-mode controls. No messaging, discovery, calls or file transfer is enabled by default. See [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) for the full feature inventory and staged order. That plan does not authorize implementation.

## Three layers

```
┌─────────────────────────────────────────────────────────────┐
│ Layer C — Independent Features                              │
│  Messaging | Contacts | Groups | Calls | Files              │
│  Profiles | Settings | Onboarding | Nearby                  │
│  Documented interfaces only; no cross-feature DB access     │
├─────────────────────────────────────────────────────────────┤
│ Layer B — Shared Services                                   │
│  Identity | Trust | Network | Secure Sessions               │
│  Messaging Engine | Transfer Engine | Notifications         │
│  Stable contracts; controlled dependencies                  │
├─────────────────────────────────────────────────────────────┤
│ Layer A — Core Platform                                     │
│  App lifecycle | Common models | Database infra             │
│  Crypto infrastructure | DI | Logging                       │
└─────────────────────────────────────────────────────────────┘
```

## Proposed module structure

**Owner direction (OD-15, 8 December 2026):** Use this document's module tree as the source map when reconciling `PROJECT-MAP.md`.

**Status:** Module tree reconciled with `PROJECT-MAP.md`; D-010 architecture style approved on 10 December 2026. F-023 remains open: dependency graph, authenticated-channel boundary, contracts, lifecycle, errors and backpressure still require review and acceptance. Do not create modules before Gate A and separate M-1 authorization.

```
LocalConnect/
├── app/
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

## App shell, feature registry and universal hooks

The app shell must start only after core initialization. Its first vertical slice is splash → configuration/database health check → registry load → minimal shell. An initialization error produces an explicit, redacted diagnostic and a safe error screen; it must not silently fall back to an unencrypted or partially initialized database.

Each optional module registers a descriptor with stable feature/module IDs, default state, dependencies, permissions, lifecycle hooks, health status and associated test IDs. The registry:

- Keeps optional features disabled until their entry gates and tests are accepted.
- Allows enable/disable controls in Developer Mode only for debuggable builds.
- Cannot disable core security, authentication, mutual-approval enforcement, migration safety, redaction or recovery protections.
- Cancels work and closes resources when a module is disabled.
- Does not allow developer toggles to bypass identity verification or trust approval.
- Persists configuration using the approved database/key design; no secrets are stored as feature flags.

Common lifecycle hooks include app/core readiness, feature start/stop, permission grant/denial, network availability/change, trust-state change, database migration, error and shutdown. Hooks are typed, cancellable, bounded and observable through redacted diagnostics.

Developer Mode is disabled in release builds. Diagnostics may report errors, warnings, startup state and module health but must never store message plaintext, passwords, tokens or private keys. Log export is explicit and sanitized.

## Mandatory module rules

1. A feature must not directly modify another feature's database.
2. Features must not depend on each other's UI.
3. All network operations go through shared transport interfaces.
4. All trust decisions go through one Trust/Connection service.
5. All cryptographic operations go through approved security interfaces.
6. Modules must have documented APIs and tests.
7. Database changes must use versioned migrations.
8. Optional modules must not crash the core application when unavailable.
9. Shared services must not become a dumping ground for unrelated feature logic.
10. Developer toggles cannot activate a feature whose security/dependency gate is unresolved.
11. Diagnostics are bounded, redacted and separately retained from message content.

## Architectural improvement: separate delivery from presentation

The messaging screen must not know how Wi-Fi, Bluetooth, retransmission, encryption, or acknowledgements work. It requests an operation from the messaging engine and displays the resulting state. This separation makes it easy to add new transports without rewriting the chat feature.

**Example boundary:**

```
UI Layer (Messaging screen)
    │ requests send(message)
    ▼
Messaging Engine (service)
    │ encrypts, queues, routes via Transport
    ▼
Transport Interface (Wi-Fi / Bluetooth / future)
    │ actual bytes over the air
```

## Data ownership

Each feature owns its data and exposes it only through documented interfaces. Core services (identity, trust, network) are shared but accessed via stable contracts.

## Deliverable status

This document defines the target architecture. Module interfaces and contracts are specified during implementation planning for each milestone.
