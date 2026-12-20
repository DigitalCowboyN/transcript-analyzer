# CLAUDE.md

Guidance for agents working in this repository.

## What this is
A fresh start on the transcript side of `interview_analyzer_chaining`: turn interview
transcripts into research data (goals, pain points, decisions, action items, quotes, speakers,
entities) where every item points back to the exact words in the transcript and a human can
correct anything. Early stage: the repo holds the sample corpus and the extraction-quality
eval. There is no extractor yet. Direction and open questions: `docs/rebuild-notes.md`.

## Commands
- Install: `pip install -e ".[dev]"`
- Tests: `pytest`
- Eval: `python -m evals.extraction check` (gold vs transcripts),
  `python -m evals.extraction score <pred_dir> [-v]`, `python -m evals.extraction oracle <dir>`
- Format: `black .` (line length 100)

## Layout
`data/samples/` — sample transcripts and `MANIFEST.md` (what each one is designed to test).
`evals/extraction/` — gold answers (`gold/*.yaml`) and the scorer; its README documents the
prediction format. `tests/` — tests for the eval itself. `docs/` — design notes.

## Rules
- Every extracted item carries verbatim quotes from its transcript. The eval only credits
  items whose quotes are found in the transcript.
- Never change gold answers to make a system pass. Change gold only when the transcript
  supports it, then run `python -m evals.extraction check` and `pytest`.
- Keep `evals/` independent of extractor code, so any system can be scored the same way.
- Human corrections are the only data that cannot be regenerated: never overwrite them.
