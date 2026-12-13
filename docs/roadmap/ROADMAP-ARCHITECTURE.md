# LocalConnect — Roadmap & Architecture

Complete phase roadmap and architecture summary. Reference this to know what is done, what is next, and how the system is structured.

## ⚠️ Legacy document

This document contains the original 15-phase roadmap from the Master Project Plan (v0.1). It has been **superseded** by `11-Development-Roadmap.md`, which defines the gated milestone model (M-0 to M-13) with explicit approval gates.

## Gated milestones (authoritative — see 11-Development-Roadmap.md)

| Milestone | Work | Exit condition |
|-----------|------|----------------|
| M-0 | Requirements and architecture | All critical decisions reviewed and approved; architecture package complete |
| M-1 | Android core and modular structure | App foundation and module contracts tested |
| M-2 | Identity and security | Identity, keys, device verification validated |
| M-3 | User-mediated local transport and authentication | Two devices establish an authenticated Wi-Fi/hotspot connection after QR/manual endpoint exchange; automatic discovery is deferred |
| M-4 | Mutual approval | Unapproved users cannot communicate |
| M-5 | Messaging and local persistence | Encrypted, reliable one-to-one messaging |
| M-6 | Offline delivery | Queue, retry, deduplication, acknowledgements verified |
| M-7 | File sharing | Secure, resumable transfers verified |
| M-8 | Bluetooth | Limited fallback communication verified |
| M-9 | Voice and video | Voice then video; local calls tested across devices |
| M-10 | Groups | Group membership and reviewed secure key management verified |
| M-11 | Hardening | Security, performance, battery, diagnostics and recovery tests |
| M-12 | Release | Acceptance criteria and documentation complete |
| M-13 | Internet P2P | Optional cross-network communication |

## Authorization status

**Coding NOT yet authorized.** M-0 (requirements and architecture) is open — pending final independent architecture and security review + human approval. Implementation begins only after M-0 exit criteria met.
