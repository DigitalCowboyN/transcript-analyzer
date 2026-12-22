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
      DR-STRUCT-001:
        title: Never touch the text
        record: EL-STRUCT
        satisfied_by:
          DR-TURN-001:
            title: Cover the text exactly
            record: EL-TURN
standalone: {}
```
<!-- end map -->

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
      DR-STRUCT-001:
        title: Never touch the text
        record: EL-STRUCT
        satisfied_by:
          DR-TURN-001:
            title: Cover the text exactly
            record: EL-TURN
standalone: {}
```
<!-- end map -->
