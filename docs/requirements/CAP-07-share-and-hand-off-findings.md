# CAP-07 Share and hand off findings

**Intent.** Let findings leave the system in forms people and other tools can use, without the
system and without losing their evidence, so the work outlives any one tool and reaches the
people who act on it.

**Sources.** UC:export-my-analysis-to-take-elsewhere; UC:read-analysis-output-without-the-ui;
UC:collaborate-with-my-team-on-a-corpus; UC:tailor-the-reading-to-the-audience;
CAP:export-a-portable-bundle; ADR-0013.

## UC-07.1 Export findings to take elsewhere

- **Actor:** Researcher
- **Goal:** Hand findings to a stakeholder or archive them outside the system.
- **Outcome:** A self-contained export a person can read, and a tool can process, with no access to the system.

### REQ-07.1.1 Export a conversation or a project

The system shall export the findings of one conversation, or of a whole project, with their
evidence, speakers, and provenance.

- **Acceptance:** An export of a reference conversation contains every finding with its evidence, speaker, and provenance.
- **Priority:** Must
- **Source:** UC:export-my-analysis-to-take-elsewhere

### REQ-07.1.2 Readable by people and by tools

The system shall produce exports that a person can read without special software and a program
can process without guessing.

- **Acceptance:** A person can read an export as it is, and a program can recover every finding and its fields from it.
- **Priority:** Must
- **Source:** CAP:export-a-portable-bundle; ADR-0013

### REQ-07.1.3 Stable exports

The system shall produce the same export from the same analysis, so successive exports can be
compared and their differences tracked.

- **Acceptance:** Exporting an unchanged analysis twice gives identical results; after one correction, the two exports differ only where it applies.
- **Priority:** Should
- **Source:** NOTES (separate durable data from regenerable output)

### REQ-07.1.4 Choose what to include

The system shall let the researcher choose which lenses, finding types, and review states an
export includes.

- **Acceptance:** An export limited to reviewed decisions contains reviewed decisions and nothing else.
- **Priority:** Should
- **Source:** UC:tailor-the-reading-to-the-audience

### REQ-07.1.5 Bring back the durable work

The system shall be able to rebuild a project from an export of its originals, context, and
corrections.

- **Rationale:** Researchers should not be locked in; their irreplaceable work is the originals and the corrections.
- **Acceptance:** A reference project exported and then imported again has the same originals, context, and corrections.
- **Priority:** Could
- **Source:** NOTES

## UC-07.2 Connect another tool to the findings

- **Actor:** Integrator
- **Goal:** Have another tool read findings as they become available.
- **Outcome:** The tool gets findings directly, without a person in between.

### REQ-07.2.1 Give tools direct access

The system shall let another program list conversations and retrieve their findings, with
evidence, without a person in between.

- **Acceptance:** A program retrieves every finding of a reference conversation with no manual step.
- **Priority:** Should
- **Source:** UC:read-analysis-output-without-the-ui

### REQ-07.2.2 Describe what findings contain

The system shall publish a versioned description of what an exported or retrieved finding
contains.

- **Acceptance:** Every export and retrieval names the description version it follows, and its findings conform to it.
- **Priority:** Should
- **Source:** NEW

### REQ-07.2.3 Tell tools when findings change

The system shall tell a connected program when the findings of a conversation are produced or
corrected.

- **Acceptance:** A connected program is told of new findings on a reference conversation, and of a correction to one, without asking.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

## UC-07.3 Work on a project with colleagues

- **Actor:** Researcher
- **Goal:** Review, correct, and discuss findings with colleagues in the same project.
- **Outcome:** Colleagues see the same current analysis, no one's work is lost to someone else's, and discussion stays attached to the findings it concerns.

### REQ-07.3.1 Share a project

The system shall let a project's owner give colleagues access to it, and take that access away.

- **Acceptance:** A colleague given access sees the project; after access is withdrawn, they do not.
- **Priority:** Must
- **Source:** UC:collaborate-with-my-team-on-a-corpus; OWNER (OQ-2)

### REQ-07.3.2 Show colleagues' changes promptly

The system shall show a change one person makes to everyone viewing the same project within
TBD seconds, without them asking.

- **Acceptance:** A correction made by one reviewer appears for a second within the target time.
- **Priority:** Should
- **Source:** UC:keep-the-workbench-live

### REQ-07.3.3 Discuss in place

The system shall let people leave notes on a finding or a passage, visible to everyone with
access to the project.

- **Acceptance:** A note left on a finding is seen by a colleague viewing that finding.
- **Priority:** Should
- **Source:** UC:collaborate-with-my-team-on-a-corpus

### REQ-07.3.4 Lose no one's correction

The system shall keep both of two conflicting changes that people make to the same thing at the
same time, for a person to choose between.

- **Acceptance:** When two reviewers change the same finding at once, both changes are kept and shown as a conflict until one is chosen; neither is lost.
- **Priority:** Should
- **Source:** OWNER (OQ-2)

### REQ-07.3.5 Keep notes when the analysis is redone

The system shall keep each note that people left on a finding or passage when the conversation is analyzed
again.

- **Rationale:** Notes are people's work, as corrections are (REQ-05.3.1).
- **Acceptance:** After a new analysis of a reference conversation, every note still stands at the words it was about, also where the finding is gone.
- **Priority:** Must
- **Source:** NEW (moved from design, 2026-12-22)

### REQ-07.3.6 Point a colleague to a place

The system shall let a person hand a colleague a reference to any conversation, passage, or finding that leads
there for as long as it exists.

- **Acceptance:** A reference to a passage, handed on before a new analysis, leads to the same passage after it, for whoever may see it and for nobody else.
- **Priority:** Should
- **Source:** NEW (moved from design, 2026-12-22)

## UC-07.4 Read findings shared with me

- **Actor:** Stakeholder
- **Goal:** Read the findings a researcher shared, with their evidence, without access to the rest of the project.
- **Outcome:** The shared findings, their evidence, and how current they are, and nothing else.

### REQ-07.4.1 Share chosen findings for reading

The system shall let a researcher share chosen findings with a person outside the project, who
can then read those findings and their evidence and nothing else of it.

- **Acceptance:** A stakeholder given a set of reference findings reads each with its evidence and cannot reach any other finding or conversation of the project.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

### REQ-07.4.2 Date what is shared

The system shall show, with shared findings, when the analysis was done, which findings a
person reviewed, and whether they have changed since they were shared.

- **Acceptance:** After a shared finding is corrected, the stakeholder sees that it changed and when.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

### REQ-07.4.3 End what is shared

The system shall end the reading of shared findings when the researcher says so, or on a date set when they
were shared.

- **Rationale:** What is shared without an end goes on being open after everyone has forgotten it.
- **Acceptance:** After either, the next attempt to read is refused.
- **Priority:** Must
- **Source:** NEW (moved from design, 2026-12-22)
