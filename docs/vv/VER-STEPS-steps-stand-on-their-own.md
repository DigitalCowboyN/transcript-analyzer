# VER-STEPS Steps stand on their own

- **Verifies:** DR-PIPE-001, DR-PIPE-002, DR-STEP-001, DR-REPEAT-001
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-REPLIES
- **Purpose:** Show that everything around the model gives the same answer every time.

## Procedure

Run each step twice on recorded inputs, then the whole reference run twice with recorded replies. Reattribute a passage, change what a reply responds to, and run the lens again. Plant a failure of each kind in each step.

## Pass when

Both runs give identical results and exports, the new findings carry the new speaker and rest on the reply as corrected, and each failure is marked as one that may pass or one that will not.
