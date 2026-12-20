# CLAUDE.md

Guidance for agents working in this repository.

## What this is
A fresh start on the transcript side of `interview_analyzer_chaining`: turn interview
transcripts into research data (goals, pain points, decisions, action items, quotes, speakers,
entities) where every item points back to the exact words in the transcript and a human can
correct anything. Input is transcripts; audio is a separate project. Users are teams and the
individuals in them. Early stage: the repo holds the sample corpus, the extraction-quality eval,
the solution-agnostic requirements, and the first design decisions. There is no extractor yet. Direction and open
questions: `docs/rebuild-notes.md`.

## Commands
- Install: `pip install -e ".[dev]"`
- Tests: `pytest`
- Eval: `python -m evals.extraction check` (gold vs transcripts),
  `python -m evals.extraction score <pred_dir> [-v]`, `python -m evals.extraction oracle <dir>`
- Requirements: `python -m tools.requirements check`, `python -m tools.requirements tree`,
  `python -m tools.requirements index` (regenerates the requirements, decision, and policy
  indexes; run it after editing any of them, or `check` reports the index as out of date).
  `check` prints policy warnings and still passes; only errors fail it
- Format: `black .` (line length 100)

## Layout
`data/samples/` — sample transcripts and `MANIFEST.md` (what each one is designed to test).
`evals/extraction/` — gold answers (`gold/*.yaml`) and the scorer; its README documents the
prediction format. `docs/requirements/` — capabilities → use cases → requirements, the
solution-agnostic layer (its README gives the format and rules). `docs/design/` — the
solution-specific layer: one decision record per decision in `docs/design/decisions/` (its
README gives the format). `docs/policies/` — one record per policy on what each domain may
contain, each set to warn or block. `tools/requirements/` — the checker for all three. `tests/` — tests for the eval and the tools. `docs/` — design notes.

## Rules
- Every extracted item carries verbatim quotes from its transcript. The eval only credits
  items whose quotes are found in the transcript.
- Never change gold answers to make a system pass. Change gold only when the transcript
  supports it, then run `python -m evals.extraction check` and `pytest`.
- Keep `evals/` independent of extractor code, so any system can be scored the same way.
- Human corrections are the only data that cannot be regenerated: never overwrite them.
- Capabilities, use cases, and requirements stay solution-agnostic: no technology, product,
  format, or code, not even in Source lines. Anything solution-specific goes in the design
  layer only. Never renumber a requirement: retire it with `Status: retired`.
- A decision never replaces a requirement: every need it serves is also a requirement, and
  any sentence in it saying what must or shall be cites one. Treat policy warnings as real
  findings: fix them or say why not.
- Record each design choice as it is made, in its own decision record
  (`docs/design/decisions/DEC-NNNN-<slug>.md`), naming the requirements it satisfies. Never
  rewrite an accepted decision: supersede it with a new record. A choice the owner has not made
  is recorded as Proposed.
