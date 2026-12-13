# Contributing to LocalConnect

Thank you for your interest in contributing! LocalConnect is an Android-first, serverless peer-to-peer messaging application with strict development standards.

## ⚠️ Critical: Development Gates

**No implementation is authorized until:**
1. **Gate A (M-0 Design Acceptance)** — All findings resolved, independent security review complete
2. **Gate B (M-1 Authorization)** — Explicit written authorization from project owner with scope/exclusions

See [AGENTS.md](AGENTS.md) Rules 1 and 7. Current phase: **M-0 Planning**.

---

## Getting Started

### Prerequisites
- JDK 17 (Temurin 17.0.13+)
- Android SDK (API 37 for compileSdk)
- Gradle 9.8.1 (when project initialized)
- Git

### Environment Setup
```bash
# Clone repository
git clone https://github.com/zahidprinters/LocalConnect.git
cd LocalConnect

# Configure shell environment (each session)
. .kilo/setup-env.ps1

# Verify tools
java -version
gradle --version
adb version
```

---

## Development Standards

### 1. Planning Before Coding (Rule 1)
- Read [AGENTS.md](AGENTS.md) and relevant specifications
- Identify missing information, gaps, ambiguities
- Prepare impact-aware implementation plan
- Obtain explicit authorization before implementation

### 2. Never Damage Existing Functionality (Rule 2)
- Inspect existing implementation before changes
- Identify affected modules and dependencies
- Run regression tests after changes

### 3. Modular Development (Rule 3)
- Keep feature modules independent
- Communicate through documented interfaces
- No direct cross-module database access

### 4. Security First (Rule 4)
- **Never invent cryptographic algorithms**
- Use established protocols (MLS RFC 9420 direction)
- Validate all incoming network data
- Verify device identity before private communication
- Enforce mutual user approval

### 5. No Fake Completion (Rule 5)
- Do not claim tests passed without running them
- Do not claim functionality works without verification
- Report incomplete work honestly

### 6. Documentation (Rule 6)
- Update documentation when behavior changes
- Record architectural decisions (ADRs)
- Maintain module specifications
- Document database migrations

### 7. Human Approval (Rule 7)
Explicit authorization required for:
- Changing approved architecture
- Removing existing functionality
- Breaking database changes
- Major dependencies
- Security protocol changes
- Starting implementation in planning phase

---

## Architecture

### Layers (Clean Architecture)
```
Presentation → Application Services → Peer Networking → Security → Local Persistence → Android Integration
```

### Module Structure (Post M-1)
```
app/              # Main application shell
core/             # Shared: common, models, database, crypto, logging, hooks
services/         # Identity, trust, secure-session, network, discovery, messaging
transport/        # Transport API, Wi-Fi, Bluetooth, Internet P2P
features/         # Splash, onboarding, profile, contacts, messaging, groups, calling, files
```

---

## Technology Stack (Provisional)

| Area | Selection |
|------|-----------|
| Language | Kotlin 2.5.0 |
| UI | Jetpack Compose |
| Build | Gradle 9.8.1 + Kotlin DSL + Version Catalogs |
| DI | Manual initially |
| Database | Room + SQLCipher 4.21.0 Community |
| Crypto | MLS (RFC 9420) |
| Discovery | NSD/mDNS (system picker) |
| Transport | TCP + TLS 1.3 |
| Background | WorkManager + Foreground Services |
| SDK | minSdk 29, targetSdk 36, compileSdk 37 |

---

## Contribution Workflow

### 1. Find or Create Issue
- Check existing issues first
- Use bug report or feature request template
- Reference roadmap milestone

### 2. Discuss Before Implementing
- No code before Gate A + M-1 authorization
- Architecture changes require ADR
- Security changes require review

### 3. Implementation (Post M-1)
- Create feature branch from `main`
- Follow module boundaries
- Write tests (unit + integration)
- Run full validation: `./gradlew lint test detekt ktlintCheck`

### 4. Pull Request
- Use PR template
- All checkboxes must pass
- Link related issue/decision
- Provide testing evidence

### 5. Review & Merge
- Code review by project owner
- All CI checks must pass
- No broken code merged
- Commit message format: `feat(M1): description` or `fix(M1): description`

---

## Code Style

### Kotlin
- Follow [Kotlin Coding Conventions](https://kotlinlang.org/docs/coding-conventions.html)
- Use `ktlint` / `detekt` (to be configured)
- Coroutines + Flow for async

### Commits
```
feat(M1): initialize project skeleton
fix(M3): handle NSD discovery timeout
docs(security): update TLS certificate profile
refactor(core): extract database interface
```

### Branch Naming
```
feat/FEAT-005-identity-manager
fix/BUG-123-discovery-timeout
docs/adr-026-mls-protocol
```

---

## Testing Requirements

### Mandatory
- Unit tests for all new functionality
- Integration tests for module boundaries
- Regression tests for affected areas

### Test Commands
```bash
./gradlew test                    # Unit tests
./gradlew connectedAndroidTest    # Instrumented tests
./gradlew lint                    # Lint
./gradlew detekt                  # Static analysis
./gradlew ktlintCheck             # Style check
```

---

## Security Review Process

For cryptographic, authentication, or key management changes:

1. Document the change in an ADR
2. Request independent security review
3. Reviewer must be qualified (not AI-generated)
4. Record review outcome in decision register
5. Owner approval required before merge

---

## Documentation Updates

When behavior changes, update:
- Relevant specification (architecture/requirements/security)
- Decision register (new decisions or updates)
- Module specifications
- Database migration docs (if applicable)
- Traceability matrix
- AGENTS.md / CLAUDE.md (if agent behavior affected)

---

## Questions?

- Check [AGENTS.md](AGENTS.md) for AI agent rules
- Review [docs/roadmap/11-Development-Roadmap.md](docs/roadmap/11-Development-Roadmap.md) for milestones
- See [docs/decisions/decision-register.md](docs/decisions/decision-register.md) for approved decisions

**Project Owner:** Nadeem Abbas  
**Repository:** https://github.com/zahidprinters/LocalConnect