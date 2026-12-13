# Template: Security review

## 1. Change

- Feature/module:
- Description:
- Date:
- Reviewer:

## 2. Cryptography

- Established library used (not custom): Yes / No
- Selected protocol, cryptographic profile and approval evidence (do not assume algorithms):
- Key-storage provider and key-role assumptions (identify candidate and approval status):
- Keys/credentials exposed or logged: Yes / No

## 3. Network data

- Incoming data validated before processing: Yes / No
- Device identity authenticated: Yes / No
- Mutual connection approval respected: Yes / No

## 4. Findings

- Vulnerabilities found:
- Risk level (Critical / High / Medium / Low):
- Required fixes:

## 5. Decision

- Approved / Rejected / Changes required:
- Human approval (name / date):

## 6. LocalConnect traceability and operational safety

- Master-plan APP ID(s) / delivery FEAT ID(s):
- Roadmap milestone / requirement / decision IDs:
- Current evidence state and required owner/independent approvals:
- Feature toggle cannot bypass identity, trust, permissions, validation or encryption: Yes / No
- Module lifecycle, permission denial, cancellation and disable cleanup reviewed:
- Diagnostics/logging redaction, retention, access and export reviewed:
- Discovery-ID privacy and explicit revocation target/scope reviewed where relevant:
- Exact tests/reproducible evidence; planned vs. executed:
- Gate A / written M-1 authorization reference:
