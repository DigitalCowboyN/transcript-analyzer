# DA-FIX Correction

- **Kind:** Entity
- **Owner:** EL-CORR
- **Relates to:** DA-PLACE, DA-CHG, DA-FINDING
- **Meaning:** Something a person changed, and still stands behind.

## Fields

| Field | Holds |
| --- | --- |
| About | finding, speaker, turn, topic, statement, one part of a statement's context, wording, exclusion, or identity |
| Place | the words it concerns |
| Finding type | when it is about a finding |
| Change | what the person set, rejected, or added |
| Layer | the team's, or one person's project |
| Standing | in force, conflicting, offered, does not fit, undone |
| Made on version | what the person saw |

## DR-FIX-001 Stand without the finding

A correction shall hold enough to be understood when the finding it changed no longer exists.

- **Satisfies:** REQ-05.3.2
- **Acceptance:** With all produced results discarded, the review queue still shows each correction's words, type, and change.
