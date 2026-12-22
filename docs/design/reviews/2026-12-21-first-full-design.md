# First full design

What the first pass over the whole design produced, what it changed from the previous project, and
what it found out. Written with the records on 2026-12-21. Where this note and a record
disagree, the record holds. What it says of the previous project was checked against that
project's code.

## How it was worked out

The design started from the 152 requirements of intent there were then, not from the previous project. The first
draft followed the [order of work](../README.md#order-of-work). It was then checked again for
three things:

1. **Is this part here because it is needed, or because the old system had one?**
2. **What can be left out now that a model reads a whole conversation, or a whole project, at once?**
3. **Do the parts depend on each other in one direction only?**

The answers changed the draft in several places, listed below.

## What is different from the previous project

| | Previous project | This design | Why | Decision |
| --- | --- | --- | --- | --- |
| Reading | one request per sentence and question, about 1,500 for one short interview | one request per lens, holding the whole conversation, or a part of a very long one | meaning comes from context | DEC-0020 |
| Checking | a finding carried the passage that was read, or none when it came from a whole document; nothing checked that the passage bore it out | every quote looked up by the service, then a second reading judges whether it supports the finding | a real quote can stand under a wrong conclusion | DEC-0029 |
| Confidence | a number the model gave with its answer | how often findings like it proved right | only that means anything | DEC-0030 |
| Languages | English only, loaded by the code | a folder of data that a speaker of the language can write | the model already knows the language; what is missing is guidance and proof | DEC-0028 |
| Storage | an event store, a graph database, a cache, and a task queue | files and a log, with a graph in memory | a change, its history, and its news are one entry | DEC-0015, DEC-0017, DEC-0040, DEC-0041 |
| Corrections | tied to an item's number in the output, which pointed at something else when a run returned items in another order | tied to the words themselves | the words are all that stays put | DEC-0016 |
| Running again | skipped what was already analyzed, unless told to redo it | only what a change affects | each result is stored under a key made from its inputs | DEC-0031 |
| Questions | one search for the closest passages, then one answer from the few it found | read the whole project, or let the model search it step by step | an answer that says what it read | DEC-0032 |
| People and things | merged without asking when their names matched or were close enough by a similarity score | proposed by reading the conversations, settled by people | a similar name is not the same person | DEC-0033 |
| Quality | tests with the model replaced by a stand-in | no method in use without a score, on public and private conversations | nothing measured whether output was right | DEC-0038, REQ-08.2.2 |

Three things are kept because they were right: evidence on findings, corrections that are never
overwritten, and lenses defined as data.

## What the second look changed in the draft

- **Language plugins lost their code.** The draft had rules for sentence ends, dates, and names in each
  language. A model reads all three. The service only does the calendar arithmetic.
- **A second reader was added.** Looking up quotes proves that they were said, not that they support
  anything.
- **Six of the draft service's seven parts depended on one another in a circle.** The service is now
  eight layers that depend downward only, so each can be tested and replaced alone (DEC-0039).
  Outside work became a layer of its own, the review queue is worked out when someone looks at it,
  and news is read from the log rather than passed by calls.
- **Quotes in corrected wording would not have been found**, since they were looked up only in the original.
  They are now matched to the passage they stand for (DR-QUOTE-003).
- **A restore could have brought back removed content.** Removal records now go to backup storage at once
  (DR-BACKUP-004).
- **The analysis as people saw it would have been lost with the store**, because results count as
  replaceable, and a model does not answer the same way twice. Results people have seen are now
  backed up (DR-BACKUP-005).

## What it says about intent

Two pairs of requirements pulled against each other. The second is still an open question in the
[requirements](../../requirements/README.md#open-questions):

- **OQ-7**, answered on 2026-12-22 with DEC-0036: an original never changes, except when a participant's words are removed.
- **OQ-8**: what a person adds to team material is theirs, and leaving a team removes its material.

Two older open questions now hold up more than they did:

- **OQ-4**: targets. The acceptance of several design requirements waits for numbers. The first scored
  extractor would give them.
- **OQ-6**: how long outside services may keep content. The answer decides which models can be used
  (DEC-0021).

These design requirements were marked as derived, and looked like needs people have, whatever the solution. On 2026-12-22 they
became requirements of intent, with six more like them:

| Design requirement | The need behind it | Now |
| --- | --- | --- |
| DR-SHARE-003 | Sharing ends, by choice or on a date | REQ-07.4.3 |
| DR-MASK-003 | A person sees what will be replaced before findings are shared without names | REQ-09.4.3 |
| DR-FAILURE-002, DR-ANSWER-001 | A result that is incomplete says so | REQ-10.3.3, REQ-06.4.4 |
| DR-TALK-002 | Notes survive re-analysis, as corrections do | REQ-07.3.5 |
| DR-GATE-007 | Words in a conversation cannot steer its analysis | REQ-15.2.4 |
| DR-WLENS-002 | A lens can be tried before it is kept | REQ-03.5.5 |
| DR-CONF-003 | A confidence that nothing backs says so | REQ-04.2.4 |
| DR-COUNT-004 | People are counted, not mentions | REQ-06.3.4 |
| DR-SEARCH-003 | A search finds the wording as it was and as corrected | REQ-06.5.2 |
| DR-UI-001 | A colleague can be pointed to a place | REQ-07.3.6 |
| DR-STORE-004 | What people gave can be read without the system | REQ-10.5.4 |

## Added on 2026-12-22

The owner asked two questions of this design. Each answer is in the decision named, which was edited in
place, since nothing is built on it yet.

- **Very long conversations** (DEC-0020). The first form read everything whole and called dividing rare. It
  had no way to tell when a conversation was too long to be read well, and the reference set, whose longest
  conversation is about twenty minutes of talk, could not have shown it. Now the length each method reads
  well is measured, longer conversations are read in overlapping parts, and what the readers return is joined
  and checked (EL-PLAN, EL-JOIN, SC-ALLDAY). Intent gained UC-03.6 and REQ-08.1.8.
- **Why one relational database** (DEC-0017). It was first argued again and kept, then asked about once more, with an event store
  and stores made for AI in mind. The choice is now files and a log, with a graph in memory, and no database product. A
  correction, its history, and its news became one entry in place of three rows in a transaction. The search index, its upkeep, the
  record of news, and a second host are gone from the design (DEC-0015, DEC-0027, DEC-0040, DEC-0041).

## What a check for completeness found

On 2026-12-22 every item was followed up to a reason and down to what completes it. Fifty-one things were missing, and are filled in:

- **Requirements no part had taken on**: 27. Most were met without saying so. Two were not: nothing asked for permission again when a
  shared reading is opened, and nothing kept analysis from starting unasked (DR-SHARE-004, DR-STEPS-008).
- **Interfaces with nobody named to answer them**: 11, and nine parts that nothing could reach for the same reason.
- **Parts divided into one**: the extractor and the structurer. The name grouper and the topic marker now stand beside them.
- **One outside party joined to nothing**: the participant, who never touches the system. The requirements speak for them.

## Considered and left out

- **An interface made for AI assistants.** Left out at first, since no requirement asked for it. The owner did on 2026-12-22, and
  it now comes first (CAP-15, DEC-0043, DEC-0050).
- **Lenses that learn from corrections.** Promising, since every correction is an example. It now has a requirement (REQ-08.3.3) and
  a place (DR-EXT-013), and is used only once it is shown to help, which takes enough corrections to learn from.
- **Search by meaning over an index.** See DEC-0032.

## Where to begin building

The judging of meaning comes first, since everything else rests on it: the trial of DEC-0051, then EL-JUDGE, EL-MEANING, and EL-POINTS with the questions
that won. They need only a transcript with turns (EL-TURN), the gateway (EL-GATE), and marked statements (REF-SHORT).

After that, the smallest slice that gives findings is the pipeline from intake to second reader, run by the evaluation
tool: EL-INTAKE, EL-TURN, EL-MEANING, EL-LENS, EL-EXT, EL-QUOTE, EL-SECOND, and EL-GATE. It needs neither the web app
nor the store. The surveyor (EL-SURVEY) joins once there is more than one conversation to choose from.
