# EL-WLIVE Live updates

- **Level:** Component
- **Parent:** EL-WEB
- **Responsibility:** Keep what is on screen current with what others do.

## DR-WLIVE-001 Show others' changes

The live updates component shall apply each change to what is on screen when it arrives, without moving what the person is reading.

- **Satisfies:** REQ-07.3.2
- **Verification:** Test
- **Acceptance:** A second viewer sees a correction within target (OQ-4), and their place in the text does not move.

## DR-WLIVE-002 Catch up after a gap

The live updates component shall fetch what it missed after a lost connection, and show that it is behind until it has.

- **Derived:** A screen that is quietly out of date misleads.
- **Verification:** Test
- **Acceptance:** After a minute offline with three changes made elsewhere, all three show on return.
