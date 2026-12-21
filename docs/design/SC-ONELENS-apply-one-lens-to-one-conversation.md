# SC-ONELENS Apply one lens to one conversation

- **Realizes:** UC-03.1, UC-03.2, UC-03.3, UC-03.4, UC-04.1, UC-04.2
- **Purpose:** Show the pipeline's second stage from the inside: how a candidate becomes a finding.

## Steps

1. EL-STEPS → EL-COMP: the conversation as corrected, without its excluded passages (IF-CURRENT)
2. EL-STEPS → EL-RECIPE: a key for this step (IF-KEYED)
3. EL-STEPS → EL-USES: may this be analyzed, and sent out? (IF-USECHK)
4. EL-STEPS → EL-EXT: apply this lens (IF-STEP)
5. EL-EXT → EL-LENS: what does this version look for? (IF-LENSES)
6. EL-EXT → EL-PACKS: examples and cautions for these types in English (IF-LANGS)
7. EL-EXT → EL-GATE: find these, with quotes, in this shape (IF-OUTSIDE)
8. EL-GATE → EL-METHOD: which method is in use? (IF-METHODS)
9. EL-GATE → EX-AI: the request, with the conversation marked as material (IF-AIP)
10. EL-GATE → EL-COST: what it took (IF-BUDGET)
11. EL-EXT → EL-DATE: what date is "this Thursday"? (IF-DAYS)
12. EL-EXT → EL-NAMES: which of these names are forms of one? (IF-FORMS)
13. EL-STEPS → EL-GROUND: check these candidates (IF-STEP)
14. EL-GROUND → EL-QUOTE: where does each quote stand? (IF-FINDQ)
15. EL-STEPS → EL-SECOND: do the words support each finding? (IF-STEP)
16. EL-SECOND → EL-GATE: judge these against their quotes (IF-OUTSIDE)
17. EL-STEPS → EL-CONF: how sure is each? (IF-STEP)
18. EL-CONF → EL-METHOD: how often has this type been right with this method? (IF-METHODS)
19. EL-STEPS → EL-PRODUCED: store the findings under their key (IF-RESULTS)
