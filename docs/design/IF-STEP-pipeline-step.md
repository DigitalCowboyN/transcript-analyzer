# IF-STEP Pipeline step

- **Kind:** Call
- **Provided by:** EL-PIPE
- **Answered by:** EL-ROUTE, EL-STRUCT, EL-SPEAK, EL-TOPIC, EL-SURVEY, EL-PLAN, EL-MEANING, EL-EXT, EL-GROUND, EL-JOIN, EL-SECOND, EL-CONF
- **Carries:** DA-TRN, DA-SPKR, DA-SEG, DA-FINDING, DA-STMT, DA-CTX, DA-POINT, DA-MAP
- **Responsibility:** Do one step of analysis on recorded inputs.

## Definition

Takes the step's name, the conversation as corrected, earlier steps' results, and the lens,
method, and language versions. Returns the step's results, or a failure marked short or lasting,
with a reason. Steps: language, turns with statements, speakers, topics, the map of what it holds, division into parts, meaning
of statements with the points they act on, and for each lens extraction, evidence, joining, second reading, confidence.

## DR-STEP-001 Fail in two ways

A failed step shall say whether trying again can help, and why it failed.

- **Satisfies:** DR-STEPS-007, DR-STEPS-004
- **Acceptance:** Every planted failure is marked as the test expects.
