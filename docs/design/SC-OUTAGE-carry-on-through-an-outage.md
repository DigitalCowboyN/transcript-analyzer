# SC-OUTAGE Carry on through an outage

- **Realizes:** UC-10.2, UC-10.3, UC-10.4
- **Purpose:** Show what is kept and what is tried when the outside service stops answering.

## Steps

1. EL-STEPS → EL-COST: may this run start, given its estimate and the limit? (IF-BUDGET)
2. EL-STEPS → EL-PIPE: apply the second of three lenses (IF-STEP)
3. EL-EXT → EL-GATE: find this lens's findings (IF-OUTSIDE)
4. EL-GATE → EX-AI: gets no answer (IF-AIP)
5. EL-GATE → EL-METHOD: is there a scored alternative? (IF-METHODS)
6. EL-GATE → EL-EXT: unavailable, for now (IF-OUTSIDE)
7. EL-STEPS → EL-QUEUE: gives the step back, to be tried later (IF-JOBQ)
8. EL-STEPS → EL-OPREC: records the stage and the reason (IF-OPLOG)
9. EL-API → EL-WLIVE: shows the stage and the reason (IF-LIVE)
10. EL-STEPS → EL-QUEUE: takes the step again once its time has come (IF-JOBQ)
11. EL-STEPS → EL-PIPE: applies the second lens, with the first untouched (IF-STEP)

## When it goes otherwise

- A scored alternative exists at step 5: the gateway uses it, and each finding names it.
- The outage outlasts every try: the run stops with the reason, the researcher is told, and it
  can be resumed from the step that failed.
