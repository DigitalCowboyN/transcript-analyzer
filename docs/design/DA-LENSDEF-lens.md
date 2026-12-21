# DA-LENSDEF Lens

- **Kind:** Entity
- **Owner:** EL-LENS
- **Relates to:** DA-SPACE
- **Meaning:** What to look for in a conversation, in one version.

## Fields

| Field | Holds |
| --- | --- |
| Name, purpose | as written |
| Version | a number; earlier versions stay |
| Belongs to | everyone (standard), a team, a person, or one project |
| Finding types | each with a name, a one-line definition, examples, and fields |
| Fields of a type | name, what it holds, and whether it is a person, a date, a choice, or text |

## DR-LENSDEF-001 Fix a version once used

A lens version shall never change once a finding names it.

- **Satisfies:** REQ-03.5.4, REQ-10.5.2
- **Verification:** Test
- **Acceptance:** An edit to a used version makes a new version.
