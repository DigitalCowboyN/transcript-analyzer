# SC-DIVIDING Divide a conversation into turns, speakers, and topics

- **Realizes:** UC-02.1, UC-02.2, UC-02.3
- **Purpose:** Show the pipeline's first stage from the inside, for an English transcript with no labels.

## Steps

1. EL-STEPS → EL-RECIPE: a key for this step, from everything that goes in (IF-KEYED)
2. EL-STEPS → EL-PRODUCED: is there a result under this key already? (IF-RESULTS)
3. EL-STEPS → EL-ROUTE: which language is each passage in? (IF-STEP)
4. EL-STEPS → EL-STRUCT: divide this into turns (IF-STEP)
5. EL-STRUCT → EL-PACKS: which marks follow a label in English? (IF-LANGS)
6. EL-STRUCT → EL-TURN: cut at the labels; there are none, so this is one turn (IF-CUT)
7. EL-STEPS → EL-SPEAK: who is speaking? (IF-STEP)
8. EL-SPEAK → EL-GATE: where does the voice change, and whose is each? (IF-OUTSIDE)
9. EL-SPEAK → EL-TURN: cut again, at the first words of each turn (IF-CUT)
10. EL-STEPS → EL-TOPIC: mark the topics (IF-STEP)
11. EL-TOPIC → EL-GATE: where does the subject change? (IF-OUTSIDE)
12. EL-STEPS → EL-PRODUCED: store each step's result under its key (IF-RESULTS)
