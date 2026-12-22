# CAP-14 See across the company

**Intent.** Let a few trusted people ask what all of the company's conversations show together,
across teams and projects, without opening every team's material to everyone and without using
anyone's words beyond what they agreed to.

**Sources.** OWNER (2026-12-22, "Yes, to the company wide scenario. This would be restricted of
course to certain people"); NEW.

## UC-14.1 Ask what the whole company has heard

- **Actor:** Insights lead
- **Goal:** See what no single team can see.
- **Outcome:** An answer drawn from every conversation the asker may use, saying what it could not include.

### REQ-14.1.1 Answer across every project

The system shall answer a question, and run any analysis, across all the projects the asker is
allowed to look across, with evidence for every claim.

- **Acceptance:** On a reference company of three teams, a question whose answer is spread over all three is answered with statements from each.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-14.1.2 Say what was left out

The system shall say how many conversations were left out of an answer, and for which reasons,
without saying what they hold.

- **Acceptance:** With one team closed and one conversation not permitted for this use, the answer gives both counts and neither title.
- **Priority:** Must
- **Source:** NEW (kinds of analysis, 2026-12-22)

### REQ-14.1.3 Show the company's themes

The system shall bring together themes that several projects share, with how many teams,
conversations, and people stand behind each.

- **Acceptance:** A theme planted in three reference projects under different names is shown once, with its three projects.
- **Priority:** Should
- **Source:** OWNER (2026-12-22)

### REQ-14.1.4 Say what is already known

The system shall point someone starting on a subject to what other teams have already learned
about it, as far as they may see it, and otherwise to whom to ask.

- **Acceptance:** A question already studied by another team leads to its findings, or to its keeper.
- **Priority:** Should
- **Source:** NEW (kinds of analysis, 2026-12-22)

### REQ-14.1.5 Follow one customer or product across teams

The system shall gather what every team has heard from or about one organization or product, once
a person has confirmed that they are the same.

- **Acceptance:** Acme Corp, mentioned in three reference projects, is shown as one after confirmation, and as three before.
- **Priority:** Should
- **Source:** NEW (kinds of analysis, 2026-12-22)

### REQ-14.1.6 Find decisions that conflict

The system shall find decisions of different teams that cannot both hold.

- **Acceptance:** Two planted conflicting decisions are found, each with its statements.
- **Priority:** Could
- **Source:** NEW (kinds of analysis, 2026-12-22)

## UC-14.2 Decide who may look across the company

- **Actor:** Owner
- **Goal:** Open the wider view to those who need it, and to nobody else.
- **Outcome:** Named people hold a right with set limits, and each team knows how its material may be used.

### REQ-14.2.1 Grant the wider view to named people

The system shall let only people the owner has named look across the company, and nobody by
default.

- **Acceptance:** A team lead without the right gets answers from their own teams alone, and loses the wider view at the first request after it is withdrawn.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-14.2.2 Limit what the wider view shows

The system shall let the owner limit a person's wider view to certain teams, to certain kinds of
conversation, and to patterns without the words behind them.

- **Acceptance:** With each limit set in turn, the answers to one question leave out exactly what it bars.
- **Priority:** Must
- **Source:** NEW (kinds of analysis, 2026-12-22)

### REQ-14.2.3 Leave personal spaces out

The system shall leave everything in personal spaces out of the wider view.

- **Acceptance:** A statement that exists only in a personal space never appears in a company-wide answer or its counts.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-11.1.2)

### REQ-14.2.4 Keep to what participants agreed to

The system shall use a conversation in the wider view only where its participants agreed to use
outside the team.

- **Acceptance:** A conversation without that agreement is left out and counted as such.
- **Priority:** Must
- **Source:** NEW (consistency with REQ-09.5.2)

### REQ-14.2.5 Let teams know

The system shall show each team whether its material is open to the wider view, to whom, and when
it was used.

- **Acceptance:** After a company-wide question, each team whose conversations were used sees that they were, and by whom.
- **Priority:** Must
- **Source:** NEW (kinds of analysis, 2026-12-22)

### REQ-14.2.6 Protect people in small groups

The system shall withhold a pattern that rests on fewer people than a set number from anyone
allowed to see only patterns.

- **Acceptance:** With the number at five, a theme held by four people is withheld, saying only that it is too small to show.
- **Priority:** Should
- **Source:** NEW (kinds of analysis, 2026-12-22)

### REQ-14.2.7 Keep to what custodians opened

The system shall take a conversation, or a part of one, into the wider view only where its custodian has opened it to that.

- **Acceptance:** A company-wide question draws on the opened part of the reference board meeting, and counts the rest as left out.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)
