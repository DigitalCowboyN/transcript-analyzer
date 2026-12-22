# CLAUDE.md

Guidance for agents working in this repository.

## What this is
A fresh start on the transcript side of `interview_analyzer_chaining`: turn interview
transcripts into research data (goals, pain points, decisions, action items, quotes, speakers,
entities) where every item points back to the exact words in the transcript and a human can
correct anything. Input is transcripts; audio is a separate project. Users are teams and the
individuals in them. Early stage: the repo holds the sample corpus, the extraction-quality eval,
the solution-agnostic requirements, the decisions and policies, and a first full design. Nothing
in the design is built yet, and most of its decisions are Proposed: check a decision's status
before building on it. Where to begin reading: `docs/design/README.md`. How the design came
about, and where to begin building: `docs/design/reviews/`.

## Commands
- Install: `pip install -e ".[dev]"`
- Tests: `pytest`
- Eval: `python -m evals.extraction check` (gold vs transcripts),
  `python -m evals.extraction score <pred_dir> [-v]`, `python -m evals.extraction oracle <dir>`
- Requirements: `python -m tools.requirements check`, `python -m tools.requirements tree`,
  `python -m tools.requirements index` (regenerates the index of every domain; run it after
  editing any record, or `check` reports an index as out of date).
  `check` prints policy warnings and still passes; only errors fail it
- Format: `black .` (line length 100)

## Layout
`data/samples/` — sample transcripts and `MANIFEST.md` (what each one is designed to test).
`evals/extraction/` — gold answers (`gold/*.yaml`) and the scorer; its README documents the
prediction format. Knowledge is kept in four domains, each a folder of records with its own README (format and
rules) and generated `INDEX.md`: `docs/requirements/` (intent: capabilities → use cases →
requirements, solution-agnostic); `docs/design/` (the chosen solution by level, System to Unit,
and by aspect, in nine record kinds: elements `EL`, externals `EX`, interfaces `IF`, data items
`DA`, scenarios `SC`, state machines `SM`, deployment nodes `ND`, crosscutting concepts `CC`, and
views `VW`, most holding design requirements `DR-<CODE>-NNN` traced up to what they satisfy); `docs/decisions/`
(one record per decision, `DEC-NNNN`, each stating what it applies to); `docs/policies/` (one
record per rule, `POL-NNNN`: scope, check, Warn or Block, and the decision it rests on).
`tools/requirements/` — the checker for all four (shared with context-engine; keep the two
copies identical). `tests/` — tests for the eval and the tools. `docs/rebuild-notes.md` —
direction and open questions.

## Rules
- Every extracted item carries verbatim quotes from its transcript. The eval only credits
  items whose quotes are found in the transcript.
- Never change gold answers to make a system pass. Change gold only when the transcript
  supports it, then run `python -m evals.extraction check` and `pytest`.
- Keep `evals/` independent of extractor code, so any system can be scored the same way.
- Human corrections are the only data that cannot be regenerated: never overwrite them.
- Decisions and policies are domains of their own, not design and not requirements. Design
  has requirements of its own (design requirements), held in the design records they concern.
- Capabilities, use cases, and requirements stay solution-agnostic: no technology, product,
  format, or code, not even in Source lines, and no reference to design, decisions, or
  policies. Solution-specific content goes in design records and decision records. Never
  renumber a requirement or design requirement: retire it with `Status: retired`.
- A decision never replaces a requirement: every need it serves is also a requirement, and
  any sentence in it saying what must or shall be cites one. Treat policy warnings as real
  findings: fix them or say why not.
- Record each choice as it is made, in its own decision record
  (`docs/decisions/DEC-NNNN-<slug>.md`), with `Applies to` naming its scope: a domain, items,
  `trace up from`/`trace down from` an item, or a `neighborhood of` one. Edit a
  decision in place until the owner declares a baseline, a state others rely on; none is declared
  yet. After one, supersede it with a new record. A choice the owner has not made is
  recorded as Proposed.
- Each design requirement names what it satisfies (intent requirements, or design requirements
  of a record that covers its own: an element above it, or an interface, data item, scenario,
  state machine, node, or crosscutting concept attached to it or above it) or is marked Derived
  with the reason. Views are YAML maps written from the records by the index command, never by
  hand, and no diagram notation goes in the records.
