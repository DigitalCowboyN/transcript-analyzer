# CAP-10 Operate dependably

**Intent.** Keep analysis timely, affordable, recoverable, and reproducible, and make its state
visible, so researchers can rely on it and the owner can run it without guessing.

**Sources.** UC:notify-me-when-my-analysis-is-ready; UC:diagnose-a-stalled-analysis;
UC:survive-a-provider-outage; UC:trust-the-event-record; ADR-0010; NOTES (cost); OWNER (OQ-5:
production depends on outside services).

## UC-10.1 Know when analysis is done

- **Actor:** Researcher
- **Goal:** Start analysis, step away, and find out when it finishes or fails.
- **Outcome:** The researcher is told when analysis finishes or fails, and can see its progress meanwhile.

### REQ-10.1.1 Report progress

The system shall show, for each conversation being analyzed, how far analysis has progressed.

- **Acceptance:** While a reference conversation is analyzed, its progress can be seen and advances until completion.
- **Priority:** Should
- **Source:** UC:keep-the-workbench-live

### REQ-10.1.2 Tell the researcher when it ends

The system shall tell the researcher when analysis they started finishes or fails, even if they
are no longer watching it.

- **Acceptance:** A researcher who started analysis and left is told of its completion, and of a failure, with the reason.
- **Priority:** Should
- **Source:** UC:notify-me-when-my-analysis-is-ready

### REQ-10.1.3 Finish in reasonable time

The system shall complete analysis of a conversation of TBD length within TBD minutes.

- **Acceptance:** Every reference conversation is analyzed within the target time.
- **Priority:** Should
- **Source:** NOTES (the old design made about 1,450 calls for one interview)

### REQ-10.1.4 Handle large projects

The system shall keep searching, filtering, and answering within TBD seconds for projects of up
to TBD conversations.

- **Acceptance:** On a project of the target size, each of the three finishes within the target time.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

## UC-10.2 Find out why analysis stalled

- **Actor:** Owner
- **Goal:** See where a stuck conversation is and why, and get it moving.
- **Outcome:** The stage and reason are visible, and the work resumes without redoing what finished.

### REQ-10.2.1 Show stage and reason

The system shall show, for any conversation, which stage of analysis it is in and, if it has
stopped, why.

- **Acceptance:** For a conversation stopped deliberately mid-analysis, the stage and reason can be seen without the owner examining the system's internals.
- **Priority:** Should
- **Source:** UC:diagnose-a-stalled-analysis

### REQ-10.2.2 Resume without redoing work

The system shall let failed or interrupted analysis resume without repeating the parts that
completed.

- **Acceptance:** After an interruption, resuming finishes the analysis and repeats none of the completed parts.
- **Priority:** Should
- **Source:** UC:diagnose-a-stalled-analysis

## UC-10.3 Keep working when an outside service fails

- **Actor:** Owner
- **Goal:** Avoid stalled work when an outside service the system depends on is down.
- **Outcome:** Analysis continues on a measured alternative or waits and resumes, and nothing is lost either way.

### REQ-10.3.1 Lose nothing in an outage

The system shall keep all accepted conversations and corrections, and all completed analysis,
when an outside service it depends on fails.

- **Acceptance:** Making an outside service unavailable mid-analysis loses no accepted conversation, correction, or completed finding.
- **Priority:** Must
- **Source:** UC:survive-a-provider-outage

### REQ-10.3.2 Fall back only to measured methods

When the method in use is unavailable, the system shall continue only with an alternative
method that has been scored on the reference set, recording the substitution in each finding's
provenance.

- **Rationale:** An untested fallback quietly lowers quality; the old project failed over without measuring the alternatives.
- **Acceptance:** Findings produced during an outage name the alternative method, and that method has a score on record.
- **Priority:** Should
- **Source:** ADR-0010; NOTES

### REQ-10.3.3 Say what is missing

The system shall say, with each result it could produce only in part, which part is missing and why.

- **Rationale:** Findings that are missing look the same as nothing to find.
- **Acceptance:** With an outside service failing for part of a reference conversation, the result names that part.
- **Priority:** Must
- **Source:** NEW (moved from design, 2026-12-22)

## UC-10.4 Know and control cost

- **Actor:** Owner
- **Goal:** Know what analysis costs and keep it within a budget.
- **Outcome:** Cost is reported, estimated in advance, and held to a limit.

### REQ-10.4.1 Report cost

The system shall report the cost of analysis per conversation, per lens, and per project.

- **Acceptance:** After analyzing the reference set, cost is reported at each of the three levels, and the levels add up.
- **Priority:** Should
- **Source:** NOTES

### REQ-10.4.2 Estimate before running

The system shall estimate the cost of analysis before it starts.

- **Acceptance:** On the reference set, estimates are within TBD% of actual cost.
- **Priority:** Could
- **Source:** NEW

### REQ-10.4.3 Enforce a spending limit

The system shall stop starting new analysis once a spending limit set by the owner is reached,
and say so.

- **Acceptance:** With a limit below the reference set's cost, analysis stops at the limit and reports why.
- **Priority:** Could
- **Source:** NEW

## UC-10.5 Reproduce and rebuild results

- **Actor:** Owner
- **Goal:** Rebuild all findings from what is kept, and explain any result after the fact.
- **Outcome:** Everything the system produced can be regenerated from the originals, context, lens definitions, and corrections.

### REQ-10.5.1 Separate what is kept from what is produced

The system shall keep originals, conversation context, lens definitions, and corrections as
lasting records, and treat everything it produces from them as replaceable.

- **Rationale:** Only people's input is irreplaceable; produced output should be cheap to discard and remake when methods improve.
- **Acceptance:** Discarding all produced findings and rebuilding them leaves every original, context record, lens, and correction unchanged, and every correction still applied.
- **Priority:** Must
- **Source:** NOTES (separate durable data from regenerable output); ADR-0006

### REQ-10.5.2 Record enough to re-run

The system shall record, for every analysis, the inputs, lens definition, and method version
used, so the same analysis can be run again.

- **Acceptance:** For any finding, the analysis that produced it can be run again from the record.
- **Priority:** Should
- **Source:** UC:trust-the-event-record

### REQ-10.5.3 Recover the lasting records

The system shall be able to restore originals, conversation context, lens definitions, and
corrections after a failure, losing no more than the last TBD of work.

- **Acceptance:** After a simulated loss, a reference project is restored with every lasting record up to the target point.
- **Priority:** Should
- **Source:** NEW (intent review, 2026-12-20)

### REQ-10.5.4 Keep it readable without the system

The system shall keep originals, corrections, histories, and results in a form that people and other programs can read
without it.

- **Rationale:** What people gave has to outlive the system.
- **Acceptance:** With the system taken away, a person finds a reference original, a correction to it, and its reason with common tools.
- **Priority:** Must
- **Source:** NEW (moved from design, 2026-12-22)
