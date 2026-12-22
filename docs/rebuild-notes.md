# Rebuild notes

Starting points for rebuilding the transcript side of `interview_analyzer_chaining`, from a
review of that project in December 2026. They are where the design started, not what it says:
it has since taken up, changed, or dropped each of them. The [decisions](decisions/INDEX.md)
record what was chosen, and the [design review](design/reviews/2026-12-21-first-full-design.md) says why.

## Why rebuild

The old pipeline was shaped by older model limits. It made one LLM call per sentence per
dimension (about 1,500 calls for a 3,800-token interview), guessed speakers in 40-sentence
windows, and ran on EventStoreDB, Neo4j, Redis, and Celery. About 40% of its code was event
plumbing. Its 1,700+ unit tests checked plumbing with the model mocked; nothing measured
whether the output was right. That is why this repo starts with the eval.

## Keep from the old project

- Every item tied to the exact source words, with the model that produced it.
- Corrections never overwrite the original, and a corrected item survives reruns.
- Lenses (meeting minutes, persona, ...) defined as configuration, not code.
- Markdown export (one file per item, with metadata, linking back to the transcript).
- Quality measured against hand-checked answers.

## Proposed starting points

1. **Real transcripts before judging anything.** The five samples are authored and easy (every
   shared-mic line names its speaker). Add two or three real, anonymized transcripts with gold
   answers so the eval separates good systems from great ones.
2. **Anchor corrections to quotes, not item IDs.** The old system keyed a correction to "item N
   the model returned for utterance X", which breaks when a rerun reorders items or the model
   changes. Match a correction to new output by quote overlap, the way the eval matches items.
3. **Keep what can't be regenerated; cache the rest.** Durable, with history: transcripts,
   human corrections, gold answers. Disposable: every model output, cached by transcript,
   lens version, prompt, and model. (Markdown output in git is one way to get the history.)
4. **Run lenses on demand.** Store transcripts and run a lens when asked; no up-front
   per-sentence enrichment layer. Give each call the whole transcript.
5. **No search index, embeddings, or graph database to start.** Dozens of interviews fit in one
   prompt; "ask the corpus" can start as "the transcripts in context, answer with citations".
   Add retrieval when the corpus outgrows the context window.
6. **Choose the model by eval score.** With about ten calls per lens instead of thousands, a
   stronger model costs little per interview. One provider; no mixing outputs across models.
7. **Tighter lens categories.** Give each category a one-line definition and an example, and add
   feature requests as their own persona category (the goal / pain point / request boundary was
   the hardest part of writing the gold).

## Open questions

Both were answered on 2026-12-20; `docs/requirements/README.md` (Decisions) records the answers
and what they changed.

- **What are the real inputs?** Transcripts. Audio is its own project, which hands this one
  transcripts. The eval still needs an unlabelled-speaker task for text that arrives without
  speaker labels.
- **Who is it for?** Teams, and individuals in them with needs of their own: personal notes,
  meetings, user or customer interviews, and team material used in individual work.

## Next steps

0. Done (first drafts): the solution-agnostic requirements in `docs/requirements/` and the
   design in `docs/design/`. Settle how meaning is judged (OQ-9), the targets (OQ-4), and retention
   (OQ-6).
1. Run the trial of DEC-0051. Then build the first slice named in the design review: a whole-transcript extractor whose quotes
   are checked, writing the eval's prediction format. Score it.
2. Add real transcripts and their gold answers, in a private part of the reference set
   (DEC-0038). None go in this public repository.
3. Optionally score the old pipeline the same way, via a converter from its Markdown export.

## Eval gaps to close

These are now requirements (REQ-08.1.9, REQ-08.1.10) with a place in the design (DR-SCORER-008 to DR-SCORER-010): topic segments, cross-file person linking (Maya Chen, Jordan Alvarez, and Priya Nandan each
appear in two files; Priya Nair is a different person), speaker attribution on unlabelled text,
and a judge for item wording (today only grounding is scored).
