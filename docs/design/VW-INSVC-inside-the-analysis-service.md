# VW-INSVC Inside the analysis service

- **Viewpoint:** Structure
- **Applies to:** from EL-SVC follow parts within 1 keep elements
- **Concern:** How the service's eight parts divide the work, and which rely on which.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-SVC:
    title: Analysis service
    level: Software item
    technology: "Rattle, Rust (DEC-0018)"
    parts:
      EL-ACCESS:
        title: Access
        level: Component
      EL-API:
        title: Front door
        level: Component
        technology: "HTTP, JSON (DEC-0022)"
      EL-CUR:
        title: Curation
        level: Component
      EL-DELIV:
        title: Delivery
        level: Component
      EL-OPS:
        title: Operations
        level: Component
      EL-PIPE:
        title: Analysis pipeline
        level: Component
      EL-REACH:
        title: Outside work
        level: Component
      EL-SYN:
        title: Synthesis
        level: Component
externals: {}
interfaces:
  IF-ADD:
    title: Conversation intake
    kind: Call
    provider: EL-PIPE
    users: [EL-API]
  IF-ARTS:
    title: Artifacts
    kind: Call
    provider: EL-SYN
    users: [EL-DELIV, EL-API, EL-OPS]
  IF-ASKER:
    title: Who is asking
    kind: Call
    provider: EL-ACCESS
    users: [EL-API]
  IF-BUDGET:
    title: Cost questions
    kind: Call
    provider: EL-REACH
    users: [EL-API, EL-OPS]
  IF-CHANGE:
    title: Corrections
    kind: Call
    provider: EL-CUR
    users: [EL-DELIV, EL-API]
  IF-CHOOSE:
    title: Questions of judgment
    kind: Call
    provider: EL-PIPE
    users: [EL-DELIV]
  IF-CURRENT:
    title: Current analysis
    kind: Call
    provider: EL-CUR
    users: [EL-API, EL-SYN, EL-DELIV, EL-OPS]
  IF-DELIVER:
    title: Out of the system
    kind: Call
    provider: EL-DELIV
    users: [EL-API]
  IF-DOUBT:
    title: Items for review
    kind: Call
    provider: EL-CUR
    users: [EL-API]
  IF-FIND:
    title: Across conversations
    kind: Call
    provider: EL-SYN
    users: [EL-DELIV, EL-API, EL-OPS]
  IF-FINDQ:
    title: Quote lookup
    kind: Call
    provider: EL-PIPE
    users: [EL-DELIV]
  IF-GROUPS:
    title: Spaces and membership
    kind: Call
    provider: EL-ACCESS
    users: [EL-API, EL-CUR, EL-PIPE, EL-OPS, EL-SYN]
  IF-LANGS:
    title: Languages at hand
    kind: Call
    provider: EL-PIPE
    users: [EL-SYN]
  IF-LENSES:
    title: Analysis catalog
    kind: Call
    provider: EL-PIPE
    users: [EL-API, EL-OPS, EL-SYN]
  IF-LOOKED:
    title: Access recording
    kind: Message
    provider: EL-ACCESS
    users: [EL-API, EL-DELIV, EL-SYN]
  IF-MAY:
    title: Permission question
    kind: Call
    provider: EL-ACCESS
    users: [EL-API, EL-CUR, EL-DELIV, EL-SYN]
  IF-METHODS:
    title: Method questions
    kind: Call
    provider: EL-REACH
    users: [EL-API, EL-PIPE, EL-OPS]
  IF-OUTSIDE:
    title: Outside work
    kind: Call
    provider: EL-REACH
    users: [EL-PIPE, EL-DELIV, EL-SYN]
  IF-PROOF:
    title: Evidence check
    kind: Call
    provider: EL-PIPE
    users: [EL-DELIV, EL-SYN, EL-CUR]
  IF-RELEASES:
    title: Releases
    kind: Call
    provider: EL-DELIV
    users: [EL-API]
  IF-RESTS:
    title: What rests on this
    kind: Call
    provider: EL-CUR
    users: [EL-DELIV, EL-API, EL-SYN, EL-ACCESS, EL-OPS]
  IF-STEP:
    title: Pipeline step
    kind: Call
    provider: EL-PIPE
    users: [EL-OPS]
  IF-STUDIES:
    title: Analyses across conversations
    kind: Call
    provider: EL-SYN
    users: [EL-DELIV, EL-API, EL-OPS]
  IF-TALKING:
    title: Discussion
    kind: Call
    provider: EL-CUR
    users: [EL-API]
  IF-USECHK:
    title: Permitted-use question
    kind: Call
    provider: EL-ACCESS
    users: [EL-API, EL-DELIV, EL-REACH, EL-OPS, EL-SYN]
  IF-WHOSE:
    title: Custody questions and orders
    kind: Call
    provider: EL-ACCESS
    users: [EL-API, EL-DELIV]
  IF-WIDEQ:
    title: Company questions
    kind: Call
    provider: EL-SYN
    users: [EL-DELIV, EL-API]
  IF-WIPE:
    title: Removal
    kind: Call
    provider: EL-OPS
    users: [EL-API]
  IF-WORK:
    title: Runs
    kind: Call
    provider: EL-OPS
    users: [EL-API]
```
<!-- end map -->
