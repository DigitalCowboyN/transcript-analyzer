# CC-PRIVACY Privacy

- **Applies to:** trace down from EL-SYS
- **Purpose:** Conversation content stays where it is meant to be, including in the places nobody thinks of.

## Where content leaks by accident

Logs, error reports, address bars, file names, message subjects, test data, and backups.

## DR-PRIVACY-001 Keep content out of side channels

No log, error report, measurement, address, or file name shall contain words from a conversation or a participant's name.

- **Satisfies:** REQ-09.1.1
- **Verification:** Test
- **Acceptance:** After the full test suite, a search of all of these for text and names from the reference conversations finds nothing.

## DR-PRIVACY-002 Encrypt on the way

Conversation content shall be encrypted whenever it crosses a network.

- **Satisfies:** DR-SYS-005
- **Verification:** Test
- **Acceptance:** A network capture of the reference run holds no readable content.

## DR-PRIVACY-003 Keep secrets out of reach

No secret shall be held in source, in a settings file kept with it, in a log, or in the web app.

- **Satisfies:** DR-SYS-006
- **Verification:** Test
- **Acceptance:** A scan for secrets on every change, and of a running system's logs, finds none.
