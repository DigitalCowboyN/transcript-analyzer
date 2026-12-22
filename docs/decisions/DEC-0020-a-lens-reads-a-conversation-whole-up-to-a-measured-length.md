# DEC-0020 A lens reads a conversation whole up to a measured length

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** trace down from EL-PIPE; EL-GATE, EL-METHOD, EL-RUNNER, EL-GOLD, EL-ASK

## Context

What a sentence means depends on what was said around it, so a lens does best with the whole
conversation in front of it. Analysis also has to finish in reasonable time (REQ-10.1.3), and any
lens can be applied on demand (REQ-03.5.3).

Some conversations are very long, and are to be read as well as short ones (REQ-03.6.1). An hour of
talk is about 9,000 words, or 12 to 15 thousand tokens. An all-day workshop is about 100 thousand.
Current models accept a million, so almost everything fits. That is the wrong question. How well
a model reads falls before the limit is reached, and nothing in its answer shows it:

- [Tests of 18 models](https://trychroma.com/research/context-rot) in 2025 found that they got less
  reliable as the input grew, even on simple tasks, and not evenly. The models have since been
  replaced, and the testers sell a product that keeps inputs short, so this says that the effect is
  real and not where it starts today.
- Finding one planted fact holds up far longer than tasks that need everything of a kind. Extraction
  is the second sort, so the figures model makers publish, mostly of the first, are too hopeful
  here.
- No study was found that compares whole and divided reading of long conversations for decisions
  or action items.

So there is no number to look up. It differs by model, by what is looked for, and with each new
version.

## Decision

**The cutoff is measured.** For each method version and lens, the reading length is the longest
conversation at which it still finds as much, as accurately, in every tenth of the conversation, as it
does in short ones (REQ-08.1.8). Until it is measured, it is 30,000 tokens, about two hours of talk.
That is a guess on the careful side, and longer conversations say so with their findings (REQ-03.6.3).

**Up to it, one request holds the whole conversation** and the lens definition, and returns all
findings of that lens with quotes. Lenses run side by side. The conversation stands first in every
request and is the same for every lens, since services charge much less for a beginning they have
just read.

**Beyond it, the conversation is read in parts by separate readers.** Parts are cut where topics
change. Each reader gets its part, the turns just outside it, and the same short frame: who takes
part, the topics of the whole, and the names used. Readers do not talk to one another, so each can run
at once and be repeated alone.

**What they return is joined on the original's own line of time.** Every finding carries exact quotes,
so its place in the conversation is known, whichever reader found it. Rules join what rests on the same
words. Then one reading of all the findings in order, which are far shorter than the conversation,
links what was repeated, completed, or reversed hours apart (EL-JOIN).

**It is checked three ways:**

| When | Check | Catches |
| --- | --- | --- |
| On every run | Every turn was read by the part that owns it; every quote is in the original | A part lost, an invented finding |
| On every run | Where parts overlap, two readers read the same turns; what only one found is counted | A reader that misses things, on a conversation nobody has answers for |
| Before a method is used | Conversations short enough to read whole are also read in parts, and long ones with planted reversals, late owners, and statements across a cut are scored | What dividing and joining lose |

If parts score worse than the whole at some length, the whole is read at that length.

## Alternatives considered

- **Always read whole**, since it fits: the simplest, and the first form of this decision. But quality may
  fall in the middle of a long day, silently.
- **Always read in small parts**, or sentence by sentence: each reading is easy. But most conversations
  are under two hours, and each cut can lose what joins its two sides. One interview took over a
  thousand requests in the previous project.
- **A running summary passed from part to part**: each reader knows what came before. But errors are
  handed on too, parts have to wait for one another, and a summary drops what nobody yet knows
  matters.
- **Readers that talk to one another**: flexible. But two runs then differ in ways nobody can trace, and
  a failed reader cannot be repeated alone.
- **One model that explores the conversation step by step with tools**: suits a question about it
  (DEC-0032). A lens has to account for every turn, which exploring does not.
- **One request for all lenses**: cheapest. But finding types then compete for attention, and
  changing one lens means running them all again.

## Consequences

- The reference set needs long conversations. Its longest is about twenty minutes of talk, so today
  nothing could show a problem with length (DR-GOLD-004).
- A long conversation costs one request for each part and lens, and one more to join.
- Agreement between readers is a warning, not a score. Readers of one kind tend to miss the same things.
- A better model moves the reading length by being measured, and nothing else changes.
- Whether one reading finds everything is measured too. If it falls short, a second that asks what was
  missed is a new method version, scored like any other.

## Revisions

- 2026-12-22: the first form read everything whole, and called dividing rare. Reading by parts, joining,
  and measuring the cutoff were added at the owner's question.
