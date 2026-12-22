# SC-OKAY Work out what an "okay" means

- **Realizes:** UC-02.4
- **Purpose:** Show how every statement gets its context, and how a short reply is kept from being taken for a yes.

## Steps

1. EL-STEPS → EL-STRUCT: divide into turns and statements (IF-STEP)
2. EL-STRUCT → EL-SPLIT: cut each turn, and number the statements
3. EL-STEPS → EL-MEANING: give every statement its context (IF-STEP)
4. EL-MEANING → EL-GATE: read the whole conversation, and return a line for every number (IF-OUTSIDE)
5. EL-GATE → EX-AI: the same, as the service wants it asked (IF-AIP)
6. EL-MEANING → EL-GATE: read again those with no answer, the short replies, and those a decision or promise rests on (IF-OUTSIDE)
7. EL-STEPS → EL-PRODUCED: store the statements and their context (IF-RESULTS)
8. EL-STEPS → EL-LASTING: an entry for each statement understood differently than before (IF-RECS)
9. EL-COPIES → EL-OPENED: the conversation as it now stands (IF-LINKED)

## When it goes otherwise

- The two readings differ: the statement is marked as doubtful with both, and comes to the review queue.
- A statement still has no context after the second time: the enriched copy says so at its number.
