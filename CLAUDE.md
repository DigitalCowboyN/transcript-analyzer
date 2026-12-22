# CLAUDE.md

Guidance for agents working in this repository.

## What this is
A fresh start on the transcript side of `interview_analyzer_chaining`: turn interview
transcripts into research data (goals, pain points, decisions, action items, quotes, speakers,
entities) where every item points back to the exact words in the transcript and a human can
correct anything. Input is transcripts; audio is a separate project. Users are teams and the
individuals in them, and their assistants: what is kept is in the form AI works with best, and the rest is built around it
(DEC-0042). **The heart is finding out, and checking, what people mean** (CAP-16): every statement carries its meaning and what it does to the points on the
table, with a history (DEC-0043, DEC-0044, DEC-0052). How meaning is judged is open until a trial settles it (DEC-0051): assume nothing about it. Early stage: the repo holds the sample corpus, the extraction-quality eval,
the solution-agnostic requirements, the decisions, a first full design, and the cases that will verify
it. Of the design only part of the evaluation tool is built, and most of its decisions are Proposed: check a decision's status
before building on it. Where to begin reading: `docs/design/README.md`. How the design came
about, and where to begin building: `docs/design/reviews/`.

## Commands
- Tests: `cargo test`
- Eval: `cargo extraction check` (gold vs transcripts), `cargo extraction score <pred_dir> [-v]`,
  `cargo extraction oracle <dir>` (the name is an alias in `.cargo/config.toml`)
- Records tool: `vendor/README.md` says how to install it
- Records: `context-records check`, `context-records tree`, `context-records index` (rewrites the indexes and maps that changed; run it after
  editing any record, or `check` reports an index as out of date).
  `check` prints policy warnings and still passes; only errors fail it
- `context-records about ID` prints what an item is linked to and what governs it; consult it before
  changing a record or marked code. `context-records shape "from EL-PIPE follow parts"` prints what a
  scope takes in, and `context-records code` how the code's parts interact, beside the design
- Format: `cargo fmt`; lint: `cargo clippy --all-targets`

## Layout
`data/samples/` — sample transcripts and `MANIFEST.md` (what each one is designed to test).
`data/examples/` — what the design's files look like, made by hand; nothing reads them.
`evals/extraction/` — gold answers (`gold/*.json`) and the scorer; its README documents the
prediction format. Knowledge is kept in five domains, each a folder of records with its own README and
generated `INDEX.md`; `context-records formats` lists how each kind is written (read `links` first): `docs/requirements/` (intent: capabilities → use cases →
requirements, solution-agnostic); `docs/design/` (the chosen solution by level, System to Unit,
and by aspect, in nine record kinds: elements `EL`, externals `EX`, interfaces `IF`, data items
`DA`, scenarios `SC`, state machines `SM`, deployment nodes `ND`, crosscutting concepts `CC`, and
views `VW`, most holding design requirements `DR-<CODE>-NNN` traced up to what they satisfy); `docs/decisions/`
(one record per decision, `DEC-NNNN`, each stating what it applies to); `docs/policies/` (rules for
this project alone, none yet; the standard ones come with the tool); `docs/vv/` (verification and
validation cases, `VER` and `VAL`, and the reference sets `REF` they rely on). `docs/project.toml` —
the project's name and any change to a standard policy. `vendor/` — the released `context-records`
tool; it is built in the context-engine project, so never edit it or copy its source here. `docs/rebuild-notes.md` —
direction and open questions.

## Rules
- New code is in Rattle, or in Rust where Rattle cannot do it yet (DEC-0018); the web app is in TypeScript. No
  Python. Until Rattle's compiler can be had for the machine at hand, write what Rust and Rattle have in common
  (`.rs` files, the standard library alone, no `unsafe`), so that Rust compiles it now and Rattle later without a change.
- Decisions are in progress. `Accepted` means the owner chose it, not that it can no longer change.
- Every extracted item carries verbatim quotes from its transcript. The eval only credits
  items whose quotes are found in the transcript.
- Never change gold answers to make a system pass. Change gold only when the transcript
  supports it, then run `cargo extraction check` and `cargo test`.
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
  (`docs/decisions/DEC-NNNN-<slug>.md`), with `Applies to` naming its scope as a shape
  (`from EL-PIPE follow parts`), not a list of items, so that it grows with the project. Edit a
  decision in place until the owner declares a baseline, a state others rely on; none is declared
  yet. After one, supersede it with a new record. A choice the owner has not made is
  recorded as Proposed.
- Each design requirement names what it satisfies (intent requirements, or design requirements
  of a record that covers its own: an element above it, or an interface, data item, scenario,
  state machine, node, or crosscutting concept attached to it or above it) or is marked Derived
  with the reason, says in `Acceptance` what would be true if it were met, and is verified by a case in
  `docs/vv/`. Views are YAML maps written from the records by the index command, never by
  hand, and no diagram notation goes in the records.
- Write a link once, on the newer or more detailed item, by identifier and never by path, and never one
  that can be worked out. Code says what it carries out in a mark, a comment on its own line above the
  largest piece that wholly serves one part: `// ce: implements EL-SCORER`; a test file says
  `// ce: carries out VER-SCORER`. When code gains or loses an interaction, look at `context-records code`
  and bring the design's `Uses` lines along, or fix the code.
