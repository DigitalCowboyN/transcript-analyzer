# VW-ITEMS The five software items

- **Viewpoint:** Structure
- **Applies to:** from EL-SYS follow parts within 1 keep elements
- **Concern:** What is built and released on its own, and how those things depend on one another.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-SYS:
    title: Transcript analyzer
    level: System
    parts:
      EL-EVAL:
        title: Evaluation tool
        level: Software item
        technology: Rattle (DEC-0018)
      EL-LANG:
        title: Language plugin
        level: Software item
        technology: "A folder of text and JSON files (DEC-0028, proposed)"
      EL-STORE:
        title: Store
        level: Software item
        technology: "Rattle (DEC-0018), files (DEC-0017, proposed)"
      EL-SVC:
        title: Analysis service
        level: Software item
        technology: "Rattle, Rust (DEC-0018)"
      EL-WEB:
        title: Web app
        level: Software item
        technology: "TypeScript, React (DEC-0019, proposed)"
externals: {}
interfaces:
  IF-APP:
    title: Application requests
    kind: Call
    provider: EL-SVC
    users: [EL-WEB]
  IF-FEED:
    title: What happened
    kind: Stream
    provider: EL-STORE
    users: [EL-SVC]
  IF-JOBQ:
    title: Work hand-out
    kind: Call
    provider: EL-STORE
    users: [EL-SVC]
  IF-LINKED:
    title: Questions to a project
    kind: Call
    provider: EL-STORE
    users: [EL-SVC]
  IF-LIVE:
    title: Live changes
    kind: Stream
    provider: EL-SVC
    users: [EL-WEB]
  IF-OFFER:
    title: Reviewed conversation
    kind: Call
    provider: EL-SVC
    users: [EL-EVAL]
  IF-OPLOG:
    title: Operating log
    kind: Data
    provider: EL-STORE
    users: [EL-SVC]
  IF-PAGES:
    title: Copies to read
    kind: Data
    provider: EL-STORE
    users: [EL-SVC]
  IF-PLUGIN:
    title: Language pack
    kind: Data
    provider: EL-LANG
    users: [EL-EVAL, EL-SVC]
  IF-RECS:
    title: Lasting records access
    kind: Data
    provider: EL-STORE
    users: [EL-SVC]
  IF-REFRUN:
    title: Reference analysis
    kind: Call
    provider: EL-SVC
    users: [EL-EVAL]
  IF-RESULTS:
    title: Produced results access
    kind: Data
    provider: EL-STORE
    users: [EL-SVC]
  IF-SCORED:
    title: Scores on record
    kind: Call
    provider: EL-SVC
    users: [EL-EVAL]
  IF-WORDS:
    title: Word search
    kind: Call
    provider: EL-STORE
    users: [EL-SVC]
```
<!-- end map -->
