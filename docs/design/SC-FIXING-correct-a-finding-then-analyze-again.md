# SC-FIXING Correct a finding, then analyze again

- **Realizes:** UC-04.1, UC-05.1, UC-05.2, UC-05.3, UC-05.4
- **Purpose:** Show how a correction outlasts the finding it was made on.

## Steps

1. EX-REV → EL-WREAD: picks an action item whose owner is wrong (IF-UI)
2. EL-WREAD → EL-WFIX: open the corrections for it (IF-MARKED)
3. EX-REV → EL-WFIX: changes the owner (IF-UI)
4. EL-WFIX → EL-API: sends the change with the version seen (IF-APP)
5. EL-API → EL-PERMS: may they correct here? (IF-MAY)
6. EL-API → EL-CORR: correct this, resting on these words (IF-CHANGE)
7. EL-CORR → EL-LASTING: add the correction as an entry, made on that version (IF-RECS)
8. EL-LASTING → EL-OPENED: lay it over the finding (IF-RECS)
9. EX-RES → EL-WEB: asks for the lens again with a better method (IF-UI)
10. EL-WEB → EL-API: apply the lens (IF-APP)
11. EL-API → EL-STEPS: start a run (IF-WORK)
12. EL-STEPS → EL-COMP: the conversation as corrected (IF-CURRENT)
13. EL-STEPS → EL-PIPE: apply the lens to it (IF-STEP)
14. EL-STEPS → EL-PRODUCED: store the new findings (IF-RESULTS)
15. EL-COMP → EL-CORR: which corrections apply, and to which new findings? (IF-CHANGE)
16. EL-CORR → EL-ANCHOR: match these to the new findings by their words (IF-REFIT)
17. EL-API → EL-WEB: the new findings, with the corrected owner still in place (IF-APP)
18. EX-REV → EL-WDESK: opens the review desk (IF-UI)
19. EL-WDESK → EL-API: what needs a look? (IF-APP)
20. EL-API → EL-REVIEW: the same (IF-DOUBT)
21. EL-REVIEW → EL-CORR: which corrections fit no finding now, and why? (IF-CHANGE)
