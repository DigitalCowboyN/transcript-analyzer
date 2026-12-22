# EL-LASTING Lasting records

- **Level:** Component
- **Parent:** EL-STORE
- **Responsibility:** Hold what people gave, changed, and asked for, and every change to a statement's context, as original texts and logs of entries.

## How it works

An entry is one line: its number in the log, its number in the project, who, when, what, the version it was made on, and a fingerprint of
the line. It is accepted once it is on the disk. How things stand is worked out from the entries when a project is opened. The
enriched copies hold it, and can be written anew from the entries.

## DR-LASTING-001 Never lose an accepted record

The lasting records part shall confirm a write only when it would survive a power cut.

- **Satisfies:** DR-SYS-010
- **Acceptance:** Cutting power right after a confirmation loses nothing confirmed.

## DR-LASTING-002 Only add to the log

The lasting records part shall refuse any change or deletion of a log entry, except by the remover.

- **Satisfies:** REQ-05.4.1
- **Acceptance:** An attempt with the service's everyday credentials is refused.

## DR-LASTING-003 Refuse a changed original

The lasting records part shall refuse any change to a stored original, except the blanking of a removed participant's words.

- **Satisfies:** REQ-01.1.2, DR-SYS-001
- **Acceptance:** An update with the service's everyday credentials is refused.

## DR-LASTING-004 Number entries without a gap

The lasting records part shall give each entry the next number in its log and the next in its project.

- **Satisfies:** REQ-05.4.1
- **Rationale:** A missing number then shows that something is missing.
- **Acceptance:** With eight writers at one conversation, every confirmed entry is there, and the numbers have no gap and no repeat.

## DR-LASTING-005 Say when something came first

The lasting records part shall refuse a change made on a version that is no longer the last, and return the entries made since.

- **Satisfies:** REQ-07.3.4
- **Acceptance:** Of two changes sent at once on the same version, one is accepted, and the other comes back with the first.

## DR-LASTING-006 Take nothing half-written for true

The lasting records part shall drop an unfinished last entry when it opens a log, and name any other entry that does not fit its fingerprint.

- **Satisfies:** DR-STORE-002
- **Acceptance:** A log cut at each byte of its last entry opens as it was before that entry, and a byte changed anywhere else is reported with its place.

## DR-LASTING-007 Have the files to itself

The lasting records part shall refuse to start on files that another running store holds.

- **Derived:** Two programs adding to one log would give one number twice.
- **Acceptance:** A second store started on the same files stops with that reason.
