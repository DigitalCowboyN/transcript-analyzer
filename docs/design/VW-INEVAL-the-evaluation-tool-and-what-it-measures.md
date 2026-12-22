# VW-INEVAL The evaluation tool and what it measures

- **Viewpoint:** Structure
- **Applies to:** trace down from EL-EVAL; EL-SVC, EX-CODE, EX-OWNER
- **Concern:** How a method is measured without the tool knowing how it works.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-EVAL:
    title: Evaluation tool
    level: Software item
    technology: "Python (DEC-0018, proposed)"
    parts:
      EL-COMPARE:
        title: Comparer
        level: Component
      EL-GCHECK:
        title: Reference checker
        level: Component
        technology: Python
      EL-GOLD:
        title: Reference set
        level: Component
        technology: JSON
      EL-PROMOTE:
        title: Promoter
        level: Component
      EL-RUNNER:
        title: Reference runner
        level: Component
      EL-SCORER:
        title: Scorer
        level: Component
        technology: Python
        parts:
          EL-OVERLAP:
            title: Overlap matcher
            level: Unit
            technology: Python
  EL-SVC:
    title: Analysis service
    level: Software item
    technology: "Python (DEC-0018, proposed)"
externals:
  EX-CODE:
    title: Code host
    kind: System
  EX-OWNER:
    title: Owner
    kind: Person
interfaces:
  IF-ANSWERS:
    title: Reference answers
    kind: Data
    provider: EL-GOLD
    users: [EL-GCHECK, EL-SCORER, EL-RUNNER, EL-PROMOTE]
  IF-CARDS:
    title: Scorecards
    kind: Data
    provider: EL-SCORER
    users: [EL-COMPARE]
  IF-EVALCMD:
    title: Evaluation commands
    kind: User
    provider: EL-EVAL
    users: [EX-OWNER]
  IF-OFFER:
    title: Reviewed conversation
    kind: Call
    provider: EL-SVC
    users: [EL-PROMOTE]
  IF-PREDS:
    title: Predictions
    kind: Data
    provider: EL-RUNNER
    users: [EL-SCORER]
  IF-REFRUN:
    title: Reference analysis
    kind: Call
    provider: EL-SVC
    users: [EL-RUNNER]
  IF-SCORED:
    title: Scores on record
    kind: Call
    provider: EL-SVC
    users: [EL-COMPARE]
  IF-SOUND:
    title: Reference check
    kind: Call
    provider: EL-GCHECK
    users: [EL-RUNNER, EL-PROMOTE, EL-SCORER]
  IF-TRIG:
    title: Run trigger
    kind: Call
    provider: EL-RUNNER
    users: [EX-CODE]
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-EVAL:
    title: Evaluation tool
    level: Software item
    technology: "Python (DEC-0018, proposed)"
    parts:
      EL-COMPARE:
        title: Comparer
        level: Component
      EL-GCHECK:
        title: Reference checker
        level: Component
        technology: Python
      EL-GOLD:
        title: Reference set
        level: Component
        technology: JSON
      EL-PROMOTE:
        title: Promoter
        level: Component
      EL-RUNNER:
        title: Reference runner
        level: Component
      EL-SCORER:
        title: Scorer
        level: Component
        technology: Python
        parts:
          EL-OVERLAP:
            title: Overlap matcher
            level: Unit
            technology: Python
  EL-SVC:
    title: Analysis service
    level: Software item
    technology: "Python (DEC-0018, proposed)"
externals:
  EX-CODE:
    title: Code host
    kind: System
  EX-OWNER:
    title: Owner
    kind: Person
interfaces:
  IF-ANSWERS:
    title: Reference answers
    kind: Data
    provider: EL-GOLD
    users: [EL-GCHECK, EL-PROMOTE, EL-RUNNER, EL-SCORER]
  IF-CARDS:
    title: Scorecards
    kind: Data
    provider: EL-SCORER
    users: [EL-COMPARE]
  IF-EVALCMD:
    title: Evaluation commands
    kind: User
    provider: EL-EVAL
    users: [EX-OWNER]
  IF-HITS:
    title: Overlap test
    kind: Call
    provider: EL-OVERLAP
    users: [EL-GCHECK]
  IF-OFFER:
    title: Reviewed conversation
    kind: Call
    provider: EL-SVC
    users: [EL-PROMOTE]
  IF-PREDS:
    title: Predictions
    kind: Data
    provider: EL-RUNNER
    users: [EL-SCORER]
  IF-REFRUN:
    title: Reference analysis
    kind: Call
    provider: EL-SVC
    users: [EL-RUNNER]
  IF-SCORED:
    title: Scores on record
    kind: Call
    provider: EL-SVC
    users: [EL-COMPARE]
  IF-SOUND:
    title: Reference check
    kind: Call
    provider: EL-GCHECK
    users: [EL-PROMOTE, EL-RUNNER, EL-SCORER]
  IF-TRIG:
    title: Run trigger
    kind: Call
    provider: EL-RUNNER
    users: [EX-CODE]
```
<!-- end map -->
