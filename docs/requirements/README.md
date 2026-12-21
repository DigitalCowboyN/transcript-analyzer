# Requirements: capabilities → use cases → requirements

This is the solution-agnostic layer. It says what the system must let people do and what must
be true of it, and commits to nothing about how. Design comes later and traces back to it.

Status: **first draft** (December 2026), extracted from the `interview_analyzer_chaining`
project and a review of it, then revised with the owner's answers to the first open questions
(see [answered questions](#answered-questions)). Everything here is proposed until reviewed.

**Every use case and requirement is listed in [INDEX.md](INDEX.md)**, with each requirement's
statement and priority; reviews of the whole set are in [`reviews/`](reviews/). The capability
files below hold the full entries: goals, outcomes,
rationale, acceptance criteria, and sources.

## Boundary

The system starts from transcripts. Turning audio into transcripts is a separate project with
capabilities of its own; it hands this system transcripts like any other source (UC-01.4).

## Levels

| Level | ID | What it says |
| --- | --- | --- |
| Capability | `CAP-NN` | A lasting ability the system provides, and why it matters |
| Use case | `UC-NN.N` | One actor's goal within a capability, and the outcome that ends it |
| Requirement | `REQ-NN.N.N` | One verifiable "shall" statement the use case needs |

This is one of four domains, each a folder of records with its own rules and index:

| Domain | Folder | Holds |
| --- | --- | --- |
| Intent | `docs/requirements/` (here) | What the system must let people do and what must be true of it, with no solution |
| Design | [`docs/design/`](../design/README.md) | The chosen solution, by level (System to Unit) and by aspect (elements, externals, interfaces, data, behavior, deployment, crosscutting concepts, views), with design requirements traced up to what they satisfy |
| Decisions | [`docs/decisions/`](../decisions/README.md) | One record per decision: its context, the choice, the alternatives, the consequences, and what it applies to |
| Policies | [`docs/policies/`](../policies/README.md) | One record per rule: what it applies to, the check that finds violations, whether it warns or blocks, and the decision it rests on |

Intent points at nothing outside itself. Design points up to intent; decisions and policies say
what they apply to, which may be anything in any domain.

## Rules

- **Solution-agnostic.** Capabilities, use cases, and requirements name no technology,
  product, storage, format, interface, or algorithm, and hold no code. "The system shall cite
  the passage a finding rests on" is a requirement; how it cites is design. When an answer or a
  need chooses a solution, the choice goes in a decision record and the requirement stays
  abstract. [POL-0001](../policies/POL-0001-intent-names-no-solution.md) warns on a list of
  solution terms, and no term can be allowed back. Source lines are checked too; only the names
  of the old project's records, such as `CAP:<slug>`, are skipped.
- **Intent stands on its own.** A requirement states its need in its own words and never
  refers to a design record, decision, or policy
  ([POL-0002](../policies/POL-0002-intent-stands-on-its-own.md)). Having a decision is no
  reason to leave a requirement out: every need a decision serves is also a requirement here.
- **One requirement, one testable statement**, using "shall". `Acceptance` says how we would
  know it is met; most point at the reference conversations in `data/samples/`.
- **Undecided numbers are written TBD** and tracked under [open questions](#open-questions).
- **IDs are permanent.** Never renumber. To drop a requirement, add `Status: retired`.
- **Priority is provisional**: Must, Should, or Could.
- **Scope: Open (OQ-n)** on a use case means it depends on an open question.

## Format

```markdown
# CAP-01 Capture conversations
**Intent.** One paragraph: what this capability provides and why.
**Sources.** Where it was extracted from (key below).

## UC-01.1 Add a conversation
- **Actor:** Researcher
- **Goal:** What the actor wants.
- **Outcome:** What is true when the use case succeeds.
- **Scope:** Open (OQ-1)              (optional)

### REQ-01.1.1 Accept transcripts in any labeling state
The system shall …
- **Rationale:** Why.                 (optional)
- **Acceptance:** How we would know it is met.
- **Priority:** Must | Should | Could
- **Source:** Where it came from.
- **Status:** retired                 (optional)
```

## Actors

| Actor | Who |
| --- | --- |
| Researcher | Studies conversations to learn something: user researcher, analyst, journalist |
| Reviewer | Checks and corrects findings (often the researcher) |
| Team lead | Runs a team's shared work: its members, its projects, and the outputs it needs, such as minutes |
| Team member | Belongs to one or more teams, and has personal work of their own besides the team's |
| Stakeholder | Relies on findings someone else produced |
| Integrator | Connects another tool to the findings |
| Owner | Runs the system and answers for its quality, cost, and data |
| Participant | A person whose words are in a conversation; never a user, always affected |

## Terms

| Term | Meaning |
| --- | --- |
| Conversation | One recorded exchange between people, or one person's recorded notes |
| Conversation kind | What a conversation is: personal note, meeting, interview (user or customer), focus group |
| Transcript | The text of a conversation, as received |
| Passage | Any contiguous stretch of a conversation's text |
| Turn | A passage spoken by one speaker without interruption |
| Speaker | Whoever said a passage; may be named, generic ("Speaker 1"), or inferred |
| Finding | One thing extracted from a conversation: a goal, decision, action item, quote, … |
| Finding type | A kind of finding (goal, pain point, decision, …), with a definition |
| Lens | A named set of finding types for one purpose: meeting minutes, participant profile, … |
| Evidence | The passages a finding rests on, quoted exactly |
| Correction | A person's change to a finding or to a conversation's structure |
| Project | A named group of related conversations |
| Space | Where projects live: each person has a personal space, and each team a team space |
| Method | Whatever produces findings automatically, with its version |
| Reference set | Conversations with hand-checked answers, used to measure methods |

## Source key

`README`, `ADR-NNNN`, `UC:<slug>`, `CAP:<slug>`, `ROADMAP`, and `spec` refer to the
`interview_analyzer_chaining` repository (its README, decision records, `docs/use-cases/`,
`docs/capabilities/`, `docs/ROADMAP.md`, and design specs). `MANIFEST` is
`data/samples/MANIFEST.md`. `EVAL` is something learned writing the reference answers in
`evals/extraction/gold/`. `NOTES` is `docs/rebuild-notes.md`. `OWNER` is the owner's answer to
an open question, kept as a decision record (see [answered questions](#answered-questions)). `NEW` is a gap found in review, with
no source in the old project.

## Open questions

| ID | Question | Affects |
| --- | --- | --- |
| OQ-4 | Targets: accuracy per finding type, speaker attribution, time, cost, project size. The owner confirmed these are the targets to set (2026-12-20); the numbers are not set yet. Proposal: set each from the first measured baseline. | every TBD |
| OQ-6 | How long may outside services keep conversation content, and how long does the system keep it? | UC-09.2 |
| OQ-7 | When a participant's words are removed (REQ-09.3.2), may the original of a conversation change, which REQ-01.1.2 forbids while the conversation is kept? Proposal: yes, for a removal and nothing else, and REQ-01.1.2 says so. | UC-09.3, REQ-01.1.2 |
| OQ-8 | When someone loses access to team material, what happens to the notes, findings, and corrections they added to it for themselves (REQ-11.3.2, REQ-11.3.4)? Proposal: they go with the material, since they quote it, after the person is offered them without the quotes. | UC-11.3 |

## Answered questions

The owner answered the first open questions on 2026-12-20. Each answer is a decision, kept as a
record in the [decisions domain](../decisions/INDEX.md) with what it applies to; the
requirements here state only the needs that followed, in their own words.

| ID | Question | Decision |
| --- | --- | --- |
| OQ-1 | Are audio recordings an input, or only transcripts? | [DEC-0004](../decisions/DEC-0004-take-transcripts-audio-is-its-own-project.md); the hand-off from the audio project is [DEC-0003](../decisions/DEC-0003-transcripts-arrive-from-the-separate-audio-project.md) |
| OQ-2 | One researcher, or teams sharing projects? | [DEC-0005](../decisions/DEC-0005-serve-teams-and-the-individuals-in-them.md) |
| OQ-3 | Which languages must be supported? | [DEC-0001](../decisions/DEC-0001-language-support-as-plugins-with-english-built-in.md) |
| OQ-5 | Which outside services may process conversation content? | [DEC-0002](../decisions/DEC-0002-separate-access-to-outside-services-for-testing.md) |

## Capabilities

| ID | Capability |
| --- | --- |
| [CAP-01](CAP-01-capture-conversations.md) | Capture conversations |
| [CAP-02](CAP-02-structure-conversations.md) | Structure conversations |
| [CAP-03](CAP-03-extract-findings.md) | Extract findings |
| [CAP-04](CAP-04-ground-and-qualify-findings.md) | Ground and qualify findings |
| [CAP-05](CAP-05-correct-and-curate.md) | Correct and curate |
| [CAP-06](CAP-06-synthesize-across-conversations.md) | Synthesize across conversations |
| [CAP-07](CAP-07-share-and-hand-off-findings.md) | Share and hand off findings |
| [CAP-08](CAP-08-assure-quality.md) | Assure quality |
| [CAP-09](CAP-09-protect-participants.md) | Protect participants |
| [CAP-10](CAP-10-operate-dependably.md) | Operate dependably |
| [CAP-11](CAP-11-work-as-teams-and-individuals.md) | Work as teams and individuals |

[INDEX.md](INDEX.md) lists every use case and requirement; `python -m tools.requirements tree`
prints the same decomposition as an outline.
