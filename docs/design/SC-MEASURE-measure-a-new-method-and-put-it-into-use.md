# SC-MEASURE Measure a new method and put it into use

- **Realizes:** UC-08.1, UC-08.2, UC-08.3, UC-08.4
- **Purpose:** Show the only way a method gets into real use, and how corrections feed the reference set.

## Steps

1. EX-CODE → EL-RUNNER: starts a run, because the guidance changed (IF-TRIG)
2. EL-RUNNER → EL-GCHECK: are the reference answers sound? (IF-SOUND)
3. EL-RUNNER → EL-SVC: analyze each reference conversation with this version (IF-REFRUN)
4. EL-GATE → EX-AI: asks under testing access (IF-AIT)
5. EL-RUNNER → EL-SCORER: hands over the predictions (IF-PREDS)
6. EL-SCORER → EL-OVERLAP: which predictions rest on the same words as an answer? (IF-HITS)
7. EL-SCORER → EL-COMPARE: hands over the scorecard (IF-CARDS)
8. EL-COMPARE → EL-COMPARE: finds no score worse than the current method's by more than the tolerance
9. EL-COMPARE → EL-METHOD: puts the scorecard on record (IF-SCORED)
10. EX-OWNER → EL-WOWN: puts the version into use (IF-UI)
11. EL-WOWN → EL-API: the same (IF-APP)
12. EL-API → EL-METHOD: put it into use (IF-METHODS)
13. EX-OWNER → EL-EVAL: promotes a conversation people have since reviewed (IF-EVALCMD)
14. EL-PROMOTE → EL-SVC: fetches it with its corrected findings (IF-OFFER)
15. EL-PROMOTE → EL-GCHECK: do its answers agree with it? (IF-SOUND)
16. EL-PROMOTE → EL-GOLD: adds it to the private part (IF-ANSWERS)
