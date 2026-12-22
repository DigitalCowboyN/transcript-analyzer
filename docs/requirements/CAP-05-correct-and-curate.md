# CAP-05 Correct and curate

**Intent.** Let people fix what the system got wrong, and make those fixes last: they survive
re-analysis and method changes, and they leave a history. The analysis gets better as people
learn instead of being redone by hand.

**Sources.** UC:correct-what-the-system-got-wrong; UC:revisit-a-past-extraction;
CAP:correct-the-analysis; CAP:edit-text; CAP:rename-reattribute-speakers; CAP:remove-segments;
CAP:override-lens-items; CAP:correct-resolution; ADR-0006; NOTES (anchor corrections to quotes).

## UC-05.1 Correct a finding

- **Actor:** Reviewer
- **Goal:** Fix a wrong finding, remove an invented one, or add one the system missed.
- **Outcome:** The finding reads as the reviewer left it, and the change is on record.

### REQ-05.1.1 Change, reject, or add findings

The system shall let a reviewer change a finding's content or attributes, reject a finding,
and add a finding the system missed, with its evidence.

- **Acceptance:** Each of the three can be done on a reference conversation, and the result appears in every output that includes the finding.
- **Priority:** Must
- **Source:** CAP:override-lens-items; UC:correct-what-the-system-got-wrong

### REQ-05.1.2 Require evidence for added findings

The system shall require a finding a person adds to carry evidence from the conversation, as
for system findings.

- **Acceptance:** A finding without evidence that appears in the original cannot be added.
- **Priority:** Should
- **Source:** NEW (consistency with REQ-04.1.1)

## UC-05.2 Correct the conversation's structure

- **Actor:** Reviewer
- **Goal:** Fix wrong speaker attributions, speaker names, turn boundaries, or topic segments.
- **Outcome:** The structure is right, and findings that depend on it reflect the fix.

### REQ-05.2.1 Rename and reattribute speakers

The system shall let a reviewer rename a speaker throughout a conversation and reattribute any
passage to a different speaker.

- **Acceptance:** After renaming, the new name appears everywhere in the conversation; after reattributing, the passage and its findings carry the new speaker.
- **Priority:** Must
- **Source:** CAP:rename-reattribute-speakers

### REQ-05.2.2 Fix turns, statements, and segments

The system shall let a reviewer merge, split, and relabel turns, statements, and topic segments.

- **Acceptance:** Each operation can be done and undone on a reference conversation.
- **Priority:** Should
- **Source:** CAP:correct-the-analysis; CAP:remove-segments

### REQ-05.2.3 Fix transcription errors without losing the original

The system shall let a reviewer correct the wording of a passage that was transcribed wrongly,
while keeping the original wording.

- **Acceptance:** After a fix, the corrected wording is used from then on, and the original wording is still retrievable.
- **Priority:** Could
- **Source:** CAP:edit-text; ADR-0006

### REQ-05.2.4 Exclude passages from analysis

The system shall let a reviewer exclude passages, such as small talk or off-the-record remarks,
from analysis without deleting them.

- **Acceptance:** Excluded passages produce no findings and appear in no output, and they can be included again.
- **Priority:** Should
- **Source:** CAP:remove-segments

## UC-05.3 Keep corrections when the analysis is redone

- **Actor:** Researcher
- **Goal:** Re-analyze with a better method or a changed lens without losing corrections.
- **Outcome:** Every correction still applies after re-analysis, or is shown to the researcher as needing attention.

### REQ-05.3.1 Corrections survive re-analysis

The system shall keep applying a correction after the conversation is analyzed again, whatever
method or version produces the new findings.

- **Rationale:** Corrections tied to the system's own identifiers die when its output changes; the old project keyed corrections that way, so reordered findings or a new method left them pointing at nothing.
- **Acceptance:** Correct findings on a reference conversation, re-analyze it with a different method, and every correction is still applied.
- **Priority:** Must
- **Source:** NOTES (anchor corrections to quotes); CAP:override-lens-items

### REQ-05.3.2 Anchor corrections to what was said

The system shall attach each correction to the passage of the conversation it concerns, rather
than to anything the system produced.

- **Acceptance:** A correction can be found from its passage, and the passage can be found from the correction, with no reference to the system's output.
- **Priority:** Must
- **Source:** NOTES

### REQ-05.3.3 Flag corrections that no longer fit

The system shall flag for review, never drop silently, any correction it cannot apply after
re-analysis.

- **Acceptance:** When re-analysis no longer finds what a correction concerns, the correction appears in the review queue with the reason.
- **Priority:** Must
- **Source:** NEW

### REQ-05.3.4 People's corrections win

The system shall never overwrite a correction a person made with output it produced itself.

- **Acceptance:** No re-analysis, of any kind, changes a corrected finding or structure without a person's action.
- **Priority:** Must
- **Source:** NOTES (never overwrite human corrections); ADR-0006

## UC-05.4 See the history of the analysis

- **Actor:** Reviewer
- **Goal:** See what changed, who changed it, and why, and undo a change.
- **Outcome:** Every change is on record and can be reversed.

### REQ-05.4.1 Record every change

The system shall record every change to findings, to structure, and to what is known about each
statement: what changed, which person or method changed it, when, and the reason, if there is one.

- **Acceptance:** For any finding, turn, or statement, its full change history can be listed.
- **Priority:** Must
- **Source:** UC:correct-what-the-system-got-wrong; UC:trust-the-event-record

### REQ-05.4.2 Undo a change

The system shall let a reviewer undo any change, which becomes another entry in the history.

- **Acceptance:** Undoing a change restores the earlier state, and the history shows both the change and the undo.
- **Priority:** Should
- **Source:** UC:trust-the-event-record

### REQ-05.4.3 Show the state at a past time

The system shall be able to show the analysis of a conversation as it stood at any past time.

- **Acceptance:** The analysis can be shown as it was before a given correction.
- **Priority:** Should
- **Source:** UC:trust-the-event-record; UC:revisit-a-past-extraction

## UC-05.5 Follow one statement through its history

- **Actor:** Reviewer
- **Goal:** See how the understanding of one statement came to be what it is, and put it right where it is wrong.
- **Outcome:** The statement's context as it stands, everything that was added, changed, or removed on the way, and what rests on it.

### REQ-05.5.1 Keep the history of each statement's context

The system shall keep, for each statement, every addition to, change of, and removal from its
context, whether a person or a method made it.

- **Acceptance:** After a statement is analyzed, corrected, and analyzed again by another method, its history lists all three with who or what made each and what stood before.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-05.5.2 Correct one part of a statement's context

The system shall let a reviewer add, change, or remove any single part of a statement's context,
leaving the rest as it was.

- **Acceptance:** On a reference statement, changing only what it responds to leaves its speaker, topic, and everything else as they were, and survives re-analysis.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-05.5.3 Show what a change touches

The system shall name every finding, theme, answer kept, and artifact that rests on a statement
when its context changes, and mark each for another look.

- **Rationale:** If the okay was not a yes, the decision built on it has to be looked at again.
- **Acceptance:** Changing "accepts" to "only listening" on the reply under a reference decision marks the decision and the minutes that hold it.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-05.5.4 Keep history through a new division

The system shall keep a statement's history with its words when statements are split, joined, or
divided anew.

- **Acceptance:** After a corrected statement is split in two, the history of both leads back to it.
- **Priority:** Must
- **Source:** NEW (design review, 2026-12-22)
