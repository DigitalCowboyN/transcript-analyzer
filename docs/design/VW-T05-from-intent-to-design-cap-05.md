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
    title: Fix turns and segments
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
      DR-STORE-002:
        title: Make a change and its record together
        record: EL-STORE
        satisfied_by:
          DR-OUTBOX-001:
            title: Record it with the change
            record: EL-OUTBOX
          DR-SNAP-001:
            title: Copy one moment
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
      DR-PRODUCED-003:
        title: Keep results people have seen
        record: EL-PRODUCED
standalone: {}
```
<!-- end map -->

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
    title: Fix turns and segments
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
      DR-STORE-002:
        title: Make a change and its record together
        record: EL-STORE
        satisfied_by:
          DR-OUTBOX-001:
            title: Record it with the change
            record: EL-OUTBOX
          DR-SNAP-001:
            title: Copy one moment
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
      DR-PRODUCED-003:
        title: Keep results people have seen
        record: EL-PRODUCED
standalone: {}
```
<!-- end map -->
