# VW-INCUR Corrections and the current analysis

- **Viewpoint:** Structure
- **Applies to:** trace down from EL-CUR; trace down from EL-SYN; EL-API, EL-LASTING, EL-PRODUCED
- **Concern:** How people's changes reach everything that is shown.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-API:
    title: Front door
    level: Component
    technology: "HTTP, JSON (DEC-0022, proposed)"
  EL-CUR:
    title: Curation
    level: Component
    parts:
      EL-COMP:
        title: Analysis composer
        level: Component
      EL-CORR:
        title: Correction keeper
        level: Component
        parts:
          EL-ANCHOR:
            title: Re-anchorer
            level: Unit
      EL-IMPACT:
        title: Impact finder
        level: Component
      EL-REVIEW:
        title: Review queue
        level: Component
      EL-TALK:
        title: Discussion notes
        level: Component
  EL-LASTING:
    title: Lasting records
    level: Component
  EL-PRODUCED:
    title: Produced results
    level: Component
  EL-SYN:
    title: Synthesis
    level: Component
    parts:
      EL-ARTIF:
        title: Artifact keeper
        level: Component
      EL-ASK:
        title: Question answerer
        level: Component
      EL-IDENT:
        title: Identity linker
        level: Component
      EL-SEARCH:
        title: Search
        level: Component
      EL-STUDY:
        title: Analysis runner
        level: Component
        parts:
          EL-COUNT:
            title: Counter
            level: Unit
      EL-THEME:
        title: Theme builder
        level: Component
      EL-WIDE:
        title: Company view
        level: Component
externals: {}
interfaces:
  IF-ARTS:
    title: Artifacts
    kind: Call
    provider: EL-ARTIF
    users: [EL-API]
  IF-CHANGE:
    title: Corrections
    kind: Call
    provider: EL-CORR
    users: [EL-API, EL-COMP, EL-REVIEW]
  IF-CURRENT:
    title: Current analysis
    kind: Call
    provider: EL-COMP
    users: [EL-API, EL-REVIEW, EL-SYN]
  IF-DOUBT:
    title: Items for review
    kind: Call
    provider: EL-REVIEW
    users: [EL-API]
  IF-FIND:
    title: Across conversations
    kind: Call
    provider: EL-SYN
    users: [EL-API]
  IF-RESTS:
    title: What rests on this
    kind: Call
    provider: EL-IMPACT
    users: [EL-API, EL-ARTIF, EL-REVIEW]
  IF-STUDIES:
    title: Analyses across conversations
    kind: Call
    provider: EL-STUDY
    users: [EL-API, EL-ARTIF]
  IF-TALKING:
    title: Discussion
    kind: Call
    provider: EL-TALK
    users: [EL-API]
  IF-WIDEQ:
    title: Company questions
    kind: Call
    provider: EL-WIDE
    users: [EL-API]
```
<!-- end map -->
