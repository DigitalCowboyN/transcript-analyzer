# transcript-analyzer

Turn interview transcripts into research data you can defend: every goal, pain point,
decision, action item, and quote points back to the exact words someone said, and a human can
correct anything the model got wrong. At its heart it finds out what people mean, which is often not what their words say, and
checks that it understood. An "okay" is kept as what it did: whose promise it accepted, about what, and by when.
[These requests about one meeting](data/examples/one-meeting/asked.txt) show what that looks like.

This is a fresh start on the transcript side of
[interview_analyzer_chaining](https://github.com/DigitalCowboyN/interview_analyzer_chaining).
It starts with the quality test rather than the pipeline. The sample transcripts and their
hand-checked answers come first, so anything built here is measured from day one.

## Status

| Part | State |
| --- | --- |
| Sample corpus (`data/samples/`) | 5 authored transcripts; `MANIFEST.md` says what each one tests |
| Examples (`data/examples/`) | one meeting as the system is to keep it: what it is and holds, what each statement means, the points on the table, a history, three artifacts, and [some requests with their replies](data/examples/one-meeting/asked.txt); and a board meeting of which [three readers may see different things](data/examples/board-meeting/seen.txt); made by hand |
| Extraction-quality eval (`evals/extraction/`) | answer files + scorer; perfect answers score 100% |
| Requirements (`docs/requirements/`) | first draft, solution-agnostic: [every capability, use case, and requirement](docs/requirements/INDEX.md) |
| Design (`docs/design/`) | [first full design](docs/design/README.md): the System, its five software items, their components, and the units that need records, with the interfaces, data, scenarios, state machines, deployment, and crosscutting concepts; every requirement of intent is met by a design requirement; only part of the evaluation tool is built |
| Decisions (`docs/decisions/`) | [every one](docs/decisions/INDEX.md) states what it applies to: what the owner has chosen (Accepted), and what still needs an answer, with a recommendation (Proposed) |
| Policies (`docs/policies/`) | [the standard ones](docs/policies/INDEX.md), all set to warn |
| Verification and validation (`docs/vv/`) | [cases for every design requirement and capability](docs/vv/INDEX.md), written before the code; three have tests so far |
| Extractor | not started |

## Quick start

```bash
cargo extraction check                                # gold answers match their transcripts
cargo extraction oracle predictions/oracle            # write perfect predictions (format example)
cargo extraction score predictions/oracle             # scorecard
cargo test

tar -xzf vendor/context-records-0.4.0.crate -C /tmp && cargo install --locked --path /tmp/context-records-0.4.0
context-records tree                                 # capabilities → use cases → requirements
context-records about EL-SCORER                      # what a part is linked to, and what governs it
context-records code                                 # how the code's parts interact, beside the design
context-records index                                # rewrite the indexes that changed
```

Both programs need [Rust](https://rustup.rs) 1.88 or later and nothing else. They are written in what Rust and
[Rattle](https://github.com/anthropics/rattle) have in common.

To score a system, write one JSON file per transcript in the format described in
[`evals/extraction/README.md`](evals/extraction/README.md), then run
`cargo extraction score <dir> -v`.

## What's next

[`docs/requirements/`](docs/requirements/README.md) says what the system must do, without
saying how. [`docs/design/`](docs/design/README.md) holds the solution proposed for it. Next:

1. **Find out how meaning is best judged**, by [a trial](docs/design/reviews/2026-12-22-what-people-mean.md#the-trial) that sets a language model, a decision model, and people side by side,
   after [a check](docs/design/reviews/2026-12-22-which-decision-model.md) that the decision model is good enough to be tried
   ([DEC-0051](docs/decisions/DEC-0051-how-meaning-is-judged-is-settled-by-a-trial.md)). Everything else rests on it.
2. Settle the [open questions](docs/requirements/README.md#open-questions), and seven proposed decisions:
   [DEC-0053](docs/decisions/DEC-0053-a-conversation-is-mapped-before-it-is-analyzed-kind-by-kind.md), on finding out what a conversation is about,
   [DEC-0054](docs/decisions/DEC-0054-past-conversations-are-looked-through-as-one-piece-of-work.md), on running a new analysis over past conversations, and
   [DEC-0055 to DEC-0059](docs/decisions/DEC-0055-a-conversation-belongs-to-a-custodian-and-projects-are-given-it.md), on whose a conversation is and who may see what of it,
   with [an example](data/examples/board-meeting/README.md): one board meeting, and three readers.
3. Build the smallest part that can be scored: from a transcript to findings whose quotes are
   checked, run by the evaluation tool. The [design review](docs/design/reviews/2026-12-21-first-full-design.md#where-to-begin-building)
   names its parts.
4. Add real transcripts to the reference set, kept private, and score it on those too.

[`docs/rebuild-notes.md`](docs/rebuild-notes.md) keeps the starting principles the design grew from.

## Provenance

The sample corpus, the gold answers, and the eval were ported from `interview_analyzer_chaining`
at commit `329b936` (branch `claude/beautiful-pasteur-99uzy5`).
