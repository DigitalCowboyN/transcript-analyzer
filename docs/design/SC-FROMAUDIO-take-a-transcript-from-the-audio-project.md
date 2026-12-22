# SC-FROMAUDIO Take a transcript from the audio project

- **Realizes:** UC-01.4
- **Purpose:** Show what happens to times, labels, and confidences that come with a transcript.

## Steps

1. EX-AUDIO → EL-API: hands over a transcript with timed passages (IF-HAND)
2. EL-API → EL-SIGNIN: which program is this? (IF-ASKER)
3. EL-API → EL-PERMS: may it add to this project? (IF-MAY)
4. EL-API → EL-INTAKE: accept this document (IF-ADD)
5. EL-INTAKE → EL-INTAKE: sets aside times and labels that contradict each other or the text
6. EL-INTAKE → EL-LASTING: keep the original, then add one entry that accepts it with what came with it and asks for its analysis (IF-RECS)
7. EL-API → EX-AUDIO: its address, and what was set aside (IF-HAND)
8. EL-STEPS → EL-QUEUE: takes the work asked for with it (IF-JOBQ)
9. EL-STEPS → EL-PIPE: divide into turns by the passages given, and keep the given labels (IF-STEP)
