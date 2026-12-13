# Security Policy

## Supported Versions

LocalConnect is currently in **M-0 Planning Phase** — no released versions exist yet. Security policy will be established upon first release.

## Reporting a Vulnerability

**Do not report security vulnerabilities via public GitHub issues.**

Instead, email: **security@localconnect.app**

Include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Any suggested mitigations

We will acknowledge receipt within 48 hours and provide a timeline for assessment.

## Security Principles (Enforced by Project Rules)

1. **No Custom Cryptography** — Only established, reviewed protocols (MLS RFC 9420 direction)
2. **No Secret Exposure** — Private keys, credentials, tokens never logged or committed
3. **Input Validation** — All network data validated and bounded before processing
4. **Peer Authentication** — Device identity verified before private communication
5. **Mutual Approval** — No trusted connection without explicit user consent
4. **Independent Review** — Security-sensitive changes require qualified human review

## Scope

Security policy covers:
- Cryptographic protocol implementation
- Key generation, storage, and lifecycle
- Network protocol and transport security
- Authentication and authorization
- Data protection at rest and in transit
- Background execution and privilege handling

## Disclosure Timeline

Upon verified vulnerability:
1. **Day 0-7**: Assessment and fix development
2. **Day 7-14**: Testing and validation
3. **Day 14+**: Coordinated disclosure with fix release

## Contact

**Security Team:** security@localconnect.app  
**Project Owner:** Nadeem Abbas