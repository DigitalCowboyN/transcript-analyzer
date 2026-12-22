# VW-T08 From intent to design, CAP-08

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-08
- **Concern:** Which design requirements meet each requirement of "Assure quality".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-08.1.1:
    title: Keep a reference set
    satisfied_by:
      DR-GCHECK-002:
        title: Report what is not covered
        record: EL-GCHECK
      DR-GOLD-001:
        title: Cover every state and type
        record: EL-GOLD
  REQ-08.1.2:
    title: Check the reference answers
    satisfied_by:
      DR-GCHECK-001:
        title: Find answers that do not fit
        record: EL-GCHECK
      DR-PROMOTE-002:
        title: Check before adding
        record: EL-PROMOTE
  REQ-08.1.3:
    title: Score what matters
    satisfied_by:
      DR-SCORER-001:
        title: Score what matters
        record: EL-SCORER
  REQ-08.1.4:
    title: Score fairly
    satisfied_by:
      DR-OVERLAP-001:
        title: "Match on evidence, not wording"
        record: EL-OVERLAP
      DR-OVERLAP-002:
        title: Resist gaming
        record: EL-OVERLAP
  REQ-08.1.5:
    title: Never fit the answers to the method
    satisfied_by:
      DR-GOLD-002:
        title: Record why an answer changed
        record: EL-GOLD
  REQ-08.1.6:
    title: Measure every supported language
    satisfied_by:
      DR-LANG-002:
        title: Name its reference conversations
        record: EL-LANG
        satisfied_by:
          DR-LREF-001:
            title: Have the shape of the reference set
            record: EL-LREF
      DR-ROUTE-003:
        title: Mark unmeasured languages
        record: EL-ROUTE
      DR-PLUGIN-003:
        title: Mark the unmeasured
        record: IF-PLUGIN
  REQ-08.1.7:
    title: Measure consistency between runs
    satisfied_by:
      DR-COMPARE-003:
        title: Report agreement between runs
        record: EL-COMPARE
      DR-RUNNER-003:
        title: Repeat runs
        record: EL-RUNNER
  REQ-08.1.8:
    title: Measure by length
    satisfied_by:
      DR-GOLD-004:
        title: Hold long conversations
        record: EL-GOLD
      DR-METHOD-005:
        title: Know how far each method reads
        record: EL-METHOD
      DR-RUNNER-004:
        title: Find where a method falls off
        record: EL-RUNNER
      DR-RUNNER-005:
        title: Compare whole and divided reading
        record: EL-RUNNER
      DR-SCORER-003:
        title: Score by length and place
        record: EL-SCORER
  REQ-08.2.1:
    title: Compare methods side by side
    satisfied_by:
      DR-COMPARE-001:
        title: "Compare quality, cost, and time"
        record: EL-COMPARE
      DR-EVAL-001:
        title: Know nothing of the methods it scores
        record: EL-EVAL
        satisfied_by:
          DR-PREDS-001:
            title: Let any method take part
            record: IF-PREDS
  REQ-08.2.2:
    title: Measure before use
    satisfied_by:
      DR-METHOD-001:
        title: Require a score before use
        record: EL-METHOD
      DR-SYS-007:
        title: Use only measured methods
        record: EL-SYS
      DR-WOWN-003:
        title: Show methods and their scores
        record: EL-WOWN
      DR-CARDS-001:
        title: Name the reference set version
        record: IF-CARDS
      DR-REFRUN-001:
        title: Allow unscored methods here only
        record: IF-REFRUN
  REQ-08.2.3:
    title: Catch regressions
    satisfied_by:
      DR-COMPARE-002:
        title: Flag a regression
        record: EL-COMPARE
      DR-METHOD-002:
        title: Refuse a regression
        record: EL-METHOD
  REQ-08.3.1:
    title: Report correction rates
    satisfied_by:
      DR-METHOD-004:
        title: Report correction rates
        record: EL-METHOD
      DR-WOWN-003:
        title: Show methods and their scores
        record: EL-WOWN
  REQ-08.3.2:
    title: Promote corrected conversations
    satisfied_by:
      DR-PROMOTE-001:
        title: Promote only what is permitted and reviewed
        record: EL-PROMOTE
      DR-PROMOTE-002:
        title: Check before adding
        record: EL-PROMOTE
  REQ-08.4.1:
    title: Run unattended
    satisfied_by:
      DR-EVAL-002:
        title: Work without a person
        record: EL-EVAL
        satisfied_by:
          DR-RUNNER-001:
            title: Run the whole set unattended
            record: EL-RUNNER
  REQ-08.4.2:
    title: Separate testing access from production
    satisfied_by:
      DR-RUNNER-002:
        title: Record the access used
        record: EL-RUNNER
      DR-SVC-003:
        title: Take its surroundings from settings
        record: EL-SVC
        satisfied_by:
          DR-GATE-004:
            title: Switch access by settings
            record: EL-GATE
      DR-AIT-001:
        title: Carry only test content
        record: IF-AIT
      DR-TESTENV-001:
        title: Hold no real conversation
        record: ND-TESTENV
standalone: {}
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-08.1.1:
    title: Keep a reference set
    satisfied_by:
      DR-GCHECK-002:
        title: Report what is not covered
        record: EL-GCHECK
      DR-GOLD-001:
        title: Cover every state and type
        record: EL-GOLD
  REQ-08.1.2:
    title: Check the reference answers
    satisfied_by:
      DR-GCHECK-001:
        title: Find answers that do not fit
        record: EL-GCHECK
      DR-PROMOTE-002:
        title: Check before adding
        record: EL-PROMOTE
  REQ-08.1.3:
    title: Score what matters
    satisfied_by:
      DR-SCORER-001:
        title: Score what matters
        record: EL-SCORER
  REQ-08.1.4:
    title: Score fairly
    satisfied_by:
      DR-OVERLAP-001:
        title: "Match on evidence, not wording"
        record: EL-OVERLAP
      DR-OVERLAP-002:
        title: Resist gaming
        record: EL-OVERLAP
  REQ-08.1.5:
    title: Never fit the answers to the method
    satisfied_by:
      DR-GOLD-002:
        title: Record why an answer changed
        record: EL-GOLD
  REQ-08.1.6:
    title: Measure every supported language
    satisfied_by:
      DR-LANG-002:
        title: Name its reference conversations
        record: EL-LANG
        satisfied_by:
          DR-LREF-001:
            title: Have the shape of the reference set
            record: EL-LREF
      DR-ROUTE-003:
        title: Mark unmeasured languages
        record: EL-ROUTE
      DR-PLUGIN-003:
        title: Mark the unmeasured
        record: IF-PLUGIN
  REQ-08.1.7:
    title: Measure consistency between runs
    satisfied_by:
      DR-COMPARE-003:
        title: Report agreement between runs
        record: EL-COMPARE
      DR-RUNNER-003:
        title: Repeat runs
        record: EL-RUNNER
  REQ-08.1.8:
    title: Measure by length
    satisfied_by:
      DR-GOLD-004:
        title: Hold long conversations
        record: EL-GOLD
      DR-METHOD-005:
        title: Know how far each method reads
        record: EL-METHOD
      DR-RUNNER-004:
        title: Find where a method falls off
        record: EL-RUNNER
      DR-RUNNER-005:
        title: Compare whole and divided reading
        record: EL-RUNNER
      DR-SCORER-003:
        title: Score by length and place
        record: EL-SCORER
  REQ-08.2.1:
    title: Compare methods side by side
    satisfied_by:
      DR-COMPARE-001:
        title: "Compare quality, cost, and time"
        record: EL-COMPARE
      DR-EVAL-001:
        title: Know nothing of the methods it scores
        record: EL-EVAL
        satisfied_by:
          DR-PREDS-001:
            title: Let any method take part
            record: IF-PREDS
  REQ-08.2.2:
    title: Measure before use
    satisfied_by:
      DR-METHOD-001:
        title: Require a score before use
        record: EL-METHOD
      DR-SYS-007:
        title: Use only measured methods
        record: EL-SYS
      DR-WOWN-003:
        title: Show methods and their scores
        record: EL-WOWN
      DR-CARDS-001:
        title: Name the reference set version
        record: IF-CARDS
      DR-REFRUN-001:
        title: Allow unscored methods here only
        record: IF-REFRUN
  REQ-08.2.3:
    title: Catch regressions
    satisfied_by:
      DR-COMPARE-002:
        title: Flag a regression
        record: EL-COMPARE
      DR-METHOD-002:
        title: Refuse a regression
        record: EL-METHOD
  REQ-08.3.1:
    title: Report correction rates
    satisfied_by:
      DR-METHOD-004:
        title: Report correction rates
        record: EL-METHOD
      DR-WOWN-003:
        title: Show methods and their scores
        record: EL-WOWN
  REQ-08.3.2:
    title: Promote corrected conversations
    satisfied_by:
      DR-PROMOTE-001:
        title: Promote only what is permitted and reviewed
        record: EL-PROMOTE
      DR-PROMOTE-002:
        title: Check before adding
        record: EL-PROMOTE
  REQ-08.4.1:
    title: Run unattended
    satisfied_by:
      DR-EVAL-002:
        title: Work without a person
        record: EL-EVAL
        satisfied_by:
          DR-RUNNER-001:
            title: Run the whole set unattended
            record: EL-RUNNER
  REQ-08.4.2:
    title: Separate testing access from production
    satisfied_by:
      DR-RUNNER-002:
        title: Record the access used
        record: EL-RUNNER
      DR-SVC-003:
        title: Take its surroundings from settings
        record: EL-SVC
        satisfied_by:
          DR-GATE-004:
            title: Switch access by settings
            record: EL-GATE
      DR-AIT-001:
        title: Carry only test content
        record: IF-AIT
      DR-TESTENV-001:
        title: Hold no real conversation
        record: ND-TESTENV
standalone: {}
```
<!-- end map -->
