# EL-PIPE Analysis pipeline

- **Level:** Component
- **Parent:** EL-SVC
- **Responsibility:** Turn a transcript into turns, speakers, topics, and grounded findings, one step at a time.

## Steps

| Order | Step | By |
| --- | --- | --- |
| 1 | Accept the transcript and read what came with it | EL-INTAKE |
| 2 | Identify the language of each passage and choose its support | EL-ROUTE |
| 3 | Divide into turns | EL-STRUCT, EL-TURN |
| 4 | Work out who spoke | EL-SPEAK |
| 5 | Mark topics | EL-TOPIC |
| 6 | Apply each lens asked for, side by side | EL-EXT |
| 7 | Look up every quote and drop what has none | EL-GROUND |
| 8 | Judge whether the quotes support what is left | EL-SECOND |
| 9 | Give each result a confidence | EL-CONF |
Steps 2 to 5 run once for each conversation. Steps 6 to 9 run for each lens.

## DR-PIPE-001 Keep steps separate

Each pipeline step shall take only recorded inputs and return its result to the job runner, changing nothing else.

- **Satisfies:** REQ-10.5.2, REQ-10.2.2
- **Rationale:** A step that depends on nothing hidden can be run again, or skipped when its inputs have not changed.
- **Verification:** Test
- **Acceptance:** Running any step twice on the same recorded inputs with a scripted outside service gives the same result.

## DR-PIPE-002 Work on the corrected conversation

The pipeline shall take turns, speakers, wording, and exclusions as people have corrected them.

- **Satisfies:** REQ-05.2.1, REQ-05.2.3
- **Verification:** Test
- **Acceptance:** After a passage is reattributed and the lens run again, its findings carry the new speaker.
