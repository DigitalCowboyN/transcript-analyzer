# VW-INSTORE Inside the store

- **Viewpoint:** Structure
- **Applies to:** trace down from EL-STORE; EL-SVC, EX-VAULT
- **Concern:** Where each class of data is kept, and who reaches it.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-STORE:
    title: Store
    level: Software item
    technology: "Rattle (DEC-0018), files (DEC-0017, proposed)"
    parts:
      EL-BACKUP:
        title: Backup and restore
        level: Component
      EL-COPIES:
        title: Enriched copies
        level: Component
      EL-FOLLOW:
        title: Follower
        level: Component
      EL-LASTING:
        title: Lasting records
        level: Component
      EL-OPENED:
        title: Opened project
        level: Component
        parts:
          EL-POINTS:
            title: Point follower
            level: Unit
      EL-OPREC:
        title: Operating records
        level: Component
      EL-PRODUCED:
        title: Produced results
        level: Component
      EL-QUEUE:
        title: Work queue
        level: Component
  EL-SVC:
    title: Analysis service
    level: Software item
    technology: "Rattle, Rust (DEC-0018)"
externals:
  EX-VAULT:
    title: Backup storage
    kind: System
interfaces:
  IF-COPY:
    title: Backup copies
    kind: Data
    provider: EX-VAULT
    users: [EL-BACKUP]
  IF-FEED:
    title: What happened
    kind: Stream
    provider: EL-FOLLOW
    users: [EL-SVC]
  IF-JOBQ:
    title: Work hand-out
    kind: Call
    provider: EL-QUEUE
    users: [EL-SVC]
  IF-LINKED:
    title: Questions to a project
    kind: Call
    provider: EL-OPENED
    users: [EL-SVC, EL-COPIES]
  IF-OPLOG:
    title: Operating log
    kind: Data
    provider: EL-OPREC
    users: [EL-SVC]
  IF-PAGES:
    title: Copies to read
    kind: Data
    provider: EL-COPIES
    users: [EL-SVC]
  IF-RECS:
    title: Lasting records access
    kind: Data
    provider: EL-LASTING
    users: [EL-FOLLOW, EL-OPENED, EL-QUEUE, EL-SVC]
  IF-RESULTS:
    title: Produced results access
    kind: Data
    provider: EL-PRODUCED
    users: [EL-OPENED, EL-SVC]
  IF-SNAP:
    title: Consistent copy
    kind: Data
    provider: EL-LASTING
    users: [EL-BACKUP]
  IF-WORDS:
    title: Word search
    kind: Call
    provider: EL-OPENED
    users: [EL-SVC]
```
<!-- end map -->
