# IF-STEP Pipeline step

- **Kind:** Call
- **Provided by:** EL-PIPE
- **Used by:** EL-STEPS
- **Carries:** DA-TRN, DA-SPKR, DA-SEG, DA-FINDING
- **Responsibility:** Do one step of analysis on recorded inputs.

## Definition

Takes the step's name, the conversation as corrected, earlier steps' results, and the lens,
method, and language versions. Returns the step's results, or a failure marked short or lasting,
with a reason. Steps: language, turns, speakers, topics, and for each lens division into parts,
extraction, evidence, joining, second reading, confidence.

## DR-STEP-001 Fail in two ways

A failed step shall say whether trying again can help, and why it failed.

- **Satisfies:** DR-STEPS-007, DR-STEPS-004
- **Verification:** Test
- **Acceptance:** Every planted failure is marked as the test expects.
