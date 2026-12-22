# VW-T15 From intent to design, CAP-15

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-15
- **Concern:** Which design requirements meet each requirement of "Work with assistants".

## Map

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-15.1.1:
    title: Make every piece understandable alone
    satisfied_by:
      DR-COMP-006:
        title: Hand out the form models read
        record: EL-COMP
      DR-COPIES-001:
        title: Let every piece stand alone
        record: EL-COPIES
  REQ-15.1.2:
    title: Be ready at all times
    satisfied_by:
      DR-COMP-006:
        title: Hand out the form models read
        record: EL-COMP
      DR-COPIES-002:
        title: Be written with the change
        record: EL-COPIES
      DR-AIFIRST-001:
        title: Interpret nothing on the way
        record: CC-AIFIRST
  REQ-15.1.3:
    title: Fit what the assistant can take in
    satisfied_by:
      DR-AGENT-002:
        title: Keep to the length asked for
        record: EL-AGENT
      DR-AGENT-009:
        title: Say what a conversation holds before it is opened
        record: EL-AGENT
      DR-COPIES-003:
        title: Keep an overview of every level
        record: EL-COPIES
  REQ-15.1.4:
    title: Lead on to what is connected
    satisfied_by:
      DR-AGENT-003:
        title: Lead on from every piece
        record: EL-AGENT
  REQ-15.1.5:
    title: Hand over what was understood
    satisfied_by:
      DR-COPIES-006:
        title: Write out without interpreting
        record: EL-COPIES
  REQ-15.1.6:
    title: Answer questions about meaning
    satisfied_by:
      DR-AGENT-006:
        title: Answer by meaning
        record: EL-AGENT
  REQ-15.1.7:
    title: Keep the words at hand
    satisfied_by:
      DR-AGENT-007:
        title: Give the words with it
        record: EL-AGENT
  REQ-15.1.8:
    title: Let an assistant disagree
    satisfied_by:
      DR-AGENT-008:
        title: Take a different reading
        record: EL-AGENT
  REQ-15.2.1:
    title: Let assistants do what people can
    satisfied_by:
      DR-AGENT-001:
        title: Do what the person may
        record: EL-AGENT
      DR-AIFIRST-002:
        title: Offer assistants what people get
        record: CC-AIFIRST
  REQ-15.2.2:
    title: "Mark an assistant's work"
    satisfied_by:
      DR-AGENT-004:
        title: Sign its work
        record: EL-AGENT
  REQ-15.2.3:
    title: Ask an assistant for the same proof
    satisfied_by:
      DR-AGENT-005:
        title: Ask for proof
        record: EL-AGENT
  REQ-15.2.4:
    title: Never obey a transcript
    satisfied_by:
      DR-GATE-007:
        title: Treat conversation text as material
        record: EL-GATE
      DR-MATERIAL-001:
        title: Mark quoted words
        record: CC-MATERIAL
      DR-MATERIAL-002:
        title: Let words change nothing
        record: CC-MATERIAL
  REQ-15.3.1:
    title: Measure the form
    satisfied_by:
      DR-RUNNER-006:
        title: Compare two forms
        record: EL-RUNNER
  REQ-15.3.2:
    title: Change the form without losing anything
    satisfied_by:
      DR-COPIES-005:
        title: Be safe to throw away
        record: EL-COPIES
standalone: {}
```
<!-- end map -->
