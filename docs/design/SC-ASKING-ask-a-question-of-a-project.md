# SC-ASKING Ask a question of a project

- **Realizes:** UC-06.4, UC-06.5
- **Purpose:** Show how an answer is held to what was said.

## Steps

1. EX-RES → EL-WASK: asks what customers said about exports (IF-UI)
2. EL-WASK → EL-API: sends the question (IF-APP)
3. EL-API → EL-PERMS: which projects may they view? (IF-MAY)
4. EL-API → EL-ASK: answer this from these projects (IF-FIND)
5. EL-ASK → EL-COMP: the conversations and findings as corrected (IF-CURRENT)
6. EL-ASK → EL-GATE: answer from this material only, in claims with quotes (IF-OUTSIDE)
7. EL-GATE → EX-AI: the same, as the service wants it asked (IF-AIP)
8. EL-ASK → EL-GROUND: is each quote there? (IF-PROOF)
9. EL-API → EL-WASK: the claims that hold, each with its evidence, or that there is no answer (IF-APP)

## When it goes otherwise

- The project is too large for one request: at step 6 the model is given means to look. It asks to search
  or to open a conversation, EL-ASK answers from EL-SEARCH and EL-COMP, and so on until it can
  answer or the limit is reached. The answer says how many conversations it drew on.
