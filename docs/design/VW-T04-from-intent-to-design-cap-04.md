# VW-T04 From intent to design, CAP-04

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-04
- **Concern:** Which design requirements meet each requirement of "Ground and qualify findings".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-04.1.1:
    title: Every finding carries evidence
    satisfied_by:
      DR-EXT-003:
        title: Return typed findings with quotes
        record: EL-EXT
      DR-GROUND-001:
        title: Copy evidence from the original
        record: EL-GROUND
        satisfied_by:
          DR-QUOTE-001:
            title: Find the same words
            record: EL-QUOTE
          DR-QUOTE-003:
            title: Find corrected words at their original place
            record: EL-QUOTE
      DR-SYS-003:
        title: Rest everything shown on exact words
        record: EL-SYS
        satisfied_by:
          DR-GROUND-001:
            title: Copy evidence from the original
            record: EL-GROUND
            satisfied_by:
              DR-QUOTE-001:
                title: Find the same words
                record: EL-QUOTE
              DR-QUOTE-003:
                title: Find corrected words at their original place
                record: EL-QUOTE
          DR-SECOND-002:
            title: Hold back what is not supported
            record: EL-SECOND
          DR-PLACE-001:
            title: Be able to prove itself
            record: DA-PLACE
      DR-EVID-001:
        title: Quote the original
        record: DA-EVID
      DR-PROV-001:
        title: Keep the two together
        record: CC-PROV
  REQ-04.1.2:
    title: Refuse ungrounded findings
    satisfied_by:
      DR-GROUND-002:
        title: Stop what has no evidence
        record: EL-GROUND
        satisfied_by:
          DR-QUOTE-002:
            title: Find nothing else
            record: EL-QUOTE
  REQ-04.1.3:
    title: Show evidence in context
    satisfied_by:
      DR-WASK-001:
        title: Show each claim with its citation
        record: EL-WASK
      DR-WREAD-001:
        title: Go from finding to words in one step
        record: EL-WREAD
  REQ-04.1.4:
    title: Keep evidence minimal
    satisfied_by:
      DR-GROUND-003:
        title: Keep evidence short
        record: EL-GROUND
      DR-SECOND-001:
        title: Judge apart from the finding
        record: EL-SECOND
  REQ-04.2.1:
    title: State a confidence
    satisfied_by:
      DR-CONF-001:
        title: Give every result a confidence
        record: EL-CONF
      DR-WFIND-001:
        title: Show standing and origin
        record: EL-WFIND
  REQ-04.2.2:
    title: Confidence means something
    satisfied_by:
      DR-CONF-002:
        title: Fit confidence to the record
        record: EL-CONF
  REQ-04.2.3:
    title: Queue uncertain items for review
    satisfied_by:
      DR-REVIEW-001:
        title: Queue the uncertain
        record: EL-REVIEW
      DR-WDESK-001:
        title: Settle an item with its words in view
        record: EL-WDESK
  REQ-04.3.1:
    title: Record provenance
    satisfied_by:
      DR-METHOD-003:
        title: Say how each finding was made
        record: EL-METHOD
      DR-WFIND-001:
        title: Show standing and origin
        record: EL-WFIND
      DR-FINDING-001:
        title: Carry its provenance
        record: DA-FINDING
      DR-PROV-001:
        title: Keep the two together
        record: CC-PROV
  REQ-04.3.2:
    title: "Tell people's findings from the system's"
    satisfied_by:
      DR-COMP-002:
        title: Say where each finding stands
        record: EL-COMP
        satisfied_by:
          DR-STANDING-001:
            title: Work status out from corrections
            record: SM-STANDING
      DR-WFIND-001:
        title: Show standing and origin
        record: EL-WFIND
standalone: {}
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-04.1.1:
    title: Every finding carries evidence
    satisfied_by:
      DR-EXT-003:
        title: Return typed findings with quotes
        record: EL-EXT
      DR-GROUND-001:
        title: Copy evidence from the original
        record: EL-GROUND
        satisfied_by:
          DR-QUOTE-001:
            title: Find the same words
            record: EL-QUOTE
          DR-QUOTE-003:
            title: Find corrected words at their original place
            record: EL-QUOTE
      DR-SYS-003:
        title: Rest everything shown on exact words
        record: EL-SYS
        satisfied_by:
          DR-GROUND-001:
            title: Copy evidence from the original
            record: EL-GROUND
            satisfied_by:
              DR-QUOTE-001:
                title: Find the same words
                record: EL-QUOTE
              DR-QUOTE-003:
                title: Find corrected words at their original place
                record: EL-QUOTE
          DR-SECOND-002:
            title: Hold back what is not supported
            record: EL-SECOND
          DR-PLACE-001:
            title: Be able to prove itself
            record: DA-PLACE
      DR-EVID-001:
        title: Quote the original
        record: DA-EVID
      DR-PROV-001:
        title: Keep the two together
        record: CC-PROV
  REQ-04.1.2:
    title: Refuse ungrounded findings
    satisfied_by:
      DR-GROUND-002:
        title: Stop what has no evidence
        record: EL-GROUND
        satisfied_by:
          DR-QUOTE-002:
            title: Find nothing else
            record: EL-QUOTE
  REQ-04.1.3:
    title: Show evidence in context
    satisfied_by:
      DR-WASK-001:
        title: Show each claim with its citation
        record: EL-WASK
      DR-WREAD-001:
        title: Go from finding to words in one step
        record: EL-WREAD
  REQ-04.1.4:
    title: Keep evidence minimal
    satisfied_by:
      DR-GROUND-003:
        title: Keep evidence short
        record: EL-GROUND
      DR-SECOND-001:
        title: Judge apart from the finding
        record: EL-SECOND
  REQ-04.2.1:
    title: State a confidence
    satisfied_by:
      DR-CONF-001:
        title: Give every result a confidence
        record: EL-CONF
      DR-WFIND-001:
        title: Show standing and origin
        record: EL-WFIND
  REQ-04.2.2:
    title: Confidence means something
    satisfied_by:
      DR-CONF-002:
        title: Fit confidence to the record
        record: EL-CONF
  REQ-04.2.3:
    title: Queue uncertain items for review
    satisfied_by:
      DR-REVIEW-001:
        title: Queue the uncertain
        record: EL-REVIEW
      DR-WDESK-001:
        title: Settle an item with its words in view
        record: EL-WDESK
  REQ-04.3.1:
    title: Record provenance
    satisfied_by:
      DR-METHOD-003:
        title: Say how each finding was made
        record: EL-METHOD
      DR-WFIND-001:
        title: Show standing and origin
        record: EL-WFIND
      DR-FINDING-001:
        title: Carry its provenance
        record: DA-FINDING
      DR-PROV-001:
        title: Keep the two together
        record: CC-PROV
  REQ-04.3.2:
    title: "Tell people's findings from the system's"
    satisfied_by:
      DR-COMP-002:
        title: Say where each finding stands
        record: EL-COMP
        satisfied_by:
          DR-STANDING-001:
            title: Work status out from corrections
            record: SM-STANDING
      DR-WFIND-001:
        title: Show standing and origin
        record: EL-WFIND
standalone: {}
```
<!-- end map -->
