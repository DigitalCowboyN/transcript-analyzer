# EL-PIPE Analysis pipeline

- **Level:** Component
- **Parent:** EL-SVC
- **Responsibility:** Turn a transcript into turns, speakers, topics, a map of what it holds, statements whose meaning is known, and grounded findings, one step at a time.

## Steps

| Order | Step | By |
| --- | --- | --- |
| 1 | Accept the transcript and read what came with it | EL-INTAKE |
| 2 | Identify the language of each passage and choose its support | EL-ROUTE |
| 3 | Divide into turns, and those into statements | EL-STRUCT, EL-TURN, EL-SPLIT |
| 4 | Work out who spoke | EL-SPEAK |
| 5 | Mark topics | EL-TOPIC |
| 6 | Find out what it is, what it is about, and which kinds of content it holds where | EL-SURVEY, EL-JUDGE |
| 7 | Decide whether to read it whole or in parts | EL-PLAN |
| 8 | Find out what every statement means, and what it does to the points on the table | EL-MEANING, EL-JUDGE |
| 9 | Put on the map what follows from that | EL-SURVEY |
| 10 | Apply each lens asked for, lenses and parts side by side, and group the forms of each name | EL-EXT, EL-NAMES |
| 11 | Look up every quote and drop what has none | EL-GROUND |
| 12 | Where there were parts, join what they gave | EL-JOIN |
| 13 | Judge whether the quotes support what is left | EL-SECOND |
| 14 | Give each result a confidence | EL-CONF |

Steps 2 to 9 run once for each conversation, and steps 10 to 14 for each lens. Step 6 asks again only about a kind of content
that is new (DR-SURVEY-010). Step 7 is taken again for a lens whose method reads less far. Most conversations are read whole, and
for them steps 7 and 12 change nothing. A first pass over many conversations goes no further than step 6 for those it
passes over (DR-STEPS-011).

## DR-PIPE-001 Keep steps separate

Each pipeline step shall take only recorded inputs and return its result to the job runner, changing nothing else.

- **Satisfies:** REQ-10.5.2, REQ-10.2.2
- **Rationale:** A step that depends on nothing hidden can be run again, or skipped when its inputs have not changed.
- **Met by:** every part
- **Acceptance:** Running any step twice on the same recorded inputs with a scripted outside service gives the same result.

## DR-PIPE-002 Work on the corrected conversation

The pipeline shall take turns, speakers, statements and their context, wording, and exclusions as people have corrected them.

- **Satisfies:** REQ-05.2.1, REQ-05.2.3
- **Met by:** the whole: the job runner hands each step the conversation as corrected (IF-STEP), and no step reads it from anywhere else
- **Acceptance:** After a passage is reattributed and the lens run again, its findings carry the new speaker.
