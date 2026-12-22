# CAP-04 Ground and qualify findings

**Intent.** Make every finding checkable: show exactly what was said that supports it, how sure
the system is, and how it was produced, so people can trust findings without re-reading whole
conversations and can see where to look first.

**Sources.** README ("every insight traceable to the exact words that produced it"); ADR-0006;
CAP:extract-insights-via-lenses (grounding check); NOTES; EVAL.

## UC-04.1 Verify a finding against what was said

- **Actor:** Reviewer
- **Goal:** Check a finding against the words it came from, without searching the transcript.
- **Outcome:** The reviewer sees the exact supporting passages in context and can judge the finding.

### REQ-04.1.1 Every finding carries evidence

The system shall attach to every finding at least one passage of evidence quoted exactly from
its conversation.

- **Acceptance:** On the reference conversations, every finding has evidence, and every piece of evidence is found word for word in the original (the grounded rate is 100%).
- **Priority:** Must
- **Source:** README; NOTES (every item carries verbatim quotes)

### REQ-04.1.2 Refuse ungrounded findings

The system shall not present as a finding anything whose evidence cannot be found in the
conversation.

- **Rationale:** Invented support is worse than no finding: it looks checked.
- **Acceptance:** A candidate finding with evidence that does not appear in the original is dropped or held for review, never presented as a finding.
- **Priority:** Must
- **Source:** CAP:extract-insights-via-lenses (grounding check); EVAL

### REQ-04.1.3 Show evidence in context

The system shall show each piece of evidence at its place in the conversation, with its speaker
and the passages around it.

- **Acceptance:** From any finding, a reviewer reaches the evidence's location, speaker, and surrounding turns in one step.
- **Priority:** Should
- **Source:** UC:structure-the-raw-transcript

### REQ-04.1.4 Keep evidence minimal

The system shall keep each piece of evidence to the passage that supports the finding, not the
whole turn or conversation around it.

- **Rationale:** Evidence that is too long hides what matters and makes almost anything look grounded.
- **Acceptance:** On the reference conversations, no piece of evidence exceeds TBD words, and every piece is credited by the reference scorer, which refuses overlong quotes.
- **Priority:** Should
- **Source:** EVAL (quote length limits)

## UC-04.2 Know how sure the system is

- **Actor:** Reviewer
- **Goal:** Spend review time where the system is least sure.
- **Outcome:** Findings carry a confidence, and the uncertain ones are reviewed first.

### REQ-04.2.1 State a confidence

The system shall give every finding and every inferred attribution a confidence.

- **Acceptance:** Every finding and inferred attribution has a confidence.
- **Priority:** Must
- **Source:** README; CAP:infer-speakers

### REQ-04.2.2 Confidence means something

The system shall give confidences that track how often findings are actually right.

- **Rationale:** A confidence nobody can rely on is noise.
- **Acceptance:** On the reference set, findings in a higher confidence band are correct more often than those in a lower band, by a margin TBD.
- **Priority:** Should
- **Source:** NEW

### REQ-04.2.3 Queue uncertain items for review

The system shall gather the findings, attributions, and identity matches it is least sure of
into a queue for people to review, below a threshold the owner can set.

- **Acceptance:** Lowering the threshold shortens the queue; every item below it appears in the queue; reviewing an item removes it.
- **Priority:** Should
- **Source:** ADR-0011 (deterministic-plus-review)

### REQ-04.2.4 Say when a confidence is unproven

The system shall mark a confidence that rests on too few checked results of the same sort.

- **Rationale:** A number with nothing behind it looks the same as one that was earned.
- **Acceptance:** Findings of a type that nobody has checked yet carry the mark, and lose it once enough of them have been checked.
- **Priority:** Should
- **Source:** NEW (moved from design, 2026-12-22)

## UC-04.3 Know how a finding was produced

- **Actor:** Stakeholder
- **Goal:** Know whether a finding came from a person or from the system, and from which version of what.
- **Outcome:** Every finding shows its origin.

### REQ-04.3.1 Record provenance

The system shall record for every finding the conversation, the lens, the method and its
version, and the time it was produced.

- **Acceptance:** For any finding, all four can be retrieved.
- **Priority:** Must
- **Source:** README (traceable insight); NOTES

### REQ-04.3.2 Tell people's findings from the system's

The system shall distinguish findings people made or changed from findings the system produced
and nobody has reviewed.

- **Acceptance:** Every finding is shown as system-produced, reviewed, corrected, or added by a person.
- **Priority:** Must
- **Source:** UC:correct-what-the-system-got-wrong
