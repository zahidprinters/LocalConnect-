# LocalConnect AI Development Standards

This file defines the persistent instructions AI coding agents must follow when working on LocalConnect (and any shared-standards project). It is the common foundation. Read this file before writing any code.

## Project context

LocalConnect is an Android peer-to-peer communication application. It has no mandatory central messaging server, uses direct device-to-device communication wherever possible, requires mutual user approval before trusted connections, and uses end-to-end encryption.

Current status: **Planning and architecture. Coding is NOT yet authorized.**

## Core project documentation

- `00-Project-Charter-and-Decisions.md` — project charter + decision register (authoritative for decisions)
- `01-Requirements-and-Product-Specification.md` — authoritative requirements specification
- `02-System-Architecture.md` — authoritative system architecture
- `11-Development-Roadmap.md` — authoritative roadmap with gated milestones
- `LOCALCONNECT-MASTER-FEATURE-IMPLEMENTATION-PLAN.md` — product feature inventory, shell, hooks, diagnostics and proposed implementation sequence

**Document hierarchy (when documents conflict):**
1. AGENTS.md rules (governing rules for AI agents)
2. Architecture package documents 00–12 (refined, current decisions)

The feature plan does not override the decision register or roadmap and does not authorize implementation. D-014 stable discovery-ID direction and D-015 “single revocation action” require further scope/privacy clarification before implementation.

## Rule 1 — Planning before coding

Never code before requirements and architecture are approved.

1. Read the project documentation first.
2. Understand the requirements.
3. Identify missing information.
4. Prepare an implementation plan.
5. Do not begin implementation before authorization.

## Rule 2 — Never damage existing functionality

Before modifying anything:

1. Inspect the existing implementation.
2. Identify affected modules and dependencies.
3. Preserve existing working behavior.
4. Run regression tests after changes.

## Rule 3 — Modular development

1. Keep feature modules independent.
2. Avoid unnecessary dependencies between modules.
3. Use documented interfaces.
4. Do not modify unrelated modules.
5. Support future expansion.

## Rule 4 — Security first

1. Never invent cryptographic algorithms.
2. Never expose credentials or private keys.
3. Validate incoming network data.
4. Verify device identity.
5. Respect mutual connection approval.
6. Perform security reviews for sensitive changes.

## Rule 5 — No fake completion

1. Do not claim tests passed without running them.
2. Do not claim functionality works without verification.
3. Report incomplete work honestly.
4. Record known limitations.
5. Never report M-0 closed or tests passed without reproducible evidence.

## Rule 6 — Documentation

1. Update documentation when behavior changes.
2. Record architectural decisions.
3. Maintain module specifications.
4. Document database migrations.
5. Maintain a change history.

## Rule 7 — Human approval

Require explicit authorization before:

1. Changing approved architecture.
2. Removing existing functionality.
3. Making breaking database changes.
4. Introducing major dependencies.
5. Changing security protocols.
6. Starting implementation while the project is in planning.

## Compatibility files

- `.github/copilot-instructions.md` — GitHub Copilot compatible instructions (same rules as this file).
- `rules/` — detailed rule documents.
- `skills/` — reusable agent skills (SKILL.md format).
- `templates/` — repeatable task templates.

## Shared standards repository

A separate shared AI Development Standards repository may be maintained alongside LocalConnect. These project rules inherit from it; where this file conflicts, this file governs for LocalConnect.
