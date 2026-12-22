# VW-T13 From intent to design, CAP-13

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-13
- **Concern:** Which design requirements meet each requirement of "Answer new kinds of questions".

## Map

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-13.1.1:
    title: Show who agreed and who did not
    satisfied_by:
      DR-LENS-011:
        title: Provide what shows how people dealt with one another
        record: EL-LENS
  REQ-13.1.2:
    title: Lay out the arguments
    satisfied_by:
      DR-LENS-011:
        title: Provide what shows how people dealt with one another
        record: EL-LENS
  REQ-13.1.3:
    title: Find what was left open
    satisfied_by:
      DR-LENS-011:
        title: Provide what shows how people dealt with one another
        record: EL-LENS
  REQ-13.1.4:
    title: Show how strongly something was felt
    satisfied_by:
      DR-LENS-011:
        title: Provide what shows how people dealt with one another
        record: EL-LENS
  REQ-13.1.5:
    title: Show how each person took part
    satisfied_by:
      DR-COUNT-001:
        title: Count what is there
        record: EL-COUNT
  REQ-13.1.6:
    title: Judge how an interview was led
    satisfied_by:
      DR-LENS-011:
        title: Provide what shows how people dealt with one another
        record: EL-LENS
  REQ-13.2.1:
    title: Follow a promise to its end
    satisfied_by:
      DR-LENS-012:
        title: Provide what follows things over time
        record: EL-LENS
  REQ-13.2.2:
    title: Follow a decision
    satisfied_by:
      DR-LENS-012:
        title: Provide what follows things over time
        record: EL-LENS
  REQ-13.2.3:
    title: Show what is rising and what is fading
    satisfied_by:
      DR-COUNT-002:
        title: Follow a theme over time
        record: EL-COUNT
  REQ-13.2.4:
    title: Show a change of mind
    satisfied_by:
      DR-LENS-012:
        title: Provide what follows things over time
        record: EL-LENS
  REQ-13.3.1:
    title: Compare groups
    satisfied_by:
      DR-LENS-013:
        title: Provide what compares and weighs
        record: EL-LENS
  REQ-13.3.2:
    title: Draw a profile of a group
    satisfied_by:
      DR-LENS-013:
        title: Provide what compares and weighs
        record: EL-LENS
      DR-STUDY-004:
        title: Say what it rests on
        record: EL-STUDY
  REQ-13.3.3:
    title: Rank needs
    satisfied_by:
      DR-COUNT-001:
        title: Count what is there
        record: EL-COUNT
      DR-LENS-013:
        title: Provide what compares and weighs
        record: EL-LENS
  REQ-13.3.4:
    title: Weigh an assumption
    satisfied_by:
      DR-LENS-013:
        title: Provide what compares and weighs
        record: EL-LENS
      DR-STUDY-004:
        title: Say what it rests on
        record: EL-STUDY
  REQ-13.3.5:
    title: Lay out an experience step by step
    satisfied_by:
      DR-LENS-013:
        title: Provide what compares and weighs
        record: EL-LENS
  REQ-13.3.6:
    title: Say when more conversations add nothing
    satisfied_by:
      DR-COUNT-003:
        title: Show what each conversation added
        record: EL-COUNT
  REQ-13.4.1:
    title: Define an analysis by describing it
    satisfied_by:
      DR-LENS-009:
        title: Describe an analysis at any level
        record: EL-LENS
      DR-STUDY-001:
        title: Follow the description
        record: EL-STUDY
  REQ-13.4.2:
    title: Build one analysis on another
    satisfied_by:
      DR-STUDY-002:
        title: Build on other results
        record: EL-STUDY
  REQ-13.4.3:
    title: Run it when it is wanted
    satisfied_by:
      DR-LENS-009:
        title: Describe an analysis at any level
        record: EL-LENS
      DR-STEPS-010:
        title: Run it when it is wanted
        record: EL-STEPS
  REQ-13.4.4:
    title: Hold every analysis to the same rules
    satisfied_by:
      DR-GOLD-005:
        title: Hold answers for the rest
        record: EL-GOLD
      DR-SCORER-004:
        title: Score statements and analyses
        record: EL-SCORER
      DR-STUDY-003:
        title: Prove like a lens
        record: EL-STUDY
  REQ-13.4.6:
    title: Begin with an example
    satisfied_by:
      DR-LENS-017:
        title: Draw up a description from passages
        record: EL-LENS
      DR-WLENS-004:
        title: Begin at a passage
        record: EL-WLENS
  REQ-13.4.7:
    title: Say what already looks for it
    satisfied_by:
      DR-LENS-018:
        title: Name what comes close
        record: EL-LENS
      DR-WLENS-004:
        title: Begin at a passage
        record: EL-WLENS
  REQ-13.5.1:
    title: Choose which ones
    satisfied_by:
      DR-STEPS-015:
        title: Fix the list at the start
        record: EL-STEPS
      DR-WLENS-003:
        title: Choose past conversations
        record: EL-WLENS
  REQ-13.5.2:
    title: Show what it takes before it starts
    satisfied_by:
      DR-COST-004:
        title: Estimate a look-through
        record: EL-COST
      DR-WLENS-003:
        title: Choose past conversations
        record: EL-WLENS
  REQ-13.5.3:
    title: "Choose past, coming, or both"
    satisfied_by:
      DR-STEPS-010:
        title: Run it when it is wanted
        record: EL-STEPS
      DR-STEPS-015:
        title: Fix the list at the start
        record: EL-STEPS
      DR-WLENS-003:
        title: Choose past conversations
        record: EL-WLENS
  REQ-13.5.4:
    title: "Begin with a few, then widen"
    satisfied_by:
      DR-STEPS-016:
        title: Widen without repeating
        record: EL-STEPS
      DR-WLENS-005:
        title: Have the first results judged
        record: EL-WLENS
  REQ-13.5.5:
    title: Show where it has and has not looked
    satisfied_by:
      DR-STEPS-017:
        title: Know where each analysis has looked
        record: EL-STEPS
      DR-WLENS-006:
        title: Show where it has looked
        record: EL-WLENS
      DR-SWEEP-001:
        title: Name what it came to
        record: DA-SWEEP
      DR-THROUGH-001:
        title: End with an answer for each
        record: SM-THROUGH
  REQ-13.5.6:
    title: Count only where it has looked
    satisfied_by:
      DR-COUNT-006:
        title: Count only where someone has looked
        record: EL-COUNT
      DR-STEPS-017:
        title: Know where each analysis has looked
        record: EL-STEPS
  REQ-13.5.7:
    title: Use it while it is under way
    satisfied_by:
      DR-STEPS-018:
        title: Give each when it is done
        record: EL-STEPS
  REQ-13.5.8:
    title: "Let the day's work go first"
    satisfied_by:
      DR-QUEUE-003:
        title: Put the past behind the present
        record: EL-QUEUE
  REQ-13.5.9:
    title: Add to artifacts together
    satisfied_by:
      DR-ARTIF-010:
        title: Hold what the past brings
        record: EL-ARTIF
  REQ-13.5.10:
    title: Bring it up to a new version
    satisfied_by:
      DR-STEPS-019:
        title: Compare with the version before
        record: EL-STEPS
      DR-WLENS-006:
        title: Show where it has looked
        record: EL-WLENS
  REQ-13.5.11:
    title: Take it back
    satisfied_by:
      DR-CORR-015:
        title: Take back a look-through
        record: EL-CORR
standalone: {}
```
<!-- end map -->
