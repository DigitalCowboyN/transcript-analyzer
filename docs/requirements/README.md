# Requirements: capabilities → use cases → requirements

This is the solution-agnostic layer. It says what the system must let people do and what must
be true of it, and commits to nothing about how. Design comes later and traces back to it.

Status: **first draft** (December 2026), extracted from the `interview_analyzer_chaining`
project and a review of it. Everything here is proposed until reviewed.

## Levels

| Level | ID | What it says |
| --- | --- | --- |
| Capability | `CAP-NN` | A lasting ability the system provides, and why it matters |
| Use case | `UC-NN.N` | One actor's goal within a capability, and the outcome that ends it |
| Requirement | `REQ-NN.N.N` | One verifiable "shall" statement the use case needs |

The solution-specific levels come next, in design. Each item there names the requirements it
satisfies (`Satisfies: REQ-…`), so every design choice traces back to a need:

| Level (later) | ID | What it says |
| --- | --- | --- |
| System requirement | `SR-NNN` | What the chosen system must do, in its own terms |
| Software component requirement | `CR-<component>-NNN` | What one component must do |
| Architecture decision | `ADR-NNNN` | A design decision, its reasons, and the alternatives |

## Rules

- **Solution-agnostic.** Name no technology, storage, format, interface, or algorithm. "The
  system shall cite the passage a finding rests on" is a requirement; how it cites is design.
  `python -m tools.requirements check` rejects a list of solution terms (`Source` lines are
  exempt, since they point at the old implementation).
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
| Team lead | Needs a specific shape of output from conversations, such as minutes |
| Stakeholder | Relies on findings someone else produced |
| Integrator | Connects another tool to the findings |
| Owner | Runs the system and answers for its quality, cost, and data |
| Participant | A person whose words are in a conversation; never a user, always affected |

## Terms

| Term | Meaning |
| --- | --- |
| Conversation | One recorded exchange between people: interview, meeting, focus group |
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
| Method | Whatever produces findings automatically, with its version |
| Reference set | Conversations with hand-checked answers, used to measure methods |

## Source key

`README`, `ADR-NNNN`, `UC:<slug>`, `CAP:<slug>`, `ROADMAP`, and `spec` refer to the
`interview_analyzer_chaining` repository (its README, decision records, `docs/use-cases/`,
`docs/capabilities/`, `docs/ROADMAP.md`, and design specs). `MANIFEST` is
`data/samples/MANIFEST.md`. `EVAL` is something learned writing the reference answers in
`evals/extraction/gold/`. `NOTES` is `docs/rebuild-notes.md`. `NEW` is a gap found in review,
with no source in the old project.

## Open questions

| ID | Question | Affects |
| --- | --- | --- |
| OQ-1 | Are audio recordings an input, or only transcripts? | UC-01.4 |
| OQ-2 | One researcher, or teams sharing projects? | UC-07.3, CAP-09 |
| OQ-3 | Which languages must be supported? | CAP-01, CAP-02, CAP-03 |
| OQ-4 | Targets: accuracy per finding type, speaker attribution, time, cost, project size | every TBD |
| OQ-5 | Which outside services may process conversation content, and how long is it kept? | CAP-09 |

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

`python -m tools.requirements tree` prints the whole decomposition.
