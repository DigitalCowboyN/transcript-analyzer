# EL-THEME Theme builder

- **Level:** Component
- **Parent:** EL-SYN
- **Responsibility:** Group findings that say the same thing across conversations.

## How it works

One request holds the project's findings of one type, and the themes there already with what people
did to them. It returns which findings belong together, a name for each group, and the findings that
belong to none.

## DR-THEME-001 Group what says the same

The theme builder shall group findings of one type that express the same idea, each theme naming its member findings.

- **Satisfies:** REQ-06.3.1
- **Verification:** Test
- **Acceptance:** To be set with reference interviews on overlapping topics (REQ-06.3.1 has none yet).

## DR-THEME-002 Count from members

The theme builder shall count a theme's conversations and participants from its members each time it is shown.

- **Satisfies:** REQ-06.3.2
- **Verification:** Test
- **Acceptance:** After a member finding is rejected, the counts equal a fresh count of the rest.

## DR-THEME-003 Keep people's grouping

The theme builder shall keep a name, merge, or removal a person gives a theme when themes are built again.

- **Satisfies:** DR-SYS-004
- **Verification:** Test
- **Acceptance:** A renamed theme keeps its name after a new conversation is added.
