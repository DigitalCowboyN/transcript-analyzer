# VW-T10 From intent to design, CAP-10

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-10
- **Concern:** Which design requirements meet each requirement of "Operate dependably".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-10.1.1:
    title: Report progress
    satisfied_by:
      DR-STEPS-003:
        title: Report progress
        record: EL-STEPS
      DR-WLIB-003:
        title: Show stage and progress
        record: EL-WLIB
  REQ-10.1.2:
    title: Tell the researcher when it ends
    satisfied_by:
      DR-NOTICE-001:
        title: Tell whoever started it
        record: EL-NOTICE
      DR-NOTICE-005:
        title: Go on where it stopped
        record: EL-NOTICE
  REQ-10.1.3:
    title: Finish in reasonable time
    satisfied_by:
      DR-STEPS-006:
        title: Run lenses side by side
        record: EL-STEPS
      DR-SYS-008:
        title: Finish analysis in the target time
        record: EL-SYS
        satisfied_by:
          DR-EXT-001:
            title: Read the whole conversation
            record: EL-EXT
  REQ-10.1.4:
    title: Handle large projects
    satisfied_by:
      DR-ASK-004:
        title: Start answering early
        record: EL-ASK
      DR-INDEX-002:
        title: Keep to the project inside the search
        record: EL-INDEX
      DR-SYS-009:
        title: Stay quick on large projects
        record: EL-SYS
        satisfied_by:
          DR-ASK-004:
            title: Start answering early
            record: EL-ASK
          DR-ASK-005:
            title: Let the model look for itself
            record: EL-ASK
          DR-SVC-002:
            title: Keep requests quick while analysis runs
            record: EL-SVC
            satisfied_by:
              DR-INTAKE-013:
                title: "Leave work behind, not a call"
                record: EL-INTAKE
              DR-APP-004:
                title: Return long work at once
                record: IF-APP
              DR-WORKRT-001:
                title: Add workers without a change
                record: ND-WORKRT
  REQ-10.2.1:
    title: Show stage and reason
    satisfied_by:
      DR-OPS-001:
        title: Let the owner see without looking inside
        record: EL-OPS
      DR-STEPS-004:
        title: Say why it stopped
        record: EL-STEPS
        satisfied_by:
          DR-STEP-001:
            title: Fail in two ways
            record: IF-STEP
          DR-RUNS-001:
            title: Record every change of state
            record: SM-RUNS
      DR-WEB-003:
        title: Say what went wrong
        record: EL-WEB
        satisfied_by:
          DR-APP-001:
            title: Refuse in one form
            record: IF-APP
      DR-WLIB-003:
        title: Show stage and progress
        record: EL-WLIB
      DR-FAILURE-001:
        title: Report all three
        record: CC-FAILURE
  REQ-10.2.2:
    title: Resume without redoing work
    satisfied_by:
      DR-PIPE-001:
        title: Keep steps separate
        record: EL-PIPE
      DR-PRODUCED-002:
        title: Store a step whole or not at all
        record: EL-PRODUCED
      DR-QUEUE-001:
        title: Lose no work
        record: EL-QUEUE
      DR-STEPS-001:
        title: Resume where it stopped
        record: EL-STEPS
      DR-STEPS-002:
        title: Skip what is already made
        record: EL-STEPS
        satisfied_by:
          DR-RECIPE-001:
            title: "Same inputs, same key"
            record: EL-RECIPE
      DR-PROD-002:
        title: Start again by itself
        record: ND-PROD
  REQ-10.3.1:
    title: Lose nothing in an outage
    satisfied_by:
      DR-STEPS-007:
        title: Tell short trouble from lasting trouble
        record: EL-STEPS
        satisfied_by:
          DR-STEP-001:
            title: Fail in two ways
            record: IF-STEP
      DR-SYS-010:
        title: Lose nothing when an outside service fails
        record: EL-SYS
        satisfied_by:
          DR-LASTING-001:
            title: Never lose an accepted record
            record: EL-LASTING
          DR-QUEUE-002:
            title: Accept a conversation with its work
            record: EL-QUEUE
  REQ-10.3.2:
    title: Fall back only to measured methods
    satisfied_by:
      DR-GATE-005:
        title: Fall back only to measured methods
        record: EL-GATE
  REQ-10.4.1:
    title: Report cost
    satisfied_by:
      DR-COST-001:
        title: Report cost at three levels
        record: EL-COST
      DR-WOWN-002:
        title: Show and limit cost
        record: EL-WOWN
  REQ-10.4.2:
    title: Estimate before running
    satisfied_by:
      DR-COST-002:
        title: Estimate first
        record: EL-COST
  REQ-10.4.3:
    title: Enforce a spending limit
    satisfied_by:
      DR-COST-003:
        title: Stop at the limit
        record: EL-COST
      DR-WOWN-002:
        title: Show and limit cost
        record: EL-WOWN
  REQ-10.5.1:
    title: Separate what is kept from what is produced
    satisfied_by:
      DR-PRODUCED-001:
        title: Be safe to empty
        record: EL-PRODUCED
      DR-SYS-002:
        title: Keep lasting records apart from produced results
        record: EL-SYS
        satisfied_by:
          DR-KEEP-001:
            title: Put each item in one class
            record: CC-KEEP
      DR-CONV-001:
        title: Keep context as a lasting record
        record: DA-CONV
  REQ-10.5.2:
    title: Record enough to re-run
    satisfied_by:
      DR-PIPE-001:
        title: Keep steps separate
        record: EL-PIPE
      DR-RECIPE-001:
        title: "Same inputs, same key"
        record: EL-RECIPE
      DR-STEPS-005:
        title: Record what went in
        record: EL-STEPS
      DR-RESULTS-001:
        title: Never overwrite a result
        record: IF-RESULTS
      DR-LENSDEF-001:
        title: Fix a version once used
        record: DA-LENSDEF
      DR-REPEAT-001:
        title: Be repeatable around the model
        record: CC-REPEAT
  REQ-10.5.3:
    title: Recover the lasting records
    satisfied_by:
      DR-BACKUP-001:
        title: Copy lasting records away
        record: EL-BACKUP
      DR-SYS-014:
        title: Restore lasting records after a loss
        record: EL-SYS
standalone: {}
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-10.1.1:
    title: Report progress
    satisfied_by:
      DR-STEPS-003:
        title: Report progress
        record: EL-STEPS
      DR-WLIB-003:
        title: Show stage and progress
        record: EL-WLIB
  REQ-10.1.2:
    title: Tell the researcher when it ends
    satisfied_by:
      DR-NOTICE-001:
        title: Tell whoever started it
        record: EL-NOTICE
      DR-NOTICE-005:
        title: Go on where it stopped
        record: EL-NOTICE
  REQ-10.1.3:
    title: Finish in reasonable time
    satisfied_by:
      DR-STEPS-006:
        title: Run lenses side by side
        record: EL-STEPS
      DR-SYS-008:
        title: Finish analysis in the target time
        record: EL-SYS
        satisfied_by:
          DR-EXT-001:
            title: Read the whole conversation
            record: EL-EXT
  REQ-10.1.4:
    title: Handle large projects
    satisfied_by:
      DR-ASK-004:
        title: Start answering early
        record: EL-ASK
      DR-INDEX-002:
        title: Keep to the project inside the search
        record: EL-INDEX
      DR-SYS-009:
        title: Stay quick on large projects
        record: EL-SYS
        satisfied_by:
          DR-ASK-004:
            title: Start answering early
            record: EL-ASK
          DR-ASK-005:
            title: Let the model look for itself
            record: EL-ASK
          DR-SVC-002:
            title: Keep requests quick while analysis runs
            record: EL-SVC
            satisfied_by:
              DR-INTAKE-013:
                title: "Leave work behind, not a call"
                record: EL-INTAKE
              DR-APP-004:
                title: Return long work at once
                record: IF-APP
              DR-WORKRT-001:
                title: Add workers without a change
                record: ND-WORKRT
  REQ-10.2.1:
    title: Show stage and reason
    satisfied_by:
      DR-OPS-001:
        title: Let the owner see without looking inside
        record: EL-OPS
      DR-STEPS-004:
        title: Say why it stopped
        record: EL-STEPS
        satisfied_by:
          DR-STEP-001:
            title: Fail in two ways
            record: IF-STEP
          DR-RUNS-001:
            title: Record every change of state
            record: SM-RUNS
      DR-WEB-003:
        title: Say what went wrong
        record: EL-WEB
        satisfied_by:
          DR-APP-001:
            title: Refuse in one form
            record: IF-APP
      DR-WLIB-003:
        title: Show stage and progress
        record: EL-WLIB
      DR-FAILURE-001:
        title: Report all three
        record: CC-FAILURE
  REQ-10.2.2:
    title: Resume without redoing work
    satisfied_by:
      DR-PIPE-001:
        title: Keep steps separate
        record: EL-PIPE
      DR-PRODUCED-002:
        title: Store a step whole or not at all
        record: EL-PRODUCED
      DR-QUEUE-001:
        title: Lose no work
        record: EL-QUEUE
      DR-STEPS-001:
        title: Resume where it stopped
        record: EL-STEPS
      DR-STEPS-002:
        title: Skip what is already made
        record: EL-STEPS
        satisfied_by:
          DR-RECIPE-001:
            title: "Same inputs, same key"
            record: EL-RECIPE
      DR-PROD-002:
        title: Start again by itself
        record: ND-PROD
  REQ-10.3.1:
    title: Lose nothing in an outage
    satisfied_by:
      DR-STEPS-007:
        title: Tell short trouble from lasting trouble
        record: EL-STEPS
        satisfied_by:
          DR-STEP-001:
            title: Fail in two ways
            record: IF-STEP
      DR-SYS-010:
        title: Lose nothing when an outside service fails
        record: EL-SYS
        satisfied_by:
          DR-LASTING-001:
            title: Never lose an accepted record
            record: EL-LASTING
          DR-QUEUE-002:
            title: Accept a conversation with its work
            record: EL-QUEUE
  REQ-10.3.2:
    title: Fall back only to measured methods
    satisfied_by:
      DR-GATE-005:
        title: Fall back only to measured methods
        record: EL-GATE
  REQ-10.4.1:
    title: Report cost
    satisfied_by:
      DR-COST-001:
        title: Report cost at three levels
        record: EL-COST
      DR-WOWN-002:
        title: Show and limit cost
        record: EL-WOWN
  REQ-10.4.2:
    title: Estimate before running
    satisfied_by:
      DR-COST-002:
        title: Estimate first
        record: EL-COST
  REQ-10.4.3:
    title: Enforce a spending limit
    satisfied_by:
      DR-COST-003:
        title: Stop at the limit
        record: EL-COST
      DR-WOWN-002:
        title: Show and limit cost
        record: EL-WOWN
  REQ-10.5.1:
    title: Separate what is kept from what is produced
    satisfied_by:
      DR-PRODUCED-001:
        title: Be safe to empty
        record: EL-PRODUCED
      DR-SYS-002:
        title: Keep lasting records apart from produced results
        record: EL-SYS
        satisfied_by:
          DR-KEEP-001:
            title: Put each item in one class
            record: CC-KEEP
      DR-CONV-001:
        title: Keep context as a lasting record
        record: DA-CONV
  REQ-10.5.2:
    title: Record enough to re-run
    satisfied_by:
      DR-PIPE-001:
        title: Keep steps separate
        record: EL-PIPE
      DR-RECIPE-001:
        title: "Same inputs, same key"
        record: EL-RECIPE
      DR-STEPS-005:
        title: Record what went in
        record: EL-STEPS
      DR-RESULTS-001:
        title: Never overwrite a result
        record: IF-RESULTS
      DR-LENSDEF-001:
        title: Fix a version once used
        record: DA-LENSDEF
      DR-REPEAT-001:
        title: Be repeatable around the model
        record: CC-REPEAT
  REQ-10.5.3:
    title: Recover the lasting records
    satisfied_by:
      DR-BACKUP-001:
        title: Copy lasting records away
        record: EL-BACKUP
      DR-SYS-014:
        title: Restore lasting records after a loss
        record: EL-SYS
standalone: {}
```
<!-- end map -->
