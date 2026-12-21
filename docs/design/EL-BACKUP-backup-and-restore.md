# EL-BACKUP Backup and restore

- **Level:** Component
- **Parent:** EL-STORE
- **Responsibility:** Keep a copy elsewhere, and bring it back.

## DR-BACKUP-001 Copy lasting records away

The backup part shall copy lasting and operating records to backup storage often enough to lose no more than the target.

- **Satisfies:** REQ-10.5.3
- **Verification:** Test
- **Acceptance:** After a simulated loss, the restored project is complete up to the target point (OQ-4).

## DR-BACKUP-002 Prove that restoring works

The backup part shall restore the latest copy into an empty store on a schedule, and report whether it is complete.

- **Derived:** A backup that has never been restored is a guess.
- **Verification:** Test
- **Acceptance:** A damaged copy is reported at the next scheduled restore.

## DR-BACKUP-003 Let removals reach the copies

The backup part shall delete copies older than a set number of days, and apply removals again to anything it restores.

- **Satisfies:** DR-SYS-012
- **Verification:** Test
- **Acceptance:** A conversation removed after a copy was made is absent from a store restored from that copy.

## DR-BACKUP-004 Send removal records ahead

The backup part shall copy each removal record to backup storage as soon as the removal is complete, apart from the regular copies.

- **Satisfies:** DR-SYS-012
- **Rationale:** Without it, a loss before the next regular copy would bring back what was removed, with nothing left to say so.
- **Verification:** Test
- **Acceptance:** After a removal, then a loss before the next regular copy, the restored store is still without what was removed.

## DR-BACKUP-005 Copy the results people have seen

The backup part shall copy the result sets that people have seen, along with the lasting records.

- **Satisfies:** REQ-05.4.3
- **Rationale:** A model does not give the same answer twice, so the analysis as people saw it cannot be made again.
- **Verification:** Test
- **Acceptance:** After a restore, the analysis as it stood before a given correction can still be shown.
