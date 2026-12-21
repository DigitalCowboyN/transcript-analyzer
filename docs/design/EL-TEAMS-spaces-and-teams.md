# EL-TEAMS Spaces and teams

- **Level:** Component
- **Parent:** EL-ACCESS
- **Responsibility:** Keep spaces, teams, membership, and projects, and what belongs where.

## DR-TEAMS-001 Give each person and team one space

The spaces and teams component shall keep one personal space per person and one team space per team, with every project in exactly one.

- **Satisfies:** REQ-11.1.1
- **Verification:** Test
- **Acceptance:** No sequence of creating and moving leaves a project in two spaces or none.

## DR-TEAMS-002 Keep teams apart

The spaces and teams component shall let a person belong to several teams, and hold no link between two teams' projects.

- **Satisfies:** REQ-11.1.4
- **Verification:** Test
- **Acceptance:** For a member of two teams, every result names one team and holds nothing of the other's.

## DR-TEAMS-003 Give each conversation one home

The spaces and teams component shall keep each conversation in exactly one project, and let it be moved to another.

- **Satisfies:** REQ-01.3.1
- **Verification:** Test
- **Acceptance:** After each move, the conversation is listed once, in the new project.

## DR-TEAMS-004 Bring personal work to a team

The spaces and teams component shall move or copy a project or conversation into a team space with its findings and corrections.

- **Satisfies:** REQ-11.1.3
- **Verification:** Test
- **Acceptance:** A moved conversation shows the team the same findings and corrections its owner saw.

## DR-TEAMS-005 Include by reference

The spaces and teams component shall include team material in a personal project as a reference to the team's own, never as a copy.

- **Satisfies:** REQ-11.3.1
- **Verification:** Test
- **Acceptance:** A team correction made after inclusion shows in the personal project.

## DR-TEAMS-006 Drop references when membership ends

The spaces and teams component shall remove every reference to a team's material from a person's projects when they leave the team or lose access.

- **Satisfies:** REQ-11.3.4
- **Verification:** Test
- **Acceptance:** After leaving, nothing from the team can be found in the person's space.

## DR-TEAMS-007 Let leads manage members

The spaces and teams component shall let a team lead add and remove members.

- **Satisfies:** REQ-11.4.1
- **Verification:** Test
- **Acceptance:** An added person sees the team space at their next request, and a removed one does not.

## DR-TEAMS-008 Settle a leaver's space

The spaces and teams component shall, when a person's account is closed, hand each of their projects to the person the owner names, and leave the space closed until the rest is removed.

- **Satisfies:** REQ-11.4.3
- **Verification:** Test
- **Acceptance:** After closing, every project has an owner or is gone.

## DR-TEAMS-009 Set trial projects apart

The spaces and teams component shall mark trial projects, and leave them out of every result that covers real work.

- **Satisfies:** REQ-01.3.2
- **Verification:** Test
- **Acceptance:** No search, theme, answer, cost total, or correction rate for real projects includes a trial conversation.
