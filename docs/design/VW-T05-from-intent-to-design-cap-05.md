# VW-T05 From intent to design, CAP-05

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-05
- **Concern:** Which design requirements meet each requirement of "Correct and curate".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-05.1.1:
    title: "Change, reject, or add findings"
    satisfied_by:
      DR-CORR-002:
        title: Take all three finding corrections
        record: EL-CORR
      DR-WFIX-001:
        title: Correct in place
        record: EL-WFIX
  REQ-05.1.2:
    title: Require evidence for added findings
    satisfied_by:
      DR-GROUND-004:
        title: Hold people to the same rule
        record: EL-GROUND
  REQ-05.2.1:
    title: Rename and reattribute speakers
    satisfied_by:
      DR-CORR-003:
        title: Take structure corrections
        record: EL-CORR
      DR-PIPE-002:
        title: Work on the corrected conversation
        record: EL-PIPE
      DR-WFIX-002:
        title: Correct structure in place
        record: EL-WFIX
  REQ-05.2.2:
    title: "Fix turns, statements, and segments"
    satisfied_by:
      DR-CORR-003:
        title: Take structure corrections
        record: EL-CORR
      DR-WFIX-002:
        title: Correct structure in place
        record: EL-WFIX
  REQ-05.2.3:
    title: Fix transcription errors without losing the original
    satisfied_by:
      DR-COMP-005:
        title: Show corrected wording beside the original
        record: EL-COMP
      DR-CORR-003:
        title: Take structure corrections
        record: EL-CORR
      DR-PIPE-002:
        title: Work on the corrected conversation
        record: EL-PIPE
      DR-QUOTE-003:
        title: Find corrected words at their original place
        record: EL-QUOTE
      DR-WFIX-002:
        title: Correct structure in place
        record: EL-WFIX
      DR-WREAD-003:
        title: Show the text as it was
        record: EL-WREAD
      DR-EVID-001:
        title: Quote the original
        record: DA-EVID
  REQ-05.2.4:
    title: Exclude passages from analysis
    satisfied_by:
      DR-COMP-004:
        title: Leave excluded passages out
        record: EL-COMP
      DR-CORR-003:
        title: Take structure corrections
        record: EL-CORR
      DR-EXT-010:
        title: Leave out excluded passages
        record: EL-EXT
      DR-MEANING-010:
        title: Leave out excluded passages
        record: EL-MEANING
      DR-WFIX-002:
        title: Correct structure in place
        record: EL-WFIX
  REQ-05.3.1:
    title: Corrections survive re-analysis
    satisfied_by:
      DR-ANCHOR-001:
        title: Match by what was said
        record: EL-ANCHOR
  REQ-05.3.2:
    title: Anchor corrections to what was said
    satisfied_by:
      DR-CORR-001:
        title: Tie each correction to the words
        record: EL-CORR
      DR-FIX-001:
        title: Stand without the finding
        record: DA-FIX
  REQ-05.3.3:
    title: Flag corrections that no longer fit
    satisfied_by:
      DR-ANCHOR-002:
        title: Hand over what does not fit
        record: EL-ANCHOR
      DR-REVIEW-002:
        title: Queue what does not fit
        record: EL-REVIEW
      DR-WDESK-001:
        title: Settle an item with its words in view
        record: EL-WDESK
      DR-FIXES-001:
        title: Lose none without a person
        record: SM-FIXES
  REQ-05.3.4:
    title: "People's corrections win"
    satisfied_by:
      DR-COMP-001:
        title: Let corrections win
        record: EL-COMP
      DR-SYS-004:
        title: "Let people's input win"
        record: EL-SYS
        satisfied_by:
          DR-CUR-001:
            title: Keep one path to the current analysis
            record: EL-CUR
            satisfied_by:
              DR-CURRENT-001:
                title: Give one version throughout
                record: IF-CURRENT
                satisfied_by:
                  DR-LINKED-001:
                    title: Answer from one moment
                    record: IF-LINKED
          DR-THEME-003:
            title: "Keep people's grouping"
            record: EL-THEME
          DR-FIXES-001:
            title: Lose none without a person
            record: SM-FIXES
          DR-MATCHES-001:
            title: Never cross a person
            record: SM-MATCHES
  REQ-05.4.1:
    title: Record every change
    satisfied_by:
      DR-CORR-004:
        title: "Log who, what, when, and why"
        record: EL-CORR
      DR-LASTING-002:
        title: Only add to the log
        record: EL-LASTING
        satisfied_by:
          DR-RECS-002:
            title: Separate the right to remove
            record: IF-RECS
      DR-LASTING-004:
        title: Number entries without a gap
        record: EL-LASTING
      DR-STORE-002:
        title: Make a change by one entry
        record: EL-STORE
        satisfied_by:
          DR-FOLLOW-001:
            title: Tell what the log says
            record: EL-FOLLOW
          DR-LASTING-006:
            title: Take nothing half-written for true
            record: EL-LASTING
          DR-SNAP-001:
            title: Copy what the entries name
            record: IF-SNAP
      DR-WFIX-003:
        title: Show history and undo
        record: EL-WFIX
  REQ-05.4.2:
    title: Undo a change
    satisfied_by:
      DR-CORR-005:
        title: Undo by adding
        record: EL-CORR
      DR-CORR-012:
        title: Tell one history of people and methods
        record: EL-CORR
      DR-WFIX-003:
        title: Show history and undo
        record: EL-WFIX
  REQ-05.4.3:
    title: Show the state at a past time
    satisfied_by:
      DR-BACKUP-005:
        title: Copy the results people have seen
        record: EL-BACKUP
      DR-COMP-003:
        title: Compose a past moment
        record: EL-COMP
      DR-OPENED-005:
        title: Lay changes over results in the order asked
        record: EL-OPENED
      DR-PRODUCED-003:
        title: Keep results people have seen
        record: EL-PRODUCED
  REQ-05.5.1:
    title: "Keep the history of each statement's context"
    satisfied_by:
      DR-CORR-012:
        title: Tell one history of people and methods
        record: EL-CORR
      DR-STEPS-009:
        title: Write down what a method changed
        record: EL-STEPS
      DR-WREAD-004:
        title: Show how each statement is understood
        record: EL-WREAD
      DR-CTX-001:
        title: Change one part at a time
        record: DA-CTX
  REQ-05.5.2:
    title: "Correct one part of a statement's context"
    satisfied_by:
      DR-CORR-010:
        title: Correct one part of a context
        record: EL-CORR
      DR-WFIX-005:
        title: Say what a change will touch
        record: EL-WFIX
      DR-CTX-001:
        title: Change one part at a time
        record: DA-CTX
  REQ-05.5.3:
    title: Show what a change touches
    satisfied_by:
      DR-EXT-012:
        title: Rest on statements and what they do
        record: EL-EXT
      DR-IMPACT-001:
        title: Find everything that rests on it
        record: EL-IMPACT
      DR-IMPACT-002:
        title: Mark for another look
        record: EL-IMPACT
      DR-REVIEW-004:
        title: Queue the doubts that matter
        record: EL-REVIEW
      DR-WFIX-005:
        title: Say what a change will touch
        record: EL-WFIX
  REQ-05.5.4:
    title: Keep history through a new division
    satisfied_by:
      DR-CORR-011:
        title: Carry a past through a new division
        record: EL-CORR
      DR-SPLIT-002:
        title: Keep numbers for good
        record: EL-SPLIT
standalone: {}
```
<!-- end map -->
