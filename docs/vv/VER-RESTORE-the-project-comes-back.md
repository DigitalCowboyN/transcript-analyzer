# VER-RESTORE The project comes back

- **Verifies:** DR-BACKUP-001, DR-BACKUP-002, DR-BACKUP-003, DR-BACKUP-004, DR-BACKUP-005, DR-SNAP-001, DR-COPY-001, DR-SYS-014
- **Method:** Test
- **Level:** System test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show a backup by using it.

## Procedure

Take copies during heavy writing, damage one, remove a conversation after another, lose the store, and restore on an empty machine.

## Pass when

Every lasting record is back up to the target point (OQ-4), every file that an entry names is there, the damaged copy was reported, what was removed stays removed, a past analysis can still be shown, and the copy itself cannot be read without its key.
