# M-0 Independent Cryptographic and Security Review Commission

**Status:** Ready to commission; reviewer and report not yet assigned
**Project owner:** Nadeem Abbas
**Target:** LocalConnect M-0 Gate A evidence
**Implementation authorization:** NOT GRANTED

## Required reviewer qualifications

- Qualified in applied cryptography and secure protocol integration
- Independent of the project owner, contributors and candidate library vendors
- Able to assess Android key storage, protocol integration, wire encoding, transport binding, recovery and revocation
- Able to provide a written report with findings, severity, evidence, disposition and residual risks

## Stage A — Neutral candidate evaluation

Evaluate established protocol candidates without selecting a protocol on behalf of the owner:

- libsignal Signal Protocol implementation
- MLS RFC 9420 implementations
- Other established candidates presented with equal evidence

For every candidate report:

- Protocol properties and limitations
- Exact library and release candidates
- License and distribution obligations
- Android/JDK/NDK/ABI compatibility
- Identity and device-key integration
- Mutual-approval separation
- One-to-one and future-group suitability
- Offline delivery and state recovery implications
- Maintenance and independent audit evidence
- Residual risks and evidence gaps

No candidate is approved until the project owner records OD-1 after Stage A.

## Stage B — Selected integration review

After OD-1 selects an established protocol, review the selected integration across:

- `02-System-Architecture.md`
- `03-Network-and-Transport-Architecture.md`
- `03a-Wire-Protocol.md`
- `04-Identity-Trust-and-Security-Protocol.md`
- `04a-Mutual-Approval-State-Machine.md`
- `09-Database-and-Data-Lifecycle.md`
- `12-Threat-Model-and-Security-Review.md`
- `M-0-CLOSURE-PLAN.md`

The Stage B report must cover:

- Exact protocol and library pin
- Identity, device and prekey roles
- Canonical transcripts and wire encoding
- Session establishment and replay handling
- Forward secrecy and post-compromise security claims
- Counter and state exhaustion
- Crash recovery and atomic approval outbox behavior
- Key rotation, compromise and destruction
- Recovery and backup scope
- Certificate and transport authentication
- Residual cleartext metadata
- Malformed-input and resource bounds
- Offline revocation behavior
- Independence, conflicts and scope

## Required evidence

- Reviewer identity and qualification
- Independence/conflict declaration
- Stage A report
- Project-owner OD-1 decision with rationale and date
- Exact selected library name and pinned version
- License and compatibility evidence
- Stage B report
- Finding/disposition table
- Risk acceptance, if any, by named project owner
- Updated normative specifications
- Updated canonical findings register

## Acceptance

This commission is not evidence of review. Gate A remains OPEN until Stage A/B reports and all applicable findings are recorded, and the project owner formally approves M-0 closure.
