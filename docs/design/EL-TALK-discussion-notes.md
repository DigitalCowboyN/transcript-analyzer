# EL-TALK Discussion notes

- **Level:** Component
- **Parent:** EL-CUR
- **Responsibility:** Keep the notes people leave on findings and passages.

## DR-TALK-001 Keep notes in place

The discussion notes component shall keep each note on its finding or passage and show it to everyone with access to the project.

- **Satisfies:** REQ-07.3.3
- **Verification:** Test
- **Acceptance:** A note on a finding is seen by a colleague viewing that finding, and by nobody outside the project.

## DR-TALK-002 Keep notes through re-analysis

The discussion notes component shall tie a note on a finding to the words the finding rests on.

- **Derived:** Notes would be lost at each new run if they were tied to a produced finding.
- **Verification:** Test
- **Acceptance:** After a new run, a note still shows at its passage.
