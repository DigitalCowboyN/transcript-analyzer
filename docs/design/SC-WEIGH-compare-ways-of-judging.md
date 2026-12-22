# SC-WEIGH Compare ways of judging

- **Realizes:** UC-16.5
- **Purpose:** Show how it is settled who or what judges each kind of question (DEC-0051).

## Steps

1. EX-OWNER → EL-EVAL: compare these ways of judging (IF-EVALCMD)
2. EL-RUNNER → EL-GOLD: the statements that people marked, and the questions about them (IF-ANSWERS)
3. EL-RUNNER → EL-API: put each question to each way, three times (IF-REFRUN)
4. EL-JUDGE → EL-GATE: to a language model; to a decision model; to one after the other (IF-OUTSIDE)
5. EL-RUNNER → EL-SCORER: the answers of each, beside those of the people
6. EL-COMPARE → EX-OWNER: for each kind of question, who is right, who knows when it is not, at what cost (IF-EVALCMD)

## When it goes otherwise

- No way comes near people on some kind of question: that kind goes to people, and is shown as uncertain until one has answered.
