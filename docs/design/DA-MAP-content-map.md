# DA-MAP Content map

- **Kind:** Entity
- **Owner:** EL-SURVEY
- **Relates to:** DA-CONV, DA-STMT, DA-SEG, DA-CONTENT, DA-JUDG
- **Meaning:** What a conversation is and holds, how likely, and where.

## Fields

| Field | Holds |
| --- | --- |
| About | up to three sentences: what it was about, what it was for, what came of it |
| Is | for each conversation kind a share from 0 to 1, and the statements it covers if not all |
| Holds | for each kind of content: a share, how much of the conversation it takes up, its places, and the statements that show it |
| Place | first and last statement, a share, and whether it is somebody's own or retold, and whose |
| Known by | a look before reading, a rule, or a person |
| Not looked for | the kinds nobody has asked about yet |
| Made by, stands at | the method version and the last entry it includes |

The shares do not add up to one. "Share 0.9, takes up 0.01" reads: very likely there, and very little of it.

[An example](../../data/examples/one-meeting/about.json) shows the map of the reference meeting.

## DR-MAP-001 Keep how likely apart from how much

The content map shall hold for each kind of content how likely it is to be there and how much of the conversation it takes up as two figures, and never one made of both.

- **Satisfies:** REQ-17.2.3
- **Acceptance:** A reference interview with one sure decision shows a share near 1 and an amount near 0.

## DR-MAP-002 Point, and do not copy

The content map shall name statements by their numbers and hold none of their words.

- **Satisfies:** REQ-02.3.2, REQ-17.2.2
- **Acceptance:** Removing a map leaves every statement as it was, and a wording correction changes no map.
