# DA-LENSDEF Analysis description

- **Kind:** Entity
- **Owner:** EL-LENS
- **Relates to:** DA-SPACE, DA-CONTENT
- **Meaning:** What to look for, and where, in one version. One that looks at a single conversation is a lens.

## Fields

| Field | Holds |
| --- | --- |
| Name, purpose | as written |
| Version | a number; earlier versions stay |
| Belongs to | everyone (standard), a team, a person, or one project |
| Looks at | a statement, a conversation, a project, a span of time, or the company |
| Needs | the kinds of content it looks for, by name (DA-CONTENT) |
| Builds on | the results of other analyses, by name |
| Counts | what the program works out from the results |
| Runs | when asked, when something it looks at arrives or changes, or at set times |
| Finding types | each with a name, a one-line definition, examples, the types easily taken for it and what tells them apart, and fields |
| Fields of a type | name, what it holds, and whether it is a person, a date, a choice, or text |

## DR-LENSDEF-001 Fix a version once used

A lens version shall never change once a finding names it.

- **Satisfies:** REQ-03.5.4, REQ-10.5.2
- **Acceptance:** An edit to a used version makes a new version.
