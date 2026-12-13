# Rule: Planning before coding

Never code before requirements and architecture are approved and the human project owner has explicitly authorized the implementation milestone.

## Authority order

1. `AGENTS.md` is the top-level instruction source for AI agents.
2. `M-0-CLOSURE-PLAN.md` is the canonical active M-0 findings and gate register.
3. Current numbered specifications (00–12), supplements, decision/dependency/traceability registers and `PROJECT-OVERVIEW.md` define current project requirements, subject to the owner-approved decision register.
4. `LocalConnect – Master Project Plan.md` is a legacy draft retained for historical context only. It is not authoritative where it conflicts with current documents.
5. `CLAUDE.md`, `.cursorrules` and Copilot instructions are compatibility entry points and must not override AGENTS.md.

## Requirements

1. Read AGENTS.md and the current project overview first.
2. Read the canonical M-0 plan and all source specifications relevant to the task.
3. Identify missing information, gaps, ambiguities, and conflicting requirements.
4. Prepare an impact-aware implementation plan covering scope, affected modules, interfaces, tests, security and documentation.
5. Obtain explicit authorization before implementation.
6. Preserve existing behavior and never mark unexecuted tests as passed.

## Milestone gates

- Gate A: M-0 design acceptance, supported by documented decisions and review evidence.
- M-1 authorization: a separate explicit owner approval with date, scope and exclusions.
- A successful documentation remediation, branch merge, or Gate A acceptance does not itself authorize M-1.

## Enforcement

An AI agent must not write production code, create Gradle modules/build files, or generate implementation artifacts until Gate A is accepted and the human project owner has explicitly authorized M-1. Tests requiring application code are planned before implementation and executed in the applicable implementation milestone; they must not be falsely reported as already executed.

## Third-party tool integration rules

The project may register external research and engineering tools (for example Awesome Reverse Engineered for implementation research, or 100x Engineer for structured verification) as planning aids only. These rules apply to every third-party tool:

1. **Not a dependency.** A registered tool is not a LocalConnect application dependency, is not installed in the Gradle/Android project, and is not imported into application source code.
2. **Cannot authorize anything.** No tool can authorize M-0 closure, Gate A acceptance, Gate B (M-1 authorization), or any implementation milestone. Tool output is planning evidence only, never proof of protocol correctness, security, or test execution.
3. **No automatic adoption.** No tool repository, skill, MCP server, library, or configuration is installed, adopted, or pinned without explicit owner review and documentation in the dependency register.
4. **Review before use.** Every tool must receive license, maintenance, security, compatibility, and resource-usage review before it is used on LocalConnect work. Unknowns are recorded, not guessed.
5. **Secondary evidence.** Tool reports (for example a 100x verification report) are additional evidence; they do not replace independent cryptographic review, security audits, or owner authorization.
6. **M-0 boundary unchanged.** Tool evaluation and pilot work may be planned and documented during M-0, but no tool-driven implementation, Gradle setup, or dependency adoption occurs before Gate A and explicit M-1 authorization.

## Evidence and Authorization Cross-Reference

- Follow AGENTS.md and M-0-CLOSURE-PLAN.md for current authority and gate status.
- Separate proposed behavior, owner preference, owner approval, independent review and executed verification.
- Never use AI output or tool research as a substitute for human owner approval or qualified independent review.

## LocalConnect feature-plan alignment
Use [LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md](../LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md) as the capability inventory, [11-Development-Roadmap.md](../11-Development-Roadmap.md) as the authoritative sequence, and [AGENTS.md](../AGENTS.md) for authorization. Feature plans and tool output do not approve decisions or authorize implementation; distinguish owner approval, independent review, implementation, and executed test evidence.