# DA-PROJ Project

- **Kind:** Entity
- **Owner:** EL-TEAMS
- **Relates to:** DA-SPACE, DA-CONV
- **Meaning:** A set of conversations studied together.

## Fields

| Field | Holds |
| --- | --- |
| Name, purpose | as entered |
| Space | exactly one |
| Trial | yes or no |
| Shared with | accounts with view, correct, or manage |
| Conversations | those at home here, and those included by reference from a team |

## DR-PROJ-001 Tell home from reference

A project shall tell a conversation that lives in it from one included by reference.

- **Satisfies:** REQ-01.3.1, REQ-11.3.1
- **Verification:** Test
- **Acceptance:** Removing an included conversation from a project leaves it in its home.
