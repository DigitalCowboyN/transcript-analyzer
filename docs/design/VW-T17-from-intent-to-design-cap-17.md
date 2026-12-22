# VW-T17 From intent to design, CAP-17

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-17
- **Concern:** Which design requirements meet each requirement of "Discover what a conversation is about".

## Map

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-17.1.1:
    title: Say what kind of conversation it is
    satisfied_by:
      DR-SURVEY-001:
        title: Say what kind of conversation it is
        record: EL-SURVEY
      DR-WLIB-004:
        title: Show what each conversation is and holds
        record: EL-WLIB
  REQ-17.1.2:
    title: Say what it is about
    satisfied_by:
      DR-SURVEY-002:
        title: Say what it was about
        record: EL-SURVEY
      DR-WLIB-004:
        title: Show what each conversation is and holds
        record: EL-WLIB
  REQ-17.1.3:
    title: Say when it is more than one kind
    satisfied_by:
      DR-SURVEY-001:
        title: Say what kind of conversation it is
        record: EL-SURVEY
  REQ-17.1.4:
    title: Say when it is none of them
    satisfied_by:
      DR-SURVEY-003:
        title: Name no nearest kind
        record: EL-SURVEY
  REQ-17.2.1:
    title: Say how likely each kind of content is
    satisfied_by:
      DR-AGENT-009:
        title: Say what a conversation holds before it is opened
        record: EL-AGENT
      DR-SURVEY-004:
        title: Ask about each kind of content by itself
        record: EL-SURVEY
      DR-SURVEY-006:
        title: Judge the whole anew
        record: EL-SURVEY
  REQ-17.2.2:
    title: Say where
    satisfied_by:
      DR-SURVEY-005:
        title: Name places
        record: EL-SURVEY
      DR-WREAD-006:
        title: Show where things are
        record: EL-WREAD
      DR-MAP-002:
        title: "Point, and do not copy"
        record: DA-MAP
  REQ-17.2.3:
    title: Say how much of it there is
    satisfied_by:
      DR-MAP-001:
        title: Keep how likely apart from how much
        record: DA-MAP
  REQ-17.2.4:
    title: "Tell one's own from what is retold"
    satisfied_by:
      DR-SURVEY-007:
        title: Tell retold from first hand
        record: EL-SURVEY
      DR-WREAD-006:
        title: Show where things are
        record: EL-WREAD
  REQ-17.2.5:
    title: Mean the likelihoods
    satisfied_by:
      DR-SURVEY-006:
        title: Judge the whole anew
        record: EL-SURVEY
  REQ-17.2.6:
    title: Show what it was told by
    satisfied_by:
      DR-SURVEY-008:
        title: Show what it was told by
        record: EL-SURVEY
  REQ-17.2.7:
    title: "Tell \"not there\" from \"not looked for\""
    satisfied_by:
      DR-SEARCH-004:
        title: Find conversations by what they hold
        record: EL-SEARCH
      DR-SURVEY-010:
        title: Ask only what is new
        record: EL-SURVEY
  REQ-17.3.1:
    title: Find where to look before looking closely
    satisfied_by:
      DR-PLAN-005:
        title: Pass over parts only in what is too long
        record: EL-PLAN
      DR-STEPS-011:
        title: Begin with a first pass
        record: EL-STEPS
  REQ-17.3.2:
    title: Offer the analyses that would find something
    satisfied_by:
      DR-LENS-016:
        title: Say which analyses would find something
        record: EL-LENS
      DR-WLIB-004:
        title: Show what each conversation is and holds
        record: EL-WLIB
  REQ-17.3.3:
    title: Pass nothing over in silence
    satisfied_by:
      DR-STEPS-012:
        title: Name what was passed over
        record: EL-STEPS
  REQ-17.3.4:
    title: Miss next to nothing by it
    satisfied_by:
      DR-PLAN-005:
        title: Pass over parts only in what is too long
        record: EL-PLAN
      DR-STEPS-014:
        title: Pass over only what was measured
        record: EL-STEPS
  REQ-17.3.5:
    title: Check what was passed over
    satisfied_by:
      DR-STEPS-013:
        title: Read a sample of the rest
        record: EL-STEPS
  REQ-17.4.1:
    title: List conversations by what they hold
    satisfied_by:
      DR-AGENT-009:
        title: Say what a conversation holds before it is opened
        record: EL-AGENT
      DR-SEARCH-004:
        title: Find conversations by what they hold
        record: EL-SEARCH
  REQ-17.4.2:
    title: Show what a project holds and lacks
    satisfied_by:
      DR-COUNT-005:
        title: Count what a project holds and lacks
        record: EL-COUNT
  REQ-17.5.1:
    title: Let people settle it
    satisfied_by:
      DR-CORR-014:
        title: "Keep people's word on what a conversation holds"
        record: EL-CORR
      DR-WFIX-007:
        title: Settle what a conversation is and holds
        record: EL-WFIX
  REQ-17.5.2:
    title: Say when it does not fit what was stated
    satisfied_by:
      DR-WLIB-005:
        title: Point out what does not fit
        record: EL-WLIB
  REQ-17.5.3:
    title: Look again when more is known
    satisfied_by:
      DR-CORR-014:
        title: "Keep people's word on what a conversation holds"
        record: EL-CORR
      DR-SURVEY-009:
        title: Take what follows by rule
        record: EL-SURVEY
  REQ-17.5.4:
    title: Add a kind by describing it
    satisfied_by:
      DR-LENS-015:
        title: Keep kinds of content as data
        record: EL-LENS
      DR-SURVEY-010:
        title: Ask only what is new
        record: EL-SURVEY
      DR-CONTENT-001:
        title: Say what it is not
        record: DA-CONTENT
  REQ-17.5.5:
    title: Measure it
    satisfied_by:
      DR-GOLD-005:
        title: Hold answers for the rest
        record: EL-GOLD
      DR-SCORER-007:
        title: Score maps
        record: EL-SCORER
standalone: {}
```
<!-- end map -->
