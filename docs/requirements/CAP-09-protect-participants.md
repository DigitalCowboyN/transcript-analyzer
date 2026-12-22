# CAP-09 Protect participants

**Intent.** Treat what participants said as the sensitive material it is: only the right people
see it, it is used only as its participants agreed, it goes only where the owner has allowed,
it can be removed completely, and findings can be shared without exposing who said them. Participants never use the system, but they are
the people it can harm.

**Sources.** NEW: the old project had no privacy requirements. OWNER answers to OQ-2 and OQ-5;
OQ-6 (retention) is open. Personal-space privacy is in CAP-11.

## UC-09.1 Limit who sees conversations

- **Actor:** Owner
- **Goal:** Make sure only people allowed to see a project's conversations can see them.
- **Outcome:** Access is limited to allowed people, and access is on record.

### REQ-09.1.1 Restrict access

The system shall show anything of a conversation or a project only to people to whom it was opened (UC-18.2, REQ-07.3.1) or who
may look across the company (UC-14.2).

- **Acceptance:** A person to whom nothing was opened cannot retrieve anything, and one to whom a project was opened gets of each conversation in it what the project was given.
- **Priority:** Must
- **Source:** NEW

### REQ-09.1.2 Record access

The system shall record who viewed or exported each conversation and project, which part, in which form and state, and
when.

- **Acceptance:** Every view and export appears in the record of the conversation and of the project, with all of these.
- **Priority:** Must
- **Source:** NEW; NEW (custody, 2026-12-22: more than a project, and no longer optional)

## UC-09.2 Control where conversations go

- **Actor:** Owner
- **Goal:** Know and limit which outside services see conversation content, and for how long.
- **Outcome:** Content goes only to services the owner approved, under the owner's retention terms.
- **Scope:** Open (OQ-6)

### REQ-09.2.1 Use only approved outside services

The system shall send conversation content only to outside services the owner has approved.

- **Acceptance:** With an outside service not approved, no content reaches it, and analysis that needs it is refused with a reason.
- **Priority:** Must
- **Source:** NEW; OWNER (OQ-5: outside services in production)

### REQ-09.2.2 Disclose where content goes

The system shall tell the owner which outside services process conversation content and what
each one keeps.

- **Acceptance:** The owner can list every outside service that has processed a project's content.
- **Priority:** Should
- **Source:** NEW

### REQ-09.2.3 Keep content no longer than allowed

The system shall keep conversation content no longer than the retention period the owner sets
for its space.

- **Acceptance:** Content past its retention period (TBD, OQ-6) is removed as in REQ-09.3.1.
- **Priority:** Should
- **Source:** NEW

## UC-09.3 Remove a conversation or a participant

- **Actor:** Owner
- **Goal:** Remove a conversation, or everything about one participant, when asked or required.
- **Outcome:** The content and everything derived from it are gone, and the removal is confirmed.

### REQ-09.3.1 Remove a conversation completely

The system shall remove a conversation together with everything derived from it: findings,
corrections, themes, and exports it keeps.

- **Acceptance:** After removal, no search, finding, theme, answer, or new export contains anything from the conversation.
- **Priority:** Must
- **Source:** NEW

### REQ-09.3.2 Remove a participant

The system shall remove everything a participant said, and the findings that rest on it, from
every conversation in a project.

- **Acceptance:** After removal, no finding, quote, or answer in the project contains the participant's words or attributes anything to them.
- **Priority:** Should
- **Source:** NEW

### REQ-09.3.3 Confirm removal

The system shall confirm a removal once it is complete, saying what was removed.

- **Acceptance:** The confirmation lists the conversations and findings removed, and none of them can be retrieved afterward.
- **Priority:** Should
- **Source:** NEW

### REQ-09.3.4 Remove a project completely

The system shall remove a project together with everything made in it, and leave its conversations with their custodians.

- **Acceptance:** After a reference project is removed, no finding, correction, theme, or artifact of it can be retrieved, and its conversations and other projects are unchanged.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

## UC-09.4 Share findings without identifying participants

- **Actor:** Researcher
- **Goal:** Hand findings to stakeholders without revealing who said them.
- **Outcome:** Shared findings replace participants' names and identifying details, consistently.

### REQ-09.4.1 Replace identifying details

The system shall be able to replace participants' names and identifying details in shared
findings and evidence with neutral stand-ins.

- **Acceptance:** In a shared export of a reference conversation, no participant name appears in any finding or piece of evidence.
- **Priority:** Should
- **Source:** NEW

### REQ-09.4.2 Keep stand-ins consistent

The system shall use the same stand-in for the same participant throughout a shared export.

- **Acceptance:** Each participant has exactly one stand-in in a shared export, and findings from different participants never share one.
- **Priority:** Should
- **Source:** NEW

### REQ-09.4.3 See what will be replaced

The system shall show the person who shares every stand-in and what it stands for, and share only after that person has confirmed
them.

- **Rationale:** No way of finding identifying details finds all of them. Whoever knows the participants looks last.
- **Acceptance:** Before a reference conversation is shared, all replacements are listed, one that was missed can be added, and nothing goes out without a yes.
- **Priority:** Must
- **Source:** NEW (moved from design, 2026-12-22)

## UC-09.5 Respect what participants agreed to

- **Actor:** Owner
- **Goal:** Use each conversation only in the ways its participants agreed to.
- **Outcome:** Each conversation carries its permitted uses, and nothing uses it beyond them.

### REQ-09.5.1 Record permitted uses

The system shall record, for each conversation, the uses its participants agreed to, such as
analysis, quoting, sharing outside the team, sending to outside services, and use as a
reference answer.

- **Acceptance:** Every conversation shows its permitted uses, and one without them is marked as not yet known.
- **Priority:** Must
- **Source:** NEW (intent review, 2026-12-20)

### REQ-09.5.2 Refuse uses not permitted

The system shall refuse any use of a conversation that its recorded permitted uses do not
include, and say why.

- **Acceptance:** Sharing, quoting, or promoting to the reference set a reference conversation that does not permit it is refused with the reason.
- **Priority:** Must
- **Source:** NEW (intent review, 2026-12-20)
