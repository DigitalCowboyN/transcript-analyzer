# SC-RETHINK Change what a reply was taken for

- **Realizes:** UC-05.5, UC-12.4, UC-16.3
- **Purpose:** Show one part of one statement's context being put right, and what rests on it being marked.

## Steps

1. EX-REV → EL-WREAD: opens the statement under a decision (IF-UI)
2. EL-WREAD → EL-WFIX: open the corrections for it (IF-MARKED)
3. EL-WFIX → EL-API: what rests on this? (IF-APP)
4. EL-API → EL-IMPACT: the same (IF-RESTS)
5. EL-IMPACT → EL-OPENED: everything linked to it, directly or through another (IF-LINKED)
6. EX-REV → EL-WFIX: this was only listening (IF-UI)
7. EL-WFIX → EL-API: sends the change with the version seen (IF-APP)
8. EL-API → EL-CORR: change this one part (IF-CHANGE)
9. EL-CORR → EL-LASTING: add the entry (IF-RECS)
10. EL-OPENED → EL-POINTS: where does the point stand without this reply? It is open again
11. EL-API → EL-IMPACT: what waits for another look? (IF-RESTS)
12. EL-API → EL-WFIX: the decision, now not accepted, and the minutes that hold it (IF-APP)
