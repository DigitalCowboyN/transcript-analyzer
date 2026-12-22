# CAP-11 Work as teams and individuals

**Intent.** Serve teams and the individuals in them, whose needs differ. A person's own notes,
a team's meetings, and user or customer interviews each need their own handling and
visibility. Individuals also need the team's material in their own project work, without
disturbing the team's version of it.

**Sources.** OWNER (OQ-2, 2026-12-20); ADR-0034 (project kinds);
UC:collaborate-with-my-team-on-a-corpus.

## UC-11.1 Keep personal and team work apart

- **Actor:** Team member
- **Goal:** Keep their own notes and projects private while taking part in the team's shared work.
- **Outcome:** Every project is either personal or a team's, and only the right people see it.

### REQ-11.1.1 Personal and team spaces

The system shall give each person a personal space and each team a team space, and keep every
project in exactly one space.

- **Acceptance:** Every project is in exactly one space, and moving it changes which space that is.
- **Priority:** Must
- **Source:** OWNER (OQ-2)

### REQ-11.1.2 Personal work is private

The system shall show what is in a personal space only to the person it belongs to, until they
share it.

- **Acceptance:** A member of the same team cannot see another member's personal projects, conversations, findings, or notes.
- **Priority:** Must
- **Source:** OWNER (OQ-2)

### REQ-11.1.3 Bring personal work to the team

The system shall let a person bring a project or conversation from their personal space to a team they belong to, by handing it
over or by opening it to them.

- **Rationale:** Was "move or copy". A copy would be a second conversation that nobody could take back.
- **Acceptance:** A personal conversation handed to a team, and one opened to it, are both seen by the team with their findings and corrections; only the second still belongs to the person.
- **Priority:** Should
- **Source:** OWNER (OQ-2)

### REQ-11.1.4 Belong to several teams

The system shall let a person belong to more than one team while keeping each team's work
apart.

- **Acceptance:** A member of two teams sees each team's work only in that team's space, and nothing from one team appears in the other's results.
- **Priority:** Should
- **Source:** OWNER (OQ-2)

## UC-11.2 Handle each kind of conversation in its own way

- **Actor:** Team lead
- **Goal:** Have personal notes, meetings, and user or customer interviews each analyzed for what they are.
- **Outcome:** Each kind of conversation gets suitable lenses and visibility by default, which people can change.

### REQ-11.2.1 Defaults by kind

The system shall apply to each conversation the default lenses chosen for its kind, such as
minutes for meetings and participant profiles for interviews.

- **Acceptance:** The reference meeting gets the minutes lens and the reference interviews the participant-profile lens without anyone choosing them.
- **Priority:** Should
- **Source:** OWNER (OQ-2); ADR-0034

### REQ-11.2.2 Teams choose their defaults

The system shall let a team choose the default lenses and visibility for each kind of
conversation in its space.

- **Acceptance:** After a team changes the default lenses for interviews, its next interview gets the new ones, and other teams are unaffected.
- **Priority:** Should
- **Source:** OWNER (OQ-2)

### REQ-11.2.3 A lens for personal notes

The system shall provide a standard lens for personal notes that draws out the author's action
items, ideas, and open questions.

- **Rationale:** Notes have an author rather than participants; research lenses such as participant profiles do not fit them.
- **Acceptance:** TBD: the reference set needs a personal note with reference answers.
- **Priority:** Should
- **Source:** OWNER (OQ-2)

## UC-11.3 Use team material in individual work

- **Actor:** Team member
- **Goal:** Draw on the team's conversations and findings in their own project work.
- **Outcome:** Team material appears in the person's projects as the team currently has it, and what the person adds stays theirs.
- **Scope:** Open (OQ-8)

### REQ-11.3.1 Use team material without copying

The system shall let a person include conversations and findings from their team's space in
their own projects without copying them.

- **Acceptance:** A team conversation included in a personal project shows the team's corrections, including ones made after it was included.
- **Priority:** Must
- **Source:** OWNER (OQ-2)

### REQ-11.3.2 Add a personal layer

The system shall let a person add their own notes, lenses, and findings to team material in
their projects without changing the team's version.

- **Acceptance:** A finding a person adds to a team conversation inside their own project is not seen by the team, and the team's findings are unchanged.
- **Priority:** Should
- **Source:** OWNER (OQ-2)

### REQ-11.3.3 Offer a personal change to the team

The system shall let a person propose to the team a correction they made in their own work, for
the team to accept or reject.

- **Acceptance:** A proposed correction is applied to the team's version only once someone allowed to correct team work accepts it.
- **Priority:** Could
- **Source:** OWNER (OQ-2)

### REQ-11.3.4 Leaving a team removes its material

The system shall remove a team's material from a person's projects when that person leaves the
team or loses access to it.

- **Acceptance:** After a member leaves a team, no conversation, finding, or evidence from that team appears anywhere in their space.
- **Priority:** Must
- **Source:** OWNER (OQ-2)

## UC-11.4 Manage a team

- **Actor:** Team lead
- **Goal:** Control who is in the team and what each member may do.
- **Outcome:** Membership and permissions are as the team lead set them.

### REQ-11.4.1 Manage membership

The system shall let a team lead add people to the team and remove them.

- **Acceptance:** A person added sees the team's space; a person removed no longer does (REQ-11.3.4).
- **Priority:** Must
- **Source:** OWNER (OQ-2)

### REQ-11.4.2 Set what members may do

The system shall let a team lead decide, for each member, whether they may view, correct, or
manage the team's work.

- **Acceptance:** A member allowed only to view cannot change a finding, and a member allowed to correct cannot change membership.
- **Priority:** Should
- **Source:** OWNER (OQ-2)

### REQ-11.4.3 Handle a person leaving

The system shall, when a person stops using the system, remove their personal space or hand it
to someone else, as the owner decides.

- **Acceptance:** When a reference person leaves, their personal projects are removed or handed over, and none is left without an owner.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)
