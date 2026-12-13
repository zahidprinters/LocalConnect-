# LocalConnect

**Android-first, serverless peer-to-peer messaging application for local networks.**

No central server. No mandatory internet. Direct device-to-device communication with mutual user approval and end-to-end encryption.

---

## Project Status

| Phase | Status |
|-------|--------|
| **Current** | M-0: Planning & Architecture |
| **Gate A (Design Acceptance)** | ❌ Not Satisfied |
| **Gate B (M-1 Authorization)** | ❌ Not Granted |
| **Implementation** | ❌ Not Authorized |

**Coding is NOT authorized until Gate A + explicit M-1 authorization.** See [AGENTS.md](AGENTS.md) and [M-0 Closure Plan](docs/roadmap/M-0-CLOSURE-PLAN.md).

---

## Key Principles

- **Serverless by design** — No mandatory central messaging server
- **Local-first** — Works entirely offline on LAN/Wi-Fi/hotspot
- **Mutual approval** — No trusted connection without explicit user consent
- **End-to-end encryption** — Established, reviewed protocols only (no custom crypto)
- **Privacy-preserving** — Minimal discovery data; identity disclosed only during explicit pairing

---

## Technology Baseline (Provisional — Owner Approved 13 Dec 2026)

| Area | Selection |
|------|-----------|
| Language | Kotlin 2.5.0 |
| UI Framework | Jetpack Compose |
| Build System | Gradle 9.8.1 + Kotlin DSL + Version Catalogs |
| Cryptography | MLS (RFC 9420) direction; library pending spike |
| Database | Room 2.6.1/3.x + SQLCipher 4.21.0 Community |
| Dependency Injection | Manual initially (Hilt deferred) |
| Network Discovery | NSD/mDNS primary (system picker) |
| Transport | TCP + TLS 1.3 only (QUIC deferred) |
| Background Execution | WorkManager + Foreground Services |
| SDK Versions | minSdk 29, targetSdk 36, compileSdk 37 |

**All selections are PROVISIONAL** — pending ADR formalization, integration verification, and independent security review.

---

## Documentation

| Document | Location |
|----------|----------|
| Project Charter & Decisions | [docs/architecture/00-Project-Charter-and-Decisions.md](docs/architecture/00-Project-Charter-and-Decisions.md) |
| Requirements & Product Specification | [docs/requirements/01-Requirements-and-Product-Specification.md](docs/requirements/01-Requirements-and-Product-Specification.md) |
| System Architecture | [docs/architecture/02-System-Architecture.md](docs/architecture/02-System-Architecture.md) |
| Network & Transport Architecture | [docs/architecture/03-Network-and-Transport-Architecture.md](docs/architecture/03-Network-and-Transport-Architecture.md) |
| Wire Protocol | [docs/architecture/03a-Wire-Protocol.md](docs/architecture/03a-Wire-Protocol.md) |
| Identity, Trust & Security Protocol | [docs/security/04-Identity-Trust-and-Security-Protocol.md](docs/security/04-Identity-Trust-and-Security-Protocol.md) |
| Mutual Approval State Machine | [docs/security/04a-Mutual-Approval-State-Machine.md](docs/security/04a-Mutual-Approval-State-Machine.md) |
| Development Roadmap | [docs/roadmap/11-Development-Roadmap.md](docs/roadmap/11-Development-Roadmap.md) |
| Decision Register | [docs/decisions/decision-register.md](docs/decisions/decision-register.md) |
| Dependency Register | [docs/decisions/dependency-register.md](docs/decisions/dependency-register.md) |
| Feature Register | [docs/decisions/FEATURE-REGISTER.md](docs/decisions/FEATURE-REGISTER.md) |
| M-0 Closure Plan | [docs/roadmap/M-0-CLOSURE-PLAN.md](docs/roadmap/M-0-CLOSURE-PLAN.md) |
| Threat Model & Security Review | [docs/security/12-Threat-Model-and-Security-Review.md](docs/security/12-Threat-Model-and-Security-Review.md) |
| Cryptographic Protocol Decision (F-001) | [docs/security/F-001-Cryptographic-Protocol-Decision.md](docs/security/F-001-Cryptographic-Protocol-Decision.md) |

---

## Development Environment

### Prerequisites
- **JDK 17** (Temurin 17.0.13+) — Required for Kotlin 2.5.0
- **Android SDK** — API 34 (compileSdk 37 requires Android 17 SDK)
- **Gradle 9.8.1** — Compatible with Kotlin 2.5.0 + AGP 9.4.1
- **Android Studio** or **VS Code** with Android extensions

### Quick Setup (PowerShell)
```powershell
# Configure environment (run in each shell)
. .kilo/setup-env.ps1

# Verify tools
java -version
gradle --version
adb version
```

### Kilo Commands
```bash
/check      # Run validation checks
/status     # Show gate status and next steps
/init-project  # Initialize Android skeleton (requires M-1 auth)
```

---

## Project Structure

```
LocalConnect/
├── .github/                    # GitHub configuration
│   ├── workflows/              # CI/CD pipelines
│   ├── ISSUE_TEMPLATE/         # Issue templates
│   └── PULL_REQUEST_TEMPLATE/  # PR template
├── .kilo/                      # Kilo AI configuration
│   ├── agent/                  # Specialist agents
│   ├── command/                # Custom commands
│   ├── decisions/              # Architecture Decision Records
│   ├── github/                 # GitHub integration files
│   ├── rules/                  # Project rules
│   ├── skill/                  # Reusable skills
│   ├── templates/              # Document templates
│   ├── setup-env.ps1           # Environment setup script
│   ├── run-script.ps1          # Agent Manager run script
│   └── tools.json              # Tool paths & project context
├── docs/                       # All documentation
│   ├── architecture/           # Architecture specifications
│   ├── requirements/           # Requirements & product specs
│   ├── security/               # Security & threat model
│   ├── roadmap/                # Roadmap & milestones
│   └── decisions/              # Decision & feature registers
├── scripts/                    # Utility scripts
├── temp/                       # Project-local temp (gitignored)
├── .gradle/                    # Project-local Gradle cache (gitignored)
├── AGENTS.md                   # AI agent instructions
├── CLAUDE.md                   # Claude-specific instructions
├── kilo.json                   # Kilo project configuration
├── LICENSE                     # License file
└── README.md                   # This file
```

---

## Roadmap Overview

| Milestone | Focus |
|-----------|-------|
| **M-0** | Planning, architecture, decisions, independent review |
| **M-1** | Android project foundation, build system, core modules |
| **M-2** | Device identity, local profile, QR code generation |
| **M-3** | Peer discovery (NSD/mDNS), contact pairing |
| **M-4** | Direct private messaging, offline queue |
| **M-5** | Group messaging |
| **M-6** | File sharing |
| **M-7** | One-to-one voice/video |
| **M-8** | Group voice/video |
| **M-9** | Security hardening, reliability, testing |

See [docs/roadmap/11-Development-Roadmap.md](docs/roadmap/11-Development-Roadmap.md) for detailed milestones.

---

## First Release Scope

- ✅ Identity creation + QR code generation
- ✅ Manual/QR endpoint exchange
- ✅ Local Wi-Fi/hotspot communication
- ✅ Mutual approval (invite → accept/reject → trusted connection)
- ✅ Encrypted messaging (online + offline queue)
- ✅ Local persistence

**Deferred:** Automatic discovery, Bluetooth, file sharing, calls, groups, internet P2P, backup/restore mechanism

---

## Contributing

This project follows strict development standards:

1. **No implementation before Gate A + M-1 authorization** (AGENTS.md Rule 1, 7)
2. **All decisions documented** with context, alternatives, rationale
3. **Security-first** — No custom crypto; established protocols only
4. **Modular architecture** — Clean Architecture + feature modules
5. **Test-driven** — No fake completion; all tests must pass reproducibly

See [CONTRIBUTING.md](.github/CONTRIBUTING.md) (to be created) and [AGENTS.md](AGENTS.md).

---

## License

[Apache License 2.0](LICENSE) — See LICENSE file for details.

---

## Security

For security issues, see [SECURITY.md](.github/SECURITY.md) (to be created) or email security@localconnect.app.

---

## Contact

**Project Owner:** Nadeem Abbas  
**Repository:** https://github.com/zahidprinters/LocalConnect