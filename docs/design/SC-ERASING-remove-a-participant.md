# SC-ERASING Remove a participant

- **Realizes:** UC-09.1, UC-09.2, UC-09.3
- **Purpose:** Show how one person's words leave every part of the system, and what is left in place.

## Steps

1. EX-OWNER → EL-WOWN: asks what removing this participant would take (IF-UI)
2. EL-WOWN → EL-API: the same (IF-APP)
3. EL-API → EL-REMOVE: what would go? (IF-WIPE)
4. EX-OWNER → EL-WOWN: confirms (IF-UI)
5. EL-WOWN → EL-API: remove (IF-APP)
6. EL-API → EL-REMOVE: remove (IF-WIPE)
7. EL-REMOVE → EL-STEPS: stop every run that uses these conversations (IF-WORK)
8. EL-REMOVE → EL-PRODUCED: discard the findings, links, and themes that rest on their words (IF-RESULTS)
9. EL-REMOVE → EL-LASTING: empty the corrections and notes on their words, and blank the words themselves (IF-RECS)
10. EL-LASTING → EL-OPENED: read these conversations again, now without the words (IF-RECS)
11. EL-REMOVE → EL-STEPS: build again what rested on them only in part (IF-WORK)
12. EL-REMOVE → EL-OPREC: record what went and what had already left (IF-OPLOG)
13. EL-LASTING → EL-FOLLOW: the entry that says the removal is complete (IF-RECS)
14. EL-API → EL-WOWN: the confirmation (IF-APP)
15. EL-BACKUP → EX-VAULT: deletes copies older than the limit, which still held the words (IF-COPY)
