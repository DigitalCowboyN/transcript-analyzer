# SC-ADDING Add a conversation and read its first findings

- **Realizes:** UC-01.1, UC-01.2, UC-02.1, UC-02.2, UC-02.3, UC-03.1, UC-03.2, UC-10.1, UC-11.2
- **Purpose:** Show how a transcript becomes findings. SC-DIVIDING and SC-ONELENS open up its two pipeline stages.

## Steps

1. EX-RES → EL-WEB: adds a transcript to a project (IF-UI)
2. EL-WEB → EL-API: submits it (IF-APP)
3. EL-API → EL-SIGNIN: who is asking? (IF-ASKER)
4. EL-API → EL-PERMS: may they add to this project? (IF-MAY)
5. EL-API → EL-INTAKE: accept this text (IF-ADD)
6. EL-INTAKE → EL-LASTING: keep the original, then add one entry that accepts it with its context and asks for its default lenses (IF-RECS)
7. EL-LASTING → EL-QUEUE: there is something to do (IF-RECS)
8. EL-API → EL-WEB: here is the conversation, and its analysis has begun (IF-APP)
9. EL-STEPS → EL-QUEUE: takes the work (IF-JOBQ)
10. EL-STEPS → EL-PIPE: find languages, turns, speakers, topics, what it holds, and what each statement means (IF-STEP)
11. EL-SPEAK → EL-GATE: who speaks each turn? (IF-OUTSIDE)
12. EL-GATE → EX-AI: the same, as the service wants it asked (IF-AIP)
13. EL-SURVEY → EL-JUDGE: is this a meeting? Does this stretch hold a decision? (IF-CHOOSE)
14. EL-MEANING → EL-JUDGE: what does this "okay" do? (IF-CHOOSE)
15. EL-STEPS → EL-PRODUCED: store the results of each step (IF-RESULTS)
16. EL-STEPS → EL-PIPE: apply each lens, side by side (IF-STEP)
17. EL-EXT → EL-GATE: find this lens's findings, with quotes (IF-OUTSIDE)
18. EL-GATE → EX-AI: the same, as the service wants it asked (IF-AIP)
19. EL-GROUND → EL-GROUND: looks up every quote and drops what has none
20. EL-STEPS → EL-PRODUCED: store the findings with their confidence, then finish the piece of work (IF-RESULTS)
21. EL-LASTING → EL-FOLLOW: the entry that says this run has finished (IF-RECS)
22. EL-FOLLOW → EL-API: for whoever has the project open (IF-FEED)
23. EL-API → EL-WLIVE: findings are there (IF-LIVE)
24. EL-FOLLOW → EL-NOTICE: for whoever has not (IF-FEED)
25. EL-NOTICE → EX-MAIL: tell the researcher, who has left (IF-SEND)

## When it goes otherwise

- The text is already in the project: step 5 answers with the conversation that is there, and
  nothing after it happens.
- The text cannot be read: step 5 refuses with the reason, and nothing is stored.
- A language is not supported: its passages are flagged at step 10 and left out of every step after it.
