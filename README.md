# transcript-analyzer

Turn interview transcripts into research data you can defend: every goal, pain point,
decision, action item, and quote points back to the exact words someone said, and a human can
correct anything the model got wrong.

This is a fresh start on the transcript side of
[interview_analyzer_chaining](https://github.com/DigitalCowboyN/interview_analyzer_chaining).
It starts with the quality test rather than the pipeline. The sample transcripts and their
hand-checked answers come first, so anything built here is measured from day one.

## Status

| Part | State |
| --- | --- |
| Sample corpus (`data/samples/`) | 5 authored transcripts; `MANIFEST.md` says what each one tests |
| Extraction-quality eval (`evals/extraction/`) | answer files + scorer; perfect answers score 100% |
| Requirements (`docs/requirements/`) | first draft, solution-agnostic: [every capability, use case, and requirement](docs/requirements/INDEX.md) |
| Design (`docs/design/`) | [format set](docs/design/README.md): nine record kinds across five levels, System to Unit (elements, externals, interfaces, data items, scenarios, state machines, deployment nodes, crosscutting concepts, views), holding design requirements traced up to intent, with each view a YAML map written from the records; no records yet |
| Decisions (`docs/decisions/`) | [thirteen](docs/decisions/INDEX.md), each stating what it applies to: the owner's answers (transcripts only, teams and individuals, language plugins with English built in, separate testing access to outside services), the hand-off from the audio project, how the domains, scopes, and policies work, and how design breaks down, maps its views, and records units |
| Policies (`docs/policies/`) | [seven, all set to warn](docs/policies/INDEX.md), each scoped and resting on a decision |
| Extractor | not started |

## Quick start

```bash
pip install -e ".[dev]"
python -m evals.extraction check                     # gold answers match their transcripts
python -m evals.extraction oracle predictions/oracle  # write perfect predictions (format example)
python -m evals.extraction score predictions/oracle   # scorecard
python -m tools.requirements tree                    # capabilities → use cases → requirements
python -m tools.requirements index                   # regenerate the indexes
pytest
```

To score a system, write one JSON file per transcript in the format described in
[`evals/extraction/README.md`](evals/extraction/README.md), then run
`python -m evals.extraction score <dir> -v`.

## What's next

[`docs/requirements/`](docs/requirements/README.md) says what the system must do, without
saying how. [`docs/design/`](docs/design/README.md) will hold the chosen solution, worked in
[its order](docs/design/README.md#order-of-work): the System and its context, its software items
and their interfaces, data, scenarios, and deployment, then components and the units that need
records, each design requirement traced up to intent. Each choice made on the way gets a
record in [`docs/decisions/`](docs/decisions/README.md).
[`docs/rebuild-notes.md`](docs/rebuild-notes.md) lists the starting principles, the open
questions, and the next steps: add real transcripts to the eval, then prototype a
whole-transcript extractor and score it.

## Provenance

The sample corpus, the gold answers, and the eval were ported from `interview_analyzer_chaining`
at commit `329b936` (branch `claude/beautiful-pasteur-99uzy5`).
