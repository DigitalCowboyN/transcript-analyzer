# VW-T02 From intent to design, CAP-02

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-02
- **Concern:** Which design requirements meet each requirement of "Structure conversations".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-02.1.1:
    title: Attribute every passage
    satisfied_by:
      DR-SPEAK-001:
        title: Give every passage a speaker
        record: EL-SPEAK
  REQ-02.1.2:
    title: Separate people who share a label
    satisfied_by:
      DR-SPEAK-002:
        title: Split a shared label
        record: EL-SPEAK
  REQ-02.1.3:
    title: Mark inferred attributions
    satisfied_by:
      DR-SPEAK-003:
        title: Mark what it inferred
        record: EL-SPEAK
      DR-WREAD-002:
        title: Show what was inferred
        record: EL-WREAD
  REQ-02.1.4:
    title: Name speakers consistently
    satisfied_by:
      DR-SPEAK-004:
        title: Name speakers steadily
        record: EL-SPEAK
  REQ-02.2.1:
    title: Divide into ordered turns
    satisfied_by:
      DR-STRUCT-001:
        title: Never touch the text
        record: EL-STRUCT
        satisfied_by:
          DR-TURN-001:
            title: Cover the text exactly
            record: EL-TURN
      DR-TURN-001:
        title: Cover the text exactly
        record: EL-TURN
      DR-TURN-002:
        title: Give exact positions
        record: EL-TURN
  REQ-02.2.2:
    title: Rejoin interrupted statements
    satisfied_by:
      DR-STRUCT-002:
        title: Rejoin interrupted statements
        record: EL-STRUCT
  REQ-02.2.3:
    title: Readable by everyone
    satisfied_by:
      DR-EASY-001:
        title: Follow a conversation by ear and by keyboard
        record: CC-EASY
      DR-EASY-002:
        title: Use more than color
        record: CC-EASY
  REQ-02.3.1:
    title: Segment by topic
    satisfied_by:
      DR-TOPIC-001:
        title: Cover every turn once
        record: EL-TOPIC
      DR-TOPIC-002:
        title: Place boundaries where topics change
        record: EL-TOPIC
  REQ-02.3.2:
    title: Keep segments separate from the text
    satisfied_by:
      DR-TOPIC-004:
        title: Point into the turns
        record: EL-TOPIC
  REQ-02.4.1:
    title: Divide turns into statements
    satisfied_by:
      DR-SPLIT-001:
        title: Leave no word out
        record: EL-SPLIT
      DR-STMT-001:
        title: Lead to its words
        record: DA-STMT
  REQ-02.4.2:
    title: Say what each statement does
    satisfied_by:
      DR-MEANING-001:
        title: Say what each statement does
        record: EL-MEANING
  REQ-02.4.3:
    title: Tie each statement to what it responds to
    satisfied_by:
      DR-MEANING-002:
        title: Name what it responds to
        record: EL-MEANING
  REQ-02.4.4:
    title: Say whom a statement addresses
    satisfied_by:
      DR-MEANING-003:
        title: Name whom it addresses
        record: EL-MEANING
  REQ-02.4.5:
    title: "Say what words such as \"that\" stand for"
    satisfied_by:
      DR-MEANING-004:
        title: Say what its words stand for
        record: EL-MEANING
  REQ-02.4.6:
    title: Never take a listening sound for consent
    satisfied_by:
      DR-EXT-012:
        title: Rest on statements and what they do
        record: EL-EXT
      DR-MEANING-005:
        title: Presume listening
        record: EL-MEANING
      DR-MEANING-008:
        title: Look twice where it matters
        record: EL-MEANING
  REQ-02.4.7:
    title: Say when a statement can be read in more than one way
    satisfied_by:
      DR-MEANING-006:
        title: Return the doubt
        record: EL-MEANING
      DR-MEANING-008:
        title: Look twice where it matters
        record: EL-MEANING
      DR-REVIEW-004:
        title: Queue the doubts that matter
        record: EL-REVIEW
      DR-WREAD-004:
        title: Show how each statement is understood
        record: EL-WREAD
  REQ-02.4.8:
    title: Account for every statement
    satisfied_by:
      DR-MEANING-007:
        title: Count what came back
        record: EL-MEANING
standalone: {}
```
<!-- end map -->
