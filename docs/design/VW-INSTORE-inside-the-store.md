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
    technology: "PostgreSQL (DEC-0017, proposed)"
    parts:
      EL-BACKUP:
        title: Backup and restore
        level: Component
      EL-INDEX:
        title: Word index
        level: Component
      EL-LASTING:
        title: Lasting records
        level: Component
      EL-OPREC:
        title: Operating records
        level: Component
      EL-OUTBOX:
        title: Record of what happened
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
    technology: "Python (DEC-0018, proposed)"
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
    provider: EL-OUTBOX
    users: [EL-SVC]
  IF-JOBQ:
    title: Work hand-out
    kind: Call
    provider: EL-QUEUE
    users: [EL-SVC]
  IF-KEEPUP:
    title: Index upkeep
    kind: Call
    provider: EL-INDEX
    users: [EL-LASTING]
  IF-OPLOG:
    title: Operating log
    kind: Data
    provider: EL-OPREC
    users: [EL-SVC]
  IF-RECS:
    title: Lasting records access
    kind: Data
    provider: EL-LASTING
    users: [EL-SVC]
  IF-RESULTS:
    title: Produced results access
    kind: Data
    provider: EL-PRODUCED
    users: [EL-SVC]
  IF-TELL:
    title: Something happened
    kind: Data
    provider: EL-OUTBOX
    users: [EL-SVC]
  IF-WORDS:
    title: Word search
    kind: Call
    provider: EL-INDEX
    users: [EL-SVC]
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-STORE:
    title: Store
    level: Software item
    technology: "PostgreSQL (DEC-0017, proposed)"
    parts:
      EL-BACKUP:
        title: Backup and restore
        level: Component
      EL-INDEX:
        title: Word index
        level: Component
      EL-LASTING:
        title: Lasting records
        level: Component
      EL-OPREC:
        title: Operating records
        level: Component
      EL-OUTBOX:
        title: Record of what happened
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
    technology: "Python (DEC-0018, proposed)"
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
    provider: EL-OUTBOX
    users: [EL-SVC]
  IF-JOBQ:
    title: Work hand-out
    kind: Call
    provider: EL-QUEUE
    users: [EL-SVC]
  IF-KEEPUP:
    title: Index upkeep
    kind: Call
    provider: EL-INDEX
    users: [EL-LASTING]
  IF-OPLOG:
    title: Operating log
    kind: Data
    provider: EL-OPREC
    users: [EL-SVC]
  IF-RECS:
    title: Lasting records access
    kind: Data
    provider: EL-LASTING
    users: [EL-SVC]
  IF-RESULTS:
    title: Produced results access
    kind: Data
    provider: EL-PRODUCED
    users: [EL-SVC]
  IF-TELL:
    title: Something happened
    kind: Data
    provider: EL-OUTBOX
    users: [EL-SVC]
  IF-WORDS:
    title: Word search
    kind: Call
    provider: EL-INDEX
    users: [EL-SVC]
```
<!-- end map -->
