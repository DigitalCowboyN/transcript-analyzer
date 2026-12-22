# Extraction-quality eval

Does the system pull the *right* things out of a transcript? This eval scores real output
against hand-checked answers for the sample transcripts in `data/samples/` (their ground truth is described in
`data/samples/MANIFEST.md`).

It has no dependency on any extractor. Any system (the old `interview_analyzer_chaining`
pipeline, an extractor in this repo, a one-off prompt) can be scored, as long as it writes the prediction format below.

```bash
cargo extraction check                # gold quotes really occur in the transcripts
cargo extraction oracle /tmp/oracle   # a perfect prediction set: a format example
cargo extraction score /tmp/oracle    # scorecard (100% everywhere for the oracle)
cargo extraction score PRED_DIR -v    # plus every miss and bad prediction
```

## What is scored

| Task | Transcripts | Gold |
| --- | --- | --- |
| Persona: goals, pain points, quotable lines | `user_interview_mature`, `persona_interview_raw` | 19 required items, 14 optional |
| Meeting minutes: decisions, action items (with owner and due date), objectives | `team_meeting_mature` | 8 required, 3 optional |
| Speaker attribution, including splitting one "Room Mic" label into three people | `focus_group_mixed` | 82 lines, 34 of them shared-mic |
| Entities: found, all surface forms in one cluster, same name across files | all five | Acme Corp (incl. "acme corp", bare "Acme"), Ledgerline |

Gold lives in `gold/<transcript-stem>.json`. Every item carries `evidence`: verbatim quotes
from the transcript. Items marked `required: false` are legitimate answers that are credited
if reported but not needed for full recall (an emerging objective, a stretch wish).

## How matching works

An item is matched by where it is grounded, not by how it is worded. Each predicted item
gives `quotes`: verbatim spans of the transcript. A quote is found in the transcript ignoring
case and punctuation (paraphrases are not found). It matches a gold item when it overlaps at
least half of that item's evidence span, or the evidence covers at least half of the quote.
One prediction credits at most one gold item: the one it overlaps most.

- **recall**: required gold items found.
- **precision**: predictions that match any gold item, required or optional. A second
  prediction for the same gold item is a *duplicate*: supported, and reported.
- **grounded**: predictions with at least one quote found verbatim.
- Action items also report **owner** (`"Ravi"` matches `"Ravi Okafor"`) and **due**
  (an ISO date must equal the gold date; free text must contain an alias such as "march 27").
- Speakers report accuracy on all lines, on the shared-mic lines by name, and on the
  shared-mic lines with names ignored (did it split the voices correctly?).
- Entity canonical names must be identical across files, case included: a dataset should
  not show "acme corp" in one file and "Acme Corp" in another.

Quotes under 3 words or over 1,000 characters are not credited (too vague to ground anything).

**Limits.** Precision is a lower bound: the gold is careful but not exhaustive, so review
`UNSUPPORTED` lines with `-v` and add real finds to the gold as `required: false`. The
wording of an item is not judged, only its grounding; an LLM judge could be added for that.
Not covered yet: speaker attribution on the unlabeled transcript, topic segments, and
cross-file person linking (Maya Chen, Jordan Alvarez, and Priya Nandan each appear in two
files; Priya Nair is a different person).

## Prediction format

One JSON file per transcript, named `<transcript-stem>.json`. Leave out a section you did not
attempt; it is reported as "not attempted" and scored as empty. Extra keys are ignored.

```json
{
  "transcript": "team_meeting_mature.txt",
  "system": "doc-level-extractor v0 (any label)",
  "persona": {
    "goals":          [{"text": "...", "quotes": ["verbatim span", "..."]}],
    "pain_points":    [{"text": "...", "quotes": ["..."]}],
    "quotable_lines": [{"text": "verbatim line (used as the quote if quotes is empty)"}]
  },
  "meeting_minutes": {
    "decisions":    [{"text": "...", "quotes": ["..."]}],
    "action_items": [{"text": "...", "owner": "Ravi", "due": "2026-03-27", "quotes": ["..."]}],
    "objectives":   [{"text": "...", "quotes": ["..."]}]
  },
  "speakers": {"10": "Marcus", "11": "Denise"},
  "entities": [{"name": "Acme Corp", "type": "organization", "mentions": ["Acme Corp", "Acme"]}]
}
```

`speakers` keys are 1-based line numbers in the transcript file, counting front matter (the
numbers `cat -n` shows). `cargo extraction oracle DIR` writes a complete example
for every transcript.

## Adding or changing gold

Edit `gold/*.json`, then run `cargo extraction check` and `cargo test`. Say why in `notes` or in the commit,
with the words of the transcript that show it. An unknown name in a gold file is an error. The check fails if an evidence quote is not in the
transcript, if two items in one category share evidence (ambiguous matching), if a labeled
line has no gold speaker, or if an entity's surface form does not occur (case-sensitive).
A new sample transcript needs a gold file; a test enforces that.
