# EL-TEAMS Spaces and teams

- **Level:** Component
- **Parent:** EL-ACCESS
- **Responsibility:** Keep spaces, teams, membership, and projects, and what belongs where.

## DR-TEAMS-001 Give each person and team one space

The spaces and teams component shall keep one personal space per person and one team space per team, with every project in exactly one.

- **Satisfies:** REQ-11.1.1
- **Acceptance:** No sequence of creating and moving leaves a project in two spaces or none.

## DR-TEAMS-002 Keep teams apart

The spaces and teams component shall let a person belong to several teams, and hold no link between two teams' projects.

- **Satisfies:** REQ-11.1.4
- **Acceptance:** For a member of two teams, every result names one team and holds nothing of the other's.

## DR-TEAMS-003 Keep each conversation in its custodian's space

The spaces and teams component shall keep each conversation in the space of its custodian, and list it in every project it was given to.

- **Satisfies:** REQ-18.1.1, REQ-01.3.1, REQ-18.5.1
- **Acceptance:** A conversation given to three projects lies in one space and is listed in three projects; taken out of one, in two.

## DR-TEAMS-004 Bring personal work to a team

The spaces and teams component shall bring a project or conversation to a team, handed over or opened as its owner chooses, with its findings and corrections.

- **Satisfies:** REQ-11.1.3
- **Acceptance:** Either way the team sees the same findings and corrections its owner saw, and only a conversation that was handed over lies in the team's space.

## DR-TEAMS-005 Include by reference

The spaces and teams component shall give a conversation to a project as a reference that names the opening it rests on, and never as a copy.

- **Satisfies:** REQ-11.3.1, REQ-18.5.1, REQ-18.5.2
- **Acceptance:** A correction the custodian makes afterward shows in every project whose opening gives the latest state.

## DR-TEAMS-006 Drop references when membership ends

The spaces and teams component shall remove every reference to a team's material from a person's projects when they leave the team or lose access.

- **Satisfies:** REQ-11.3.4
- **Acceptance:** After leaving, nothing from the team can be found in the person's space.

## DR-TEAMS-007 Let leads manage members

The spaces and teams component shall let a team lead add and remove members.

- **Satisfies:** REQ-11.4.1
- **Acceptance:** An added person sees the team space at their next request, and a removed one does not.

## DR-TEAMS-008 Settle a leaver's space

The spaces and teams component shall, when a person's account is closed, hand each of their projects to the person the owner names, and leave the space closed until the rest is removed.

- **Satisfies:** REQ-11.4.3
- **Acceptance:** After closing, every project has an owner or is gone.

## DR-TEAMS-009 Set trial projects apart

The spaces and teams component shall mark trial projects, and leave them out of every result that covers real work.

- **Satisfies:** REQ-01.3.2
- **Acceptance:** No search, theme, answer, cost total, or correction rate for real projects includes a trial conversation.

## DR-TEAMS-010 Keep who may look across

The spaces and teams component shall keep each right to the wider view that the owner grants, with its limits, and show each team the rights that reach it.

- **Satisfies:** REQ-14.2.1, REQ-14.2.5
- **Acceptance:** A granted right is listed for the teams it reaches and no others, and disappears when withdrawn.

## DR-TEAMS-011 Say what was taken back

The spaces and teams component shall leave in a project, for a conversation that was taken back, that there was one, when it went, and how many of the project's results rested on it.

- **Satisfies:** REQ-18.5.5
- **Acceptance:** After the board meeting is taken back, the product project shows a date and a number, and neither title nor words.
