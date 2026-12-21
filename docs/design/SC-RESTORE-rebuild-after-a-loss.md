# SC-RESTORE Rebuild after a loss

- **Realizes:** UC-10.5
- **Purpose:** Show what comes back from a copy, what is made again, and that what was removed stays removed.

## Steps

1. EL-BACKUP → EL-LASTING: everything to be kept, as of this moment (IF-SNAP)
2. EL-BACKUP → EX-VAULT: an encrypted copy (IF-COPY)
3. EL-BACKUP → EX-VAULT: a removal record, as soon as a removal is complete (IF-COPY)
4. EX-OWNER → EL-STORE: after a loss, starts a restore into an empty store (IF-INSTALL)
5. EL-BACKUP → EX-VAULT: the latest copy, and the removal records since (IF-COPY)
6. EL-BACKUP → EL-LASTING: loads the copy and applies the removals again (IF-SNAP)
7. EX-OWNER → EL-WOWN: asks for whatever results are missing (IF-UI)
8. EL-WOWN → EL-API: the same (IF-APP)
9. EL-API → EL-STEPS: run each from its record (IF-WORK)
10. EL-STEPS → EL-PIPE: apply the same lens version by the same method version (IF-STEP)
11. EL-COMP → EL-CORR: which corrections apply? (IF-CHANGE)
