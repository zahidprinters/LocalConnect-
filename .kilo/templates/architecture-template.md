# Template: Architecture template

## 1. Overview

- Component name:
- Layer (Core / Shared Services / Independent Features):
- Module affected:
- Related rules (AGENTS.md / rules/):
- Required authorization:

## 2. Design

- Responsibilities:
- Interfaces to add or modify:
- Dependencies (internal / external):
- Database changes (migration plan):

## 3. Module independence

- Does it modify another module's private database? Yes / No
- Does it depend on another feature's UI? Yes / No
- Public API versioned and documented? Yes / No
- Can it be removed/disabled without crashing the app? Yes / No

## 4. Security

- Cryptographic libraries used (established only):
- Private-key storage provider and key-role requirements (unselected candidates):
- Network data validation:
- Device identity authentication:
- Mutual connection approval respected:

## 5. Approval

- Architecture review (name / date):
- Security review (if sensitive):
- Human approval (name / date):
- Implementation start authorized: Yes / No

## 6. LocalConnect traceability and lifecycle

- Master-plan APP ID(s) / delivery FEAT ID(s):
- Roadmap milestone / requirement / decision IDs:
- Current evidence state (proposed / owner-approved / independently reviewed / implemented / tested):
- Gate A accepted and written M-1 authorization recorded? (reference; otherwise planning only):
- Module descriptor, dependencies, hooks, feature gates and failure/cleanup behavior:
- Permission and authenticated-channel/trust boundaries:
- Diagnostic events, redaction, retention and export behavior:
- Exact validation evidence; planned vs. executed:
- Unresolved owner decisions or blockers:
