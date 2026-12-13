# Traceability Matrix

Connects every requirement to its design document, implementation module, and test.

| Req ID | Requirement | Design doc | Module | Test level | Test ID | Status |
|--------|-------------|------------|--------|------------|---------|--------|
| R-01 | Mutual connection approval | 04 | services/trust | Unit + Integration + E2E | T-01 | Proposed |
| R-02 | End-to-end encryption | 04 | services/secure-session | Unit + Integration | T-02 | Proposed |
| R-03 | No mandatory central server | 03 | transport/wifi | Integration + E2E | T-03 | Proposed |
| R-04 | Local encrypted messaging | 05 | features/messaging | Unit + Integration + E2E | T-04 | Proposed |
| R-05 | Offline message queue | 05 | services/messaging-engine | Unit + Integration + E2E | T-05 | Proposed |
| R-06 | Local database persistence | 09 | core/database | Unit + Integration | T-06 | Proposed |
| R-07 | Automatic Wi-Fi discovery (later release; deferred) | 03 | transport/wifi | Integration + E2E (real devices; later scope) | T-07 | Deferred — owner direction recorded |
| R-08 | User-mediated hotspot communication | 03 | transport/wifi | E2E (real devices) | T-08 | Proposed |
| R-09 | Bluetooth fallback | 03 | transport/bluetooth | Integration + E2E | T-09 | Proposed |
| R-10 | Voice calling | 06 | features/calling | Integration + E2E | T-10 | Proposed |
| R-11 | File sharing | 06 | services/transfer-engine | Integration + E2E | T-11 | Proposed |
| R-12 | Groups | 06 | features/groups | Unit + Integration + E2E | T-12 | Proposed |
| R-13 | Phone number optional | 04 | services/identity | Unit | T-13 | Proposed |
| R-14 | Internet P2P | 03 | transport/internet-p2p | Integration + E2E | T-14 | Proposed |
| R-15 | Message editing/deletion | 05 | features/messaging | Unit + Integration | T-15 | Proposed |
| R-16 | Replies/reactions | 05 | features/messaging | Unit + Integration | T-16 | Proposed |
| R-17 | Voice messages | 05 | features/messaging | Unit + Integration | T-17 | Proposed |
| R-18 | Conversation search | 05 | features/messaging | Unit + Integration | T-18 | Proposed |
| R-19 | Message forwarding | 05 | features/messaging | Unit + Integration | T-19 | Proposed |
| R-20 | Pinned/starred messages | 05 | features/messaging | Unit + Integration | T-20 | Proposed |
| R-21 | User reporting/abuse | 06 | services/trust | Unit + Integration | T-21 | Proposed |
| R-22 | Backup/restore | 09 | core/database | Integration | T-22 | Proposed |

## Architecture-level tests (not tied to specific requirements)

| Test ID | Test | Design doc | Module | Test level | Status |
|---------|------|------------|--------|------------|--------|
| T-23 | Final approval acknowledgement | 04a | services/trust | Integration + E2E | Proposed |
| T-24 | Approval crash recovery | 04a | services/trust | Integration + E2E | Proposed |
| T-25 | Simultaneous invitations | 04a | services/trust | Integration + E2E | Proposed |
| T-26 | Selected-protocol establishment and interoperability vectors | 04 | services/secure-session | Integration | Conditional on F-001 |
| T-27 | Selected-protocol concurrent session-establishment race | 04 | services/secure-session | Unit + Integration | Conditional on F-001 |
| T-28 | Selected-protocol session-state crash consistency | 04 | services/secure-session | Integration + E2E | Conditional on F-001 and F-024 |
| T-29 | Owner-approved backup migration | 04 / 09 | core/database | Integration + E2E | Conditional on R-22/F-011/F-012 |
| T-30 | Wire-protocol fuzzing | 03a | transport/wifi | Integration + E2E | Proposed |
| T-31 | Approved transport peer authentication | 03 | transport/wifi | Integration | Conditional on F-009 and F-023 |
| T-32 | Trust revocation | 04a | services/trust | Integration + E2E | Proposed |
| T-33 | Database rollback | 09 | core/database | Integration | Proposed |
| T-34 | BLE fragmentation | 03 | transport/bluetooth | Integration + E2E | Proposed |
| T-35 | Historical duplicate test ID | 04 | services/secure-session | Integration | Retired duplicate; see T-26 |
| T-36 | Selected-protocol out-of-order message handling | 04 | services/secure-session | Integration | Conditional on F-001 |
| T-37 | Selected-protocol nonce and authenticated-data behavior | 04 | services/secure-session | Integration | Conditional on F-001 |
| T-38 | Pre-session frame authentication on Wi-Fi and BLE | 03a | transport/wifi | Integration + E2E | Conditional on F-001 and F-023 |
| T-39 | Approved credential-chain and key-possession verification | 03 | transport/wifi | Integration | Conditional on F-009 |
| T-40 | Owner-approved identity and device credential backup behavior | 04 | services/identity | Integration + E2E | Conditional on F-008/F-011/F-012 |
| T-41 | Backup rollback and restoration on a completely new device | 04 / 09 | core/database | Integration + E2E | Proposed |
| T-41b | New-device restore does not detect rollback (expected limitation) | 04 / 09 | core/database | Integration | Proposed |
| T-42 | Message ID and acknowledgement consistency | 03a | services/messaging | Unit + Integration | Conditional on F-001 and F-021 |
| T-43 | Identity rotation and new-key possession verification | 04 | services/identity | Integration + E2E | Conditional on F-008/F-009/F-016 |
| T-44 | Database deletion remnants and cryptographic deletion | 09 | core/database | Integration | Proposed |
| T-45 | Transport switching and interrupted message delivery | 03 | transport/wifi | Integration + E2E | Conditional on F-001 and F-023 |
| T-46 | Revocation when the remote device is offline | 04a | services/trust | Integration + E2E | Proposed |
| T-47 | Lost acknowledgement handling | 04a | services/trust | Integration + E2E | Proposed |
