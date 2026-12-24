# VER-CUSTODY Every conversation is in one pair of hands

- **Verifies:** DR-CUSTODY-001, DR-CUSTODY-002, DR-CUSTODY-003, DR-CUSTODY-004, DR-CUSTODY-005, DR-CUSTODY-006, DR-CUSTODY-007, DR-CUSTODY-010, DR-CUSTODY-011, DR-OPENING-001, DR-TEAMS-003, DR-TEAMS-011, DR-PROJ-001, DR-NOTICE-007
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-BOARD
- **Purpose:** Show that only the custodian decides, and that what they decide holds from the next request on.

## Procedure

Generate ten thousand histories of arrivals, handovers, openings, changes to topics and statements, new members, ended accounts, and withdrawals. After each step compare custodian and openings with those of a simple model that keeps lists. Have
each kind of person try each order. Ask for access to something closed and to something that does not exist. Count the messages each custodian gets.

## Pass when

Custodian and openings equal the model's at every step, every order from anyone else is refused, an ended opening gives nothing at the next request, and the two replies to the asker are equal. Whatever a custodian has to hear of brought them one message, and nothing else did.
