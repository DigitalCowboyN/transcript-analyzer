# SC-HOLDS Find out what an unknown conversation holds

- **Realizes:** UC-17.1, UC-17.2, UC-17.5
- **Purpose:** Show a transcript that came with nothing but a file name turning into something a person can place at a glance.

## Steps

1. EX-RES → EL-WLIB: adds "call 14.txt" and asks what it is (IF-UI)
2. EL-WLIB → EL-API: the same (IF-APP)
3. EL-API → EL-STEPS: make its map (IF-WORK)
4. EL-STEPS → EL-TOPIC: mark the topics (IF-STEP)
5. EL-STEPS → EL-SURVEY: what is it, and what does it hold? (IF-STEP)
6. EL-SURVEY → EL-GATE: what was it about, what was it for, what came of it? (IF-OUTSIDE)
7. EL-SURVEY → EL-JUDGE: is it an interview? A meeting? And for each stretch: does it hold a decision? A problem? (IF-CHOOSE)
8. EL-SURVEY → EL-JUDGE: given these three places, does the conversation hold a decision at all? (IF-CHOOSE)
9. EL-STEPS → EL-PRODUCED: store the map (IF-RESULTS)
10. EL-API → EL-WLIB: an interview (0.93), from s210 on a sales call (0.81); problems, wishes, and one promise; participant profile and promises would find something (IF-APP)
11. EX-RES → EL-WREAD: opens it at the promise (IF-UI)
12. EX-RES → EL-WFIX: that was no sales call, she only asked for the price (IF-UI)
13. EL-API → EL-CORR: an entry: not a sales call (IF-CHANGE)

## When it goes otherwise

- It fits no kind that is known: it says so, and describes the conversation in a few words.
- It was recorded as a meeting: that stays, and the library shows that it looks like an interview.
- Its statements are understood later: decisions and promises on the map then come from the points, and the map says so.
