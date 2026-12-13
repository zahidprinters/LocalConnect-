# Gate A (M-0 Design Acceptance) — Action Plan

**Current Status**: NOT SATISFIED — 15 Class A findings OPEN, 0/7 Gate A work packages with formal evidence

**Date**: 13 December 2026  
**Owner**: Nadeem Abbas

---

## Critical Path Analysis

```
F-001 (Protocol Selection) ──► OD-1 (Owner Decision)
    │
    ├─► Stage A: Independent candidate evaluation (MLS vs Signal vs others)
    │   └─► Commission qualified independent cryptographer
    │
    ├─► OD-1: Owner selects protocol based on Stage A evidence
    │
    └─► Stage B: Independent integration review of selected protocol (OD-20)
            │
            ├─► F-002–F-005: Retire legacy custom construction (OD-2)
            ├─► F-008: Identity vs device key roles (OD-3)
            ├─► F-009: TLS certificate profile (OD-4)
            ├─► F-013: Wire payload semantics (OD-8)
            ├─► F-014: Canonical field encoding (OD-9)
            ├─► F-015: Mutual approval outbox atomicity (OD-10)
            ├─► F-016: Revocation scopes (OD-11)
            ├─► F-021: Message/control ID semantics (OD-13)
            ├─► F-031: Discovery privacy/rotating identifier (OD-17)
            └─► F-023: Architecture contracts (OD-15)
```

---

## Gate A Work Packages — Status & Required Actions

| WP | Description | Status | Blockers | Required Evidence |
|----|-------------|--------|----------|-------------------|
| **A1** | Protocol selection + protocol-specific identity/session/wire | OPEN | F-001, independent reviewer | OD-1, OD-2, OD-8, OD-9, OD-13 + written independent review |
| **A2** | Identity, trust, revocation, key recovery, backup/history, deletion | OPEN | F-008, F-011, F-012, F-015, F-016, F-021 | OD-3, OD-5, OD-6, OD-7, OD-10, OD-11 |
| **A3** | Transport/security boundaries, network privacy, Android target behavior | OPEN | F-009, F-018, F-031 | OD-4, OD-12, OD-17 |
| **A4** | Module architecture/contracts + threat model | OPEN | F-023, F-031 | OD-15 |
| **A5** | Requirements/decisions/traceability/docs reconciliation | OPEN | F-030 | OD-16 |
| **A6** | **Independent cryptography/security specialist review** | OPEN | **Reviewer not commissioned** | Written review report |
| **A7** | Owner reviews all decisions, resolves clarifications, approves M-0 closure | OPEN | OD-14, OD-18, OD-19, OD-21 | Formal M-0 closure approval |

---

## Immediate Actions Required (Priority Order)

### 1. Commission Independent Reviewer (A6) — **CRITICAL PATH START**
- [ ] Identify and engage qualified independent cryptographer/security specialist
- [ ] Independence declaration signed and recorded
- [ ] Reviewer evaluates candidates NEUTRALLY (no pre-selected implementation)
- [ ] Written candidate comparison report delivered
- **Reference**: `docs/roadmap/M0-INDEPENDENT-REVIEW-COMMISSION.md`

### 2. Stage A: Candidate Evaluation (OD-1 prerequisite)
- [ ] Prepare evidence package for each candidate:
  - MLS (RFC 9420) — `mls-rs` / OpenMLS
  - Signal X3DH + Double Ratchet — libsignal (AGPLv3 license issue)
  - Noise Protocol Framework — limited group support
- [ ] Comparison matrix: licensing, Android integration, audit status, maturity, maintenance
- [ ] Reviewer delivers neutral assessment

### 3. Owner Decision OD-1: Protocol Selection
- [ ] Owner reviews Stage A evidence
- [ ] Owner selects protocol with rationale and date
- [ ] Selection recorded in decision register

### 4. Stage B: Integration Review (OD-20)
- [ ] Reviewer examines selected protocol's actual LocalConnect integration
- [ ] Identity, key lifecycle, wire format, application integration
- [ ] Written integration review report

### 5. Resolve Protocol-Dependent Findings (A1, A2)
- [ ] F-002–F-005: Legacy construction retired (OD-2)
- [ ] F-008: Identity/device key roles (OD-3)
- [ ] F-009: TLS certificate profile (OD-4)
- [ ] F-013: Wire payload semantics (OD-8)
- [ ] F-014: Canonical field encoding (OD-9)
- [ ] F-015: Outbox atomicity (OD-10)
- [ ] F-016: Revocation scopes (OD-11)
- [ ] F-021: Message/control IDs (OD-13)
- [ ] F-031: Discovery privacy (OD-17)

### 6. Resolve Independent Decisions (A2, A3, A4)
- [ ] OD-5: F-010 backup/restore (no anti-rollback claim) — owner direction recorded
- [ ] OD-6: F-011 recovery promise — scope approved, mechanism deferred
- [ ] OD-7: F-012 backup/restore design — scope approved, design deferred
- [ ] OD-12: F-018 Android local-network permission — evidence needed
- [ ] OD-15: F-023 architecture contracts — detailed contracts needed

### 7. Documentation Reconciliation (A5)
- [ ] OD-16: F-030 cross-references, traceability, register reconciliation

### 8. Owner Final Review & M-0 Closure (A7)
- [ ] OD-18: All D-001 onward decisions reviewed with evidence/clarifications
- [ ] OD-19: D-021 toolchain decision completed
- [ ] OD-21: **Formal M-0 closure approval** (separate from M-1 authorization)

---

## Current Provisional Technology Baseline (NOT Gate A Evidence)

| Area | Selection | Gate A Status |
|------|-----------|---------------|
| Language | Kotlin 2.5.0 | ✅ D-023 approved |
| UI | Jetpack Compose | ✅ D-024 approved |
| Build | Gradle 9.8.1 + Kotlin DSL | ✅ D-025 approved |
| **Crypto Protocol** | **MLS (RFC 9420) direction** | ⚠️ **D-026 provisional — pending Stage A/B review** |
| Database | Room + SQLCipher 4.21.0 | ✅ D-027 approved (integration pending) |
| DI | Manual initially | ✅ D-028 approved |
| Discovery | NSD/mDNS primary | ✅ D-029 approved |
| Transport | TCP + TLS 1.3 | ✅ D-030 approved |
| Background | WorkManager + FG Services | ✅ D-031 approved |
| SDK | minSdk 29, targetSdk 36, compileSdk 37 | ✅ D-032 approved |

**Key Gap**: D-026 (MLS direction) is **owner preference only** — NOT a Gate A protocol selection. Gate A requires:
1. Independent Stage A evaluation of ALL candidates
2. Owner decision OD-1 based on that evaluation
3. Stage B integration review (OD-20)

---

## What "Gate A Satisfied" Looks Like

### Evidence Checklist (All Must Be Present)
- [ ] **Protocol decision recorded** with rationale and date (OD-1)
- [ ] **Compatibility/licensing evidence** recorded for selected protocol
- [ ] **Qualified independent cryptographic review** completed in writing (A6 + OD-20)
- [ ] **Affected specs reconciled** (identity, session, wire, architecture)
- [ ] **Legacy custom construction** explicitly retired (OD-2)
- [ ] **Identity vs device key roles** approved with exportability/wrapping/recovery (OD-3)
- [ ] **TLS certificate profile** standards-verified (OD-4)
- [ ] **Wire payload semantics** complete, bounded, threat-disclosed (OD-8)
- [ ] **Canonical field encoding** unambiguous (OD-9)
- [ ] **Mutual approval outbox** exactly-once + crash-test plan (OD-10)
- [ ] **Revocation scopes** distinct with local/remote timing (OD-11)
- [ ] **Message/control ID semantics** explicit and consistent (OD-13)
- [ ] **Discovery privacy** rotating identifier reviewed (OD-17)
- [ ] **Architecture contracts** authenticated-channel boundary defined (OD-15)
- [ ] **Cross-references/traceability** reconciled (OD-16)
- [ ] **Android local-network permission** behavior documented (OD-12)
- [ ] **All D-001 onward decisions** individually reviewed (OD-18)
- [ ] **D-021 toolchain** decision completed (OD-19)
- [ ] **Formal M-0 closure approval** recorded (OD-21)

---

## Next Steps for You (Project Owner)

1. **Confirm or adjust this action plan**
2. **Commission independent reviewer** (A6) — this is the blocking first step
3. **Execute Stage A evaluation** with reviewer
4. **Make OD-1 protocol selection** based on Stage A evidence
5. **Execute Stage B integration review** with reviewer
6. **Resolve all OD-2 through OD-17** with evidence
7. **Complete OD-18, OD-19, OD-21**
8. **Record Gate A satisfaction** → then we can discuss **explicit M-1 authorization** (separate gate)

---

## Important Reminders

- **No implementation code** until Gate A + explicit M-1 authorization (AGENTS.md Rule 1, 7)
- **AI review is NOT a substitute** for independent human cryptographic/security review (M-0-CLOSURE-PLAN.md)
- **M-1 authorization is SEPARATE** from Gate A — Gate A satisfaction does not grant M-1
- **Provisional technology selections** (D-023–D-032) are direction only — NOT Gate A evidence

---

## Reference Documents

| Document | Purpose |
|----------|---------|
| `docs/roadmap/M-0-CLOSURE-PLAN.md` | Canonical findings register & Gate A checklist |
| `docs/roadmap/M0-INDEPENDENT-REVIEW-COMMISSION.md` | Independent reviewer commissioning procedure |
| `docs/decisions/decision-register.md` | All D-001 through D-032 with owner approvals |
| `docs/roadmap/F-001-Cryptographic-Protocol-Decision.md` | F-001 detailed analysis & Stage A/B procedure |
| `.kilo/command/status.md` | Current gate status via `/status` command |