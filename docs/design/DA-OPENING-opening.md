# DA-OPENING Opening

- **Kind:** Entity
- **Owner:** EL-CUSTODY
- **Relates to:** DA-CONV, DA-STMT, DA-SPACE, DA-PROJ, DA-ACCT
- **Meaning:** A custodian's leave to see something of a conversation.

## Fields

| Field | Holds |
| --- | --- |
| What | all, or a list of statement numbers |
| Title | what its readers see in place of the conversation's own, where only a part is open |
| Form | transcript, enriched version, or insights only |
| As of | always the latest, or an entry of the log |
| To | a person, a team, a project, or the company's wider view |
| For | any purpose, or those named |
| May correct | yes, or only as a layer that can be offered |
| New people | come in with the project, or wait for the custodian |
| Until | a date, or none |
| Given by, chosen how | an account, a time; by hand, by topic, by default, or from a suggestion with its share |

[The example](../../data/examples/board-meeting/custody.json) holds two.

## DR-OPENING-001 Say in full what is meant

An opening shall hold all of these fields, with a list of statements in place of any words that would cover what comes later.

- **Satisfies:** REQ-18.5.2, REQ-18.2.4
- **Acceptance:** A statement added to a topic after an opening was made by topic is not open.
