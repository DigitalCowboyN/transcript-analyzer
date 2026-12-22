# VER-SPEED Quick enough to work with

- **Verifies:** DR-SYS-008, DR-SYS-009, DR-SVC-002
- **Method:** Test
- **Level:** System test
- **Relies on:** REF-ANSWERS, REF-SCALE
- **Purpose:** Show the times people wait.

## Procedure

Time each reference conversation from submission to last finding, a hundred of each request on the large project, and the same requests with ten analyses running. End one of the ten by force while requests go on.

## Pass when

Each conversation finishes within target, 95 of 100 of every request finish within target, and the ten analyses do not push them past it (OQ-4). No request fails when one is ended.
