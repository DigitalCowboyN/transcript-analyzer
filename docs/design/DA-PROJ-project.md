# DA-PROJ Project

- **Kind:** Entity
- **Owner:** EL-TEAMS
- **Relates to:** DA-SPACE, DA-CONV, DA-OPENING
- **Meaning:** A set of conversations studied together.

## Fields

| Field | Holds |
| --- | --- |
| Name, purpose | as entered |
| Space | exactly one |
| Trial | yes or no |
| Shared with | accounts with view, correct, or manage |
| Conversations | those it was given, each with the opening it rests on |

## DR-PROJ-001 Hold conversations by reference

A project shall hold every conversation as a reference, and none as its own.

- **Satisfies:** REQ-01.3.1, REQ-11.3.1
- **Acceptance:** Taking a conversation out of a project, or removing the project, leaves the conversation as it was.
