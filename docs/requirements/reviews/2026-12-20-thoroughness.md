# Intent review: thoroughness (2026-12-20)

A pass over every capability, use case, and requirement, asking what is missing rather than
what is wrong. New requirements found here carry the source `NEW (intent review, 2026-12-20)`.

## Checklist

| Question | Finding | Added |
| --- | --- | --- |
| Does every actor have the use cases their role implies? | The stakeholder could not read findings shared with them; the participant's consent was nowhere | UC-07.4, UC-09.5 |
| Is every need in a decision record also a requirement? | The hand-off from the audio project (DEC-0003) assumed programs could submit transcripts and that the recording is identified; language plugins (DEC-0001) raised mixed-language conversations | REQ-01.4.4, REQ-01.4.5, REQ-01.4.6, REQ-01.5.5 |
| Can a researcher find what was said? | Search was assumed by REQ-09.3.1 but never required | UC-06.5 |
| Does an integrator learn of changes? | UC-07.2's goal says findings "as they become available", but tools could only ask | REQ-07.2.3 |
| Is every item's life covered? | Lens versions were not kept; whole projects and departing people could not be removed | REQ-03.5.4, REQ-09.3.4, REQ-11.4.3 |
| Is quality measured where methods vary? | Repeated runs of the same method were not compared | REQ-08.1.7 |
| Partial failure and recovery | A partly garbled transcript could only be refused; lasting records had no recovery | REQ-01.1.6, REQ-10.5.3 |
| Scale and access | No size target for search and answers; no requirement for people who rely on assistive technology | REQ-10.1.4, REQ-02.2.3 |

## Decisions recorded

No new decision was needed: nothing in this review chose a solution. DEC-0003 now also names
REQ-01.4.4 and REQ-01.4.5, the requirements its hand-off already served; what was decided is
unchanged. The policies that now check each domain (POL-0001 to POL-0004) use the mechanism
context-engine records as its DEC-0004.

## Considered and not added

- English as standard (REQ-01.5.1) stays in the requirements: it describes the conversations
  people bring, and DEC-0001 records how other languages are added.
- Signing people in and the form of access control are design; REQ-09.1.1 and REQ-07.3.1 state
  the need.

## Still open

- OQ-4: every target number (TBD); OQ-6: retention.
- The accessibility standard to meet (REQ-02.2.3).

## Corrected later the same day

The owner clarified that decisions and policies are domains of their own, and that design has
requirements of its own. The decision records moved to `docs/decisions/` and state what they
apply to; the owner's answers to OQ-1 and OQ-2 became decision records (DEC-0004, DEC-0005);
DEC-0006 to DEC-0009 record the four domains, scopes, policy records, and design documents.
POL-0002 to POL-0004 are retitled for the right domain, and POL-0005 and POL-0006 are new. No
requirement of this project changed: recording design is a need of the tools, not of transcript
analysis.
