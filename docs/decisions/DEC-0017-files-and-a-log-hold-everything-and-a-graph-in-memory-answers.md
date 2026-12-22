# DEC-0017 Files and a log hold everything, and a graph in memory answers

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The files log graph approach is good", 2026-12-22)
- **Applies to:** trace down from EL-STORE

## Context

The first form of this decision chose PostgreSQL. The owner asked for it to be opened again: is a
database of tables right for this at all, what about an event store, and what about stores made for AI? They
would sooner shape the rest around such a store than tune the design to a familiar one. So this starts
from the work.

| What the system does | What that asks of a store |
| --- | --- |
| Give a model a whole conversation, or a whole project, to read (DEC-0020, DEC-0032) | The text as text, at once, with nothing to put together first |
| Save a correction with its history and the news of it, together or not at all (REQ-05.4.1) | One write that is all three |
| Lay corrections over results that are made again and again (REQ-10.5.1) | What people did kept apart from what a model made |
| Follow a person or theme across conversations, and filter findings by any mix (REQ-06.3.3) | Links to walk, three to six steps, within one project |
| Find every passage with certain words (REQ-06.5.1) | Exact search that follows each change at once |
| Remove a person's words everywhere (REQ-09.3.2) | Few places to look, and words that can be taken out of all of them |
| Never show one team another's material | Teams' content that is never mixed |
| Carry on with interrupted work (REQ-10.2.2) | A list of work that cannot lose or repeat a job |

Nothing in that list is a table. Every question is about one conversation or one project, and a project is
small: a thousand hours of talk are three hundred thousand turns, about 80 MB in memory.

## Decision

- **Files hold everything.** A conversation is a folder: the original text, the enriched copy that models and people read (DEC-0043), a log, and the results made from
  it, each named by its recipe key (DEC-0031). An artifact is a folder of the same kind (DEC-0048).
- **The log holds what people did and asked for, and what each analysis changed in the context of a statement.** Entries are only added, one line each. A correction is one entry, and
  that entry is the correction, its history, and its news (DEC-0015, DEC-0040). Work to do is
  what the log says was asked for and not finished.
- **A graph in memory answers.** When a project is opened, its conversations, findings, evidence, people, and
  themes are linked in memory with the corrections laid over them. The graph is never saved. It can be thrown
  away at any moment and built again from the files.

No database product is involved.

## What was measured

One made-up project on every candidate: 1,000 hour-long conversations, 300,000 turns, 60,000 findings, 90,000
pieces of evidence. Eight people asking at once from Python, on four processor cores. The middle time and the
95th of 100, in milliseconds. The project is twenty times the size of those in the first trial, so the figures for
PostgreSQL are higher than they were then.

| Request | Files, log, graph in memory | PostgreSQL 16 | LanceDB 0.42 | SurrealDB 3.0 | KurrentDB 25.1 |
| --- | --- | --- | --- | --- | --- |
| Open a conversation | 0.1, 0.6 | 0.5, 1.7 | 7, 14 | 16, 19 | 43, 67 |
| Filter findings | 0.1, 1.1 | 0.1, 0.2 | 7, 25 | 2.8, 8.4 | |
| What one person said that became a finding | 0.03, 0.1 | 0.3, 0.7 | 1.3, 5.2 | 46, 61 | |
| Who spoke about a theme | 0.3, 1.2 | 13, 101 | 28, 257 | 41, 383 | 6,800 |
| Who shares a person's themes | 5, 12 | 139, 265 | | | |
| What rests on a passage | 0.01, 0.03 | 0.04, 0.1 | 1.8, 7.0 | 0.3, 0.5 | |
| Find words | 7, 27 | 5, 394 | 5, 12 | 3, 189 | |
| Save a correction so that it survives a crash | 0.2, 0.6 | 0.5, 2.1 | 31, 76 | 3.1, 4.5 | 8, 18 |

SurrealDB held 380 of the conversations and was asked one question at a time, which favors it. PostgreSQL was asked without
its rule on who may read which row, which favors it too. KurrentDB has no way to ask across conversations
without a second store, so the figure is for reading every event.

- **Opening a project** took 0.2 seconds and 78 MB. Ten thousand conversations in a hundred projects
  opened together in 1.7 seconds and 763 MB.
- **Removing a participant** took their 5,272 turns out of 83 conversations in 0.13 seconds. None of the words looked for
  afterward was left in any file.
- **Nothing confirmed was lost.** The program was killed three times while writing. All of the roughly 60,000 entries
  it had confirmed each time were there afterward.

Most of these differences are too small for a person to feel. They show that the simplest arrangement is not a compromise on
speed. The case for it is in the first table.

## Is an event store the answer?

Half of it is. The idea is right: what people did is a list that is only added to, and everything
else follows from it. This decision takes that idea. The product does not fit, for four reasons.

- **Removal.** Events cannot be changed. Taking one person out of one conversation meant writing its whole stream again and deleting the
  old one, and the words stayed on disk until a separate clean-up ran.
- **Questions.** It answers "what happened to this conversation" and nothing across conversations. A
  second store has to be kept in step. In the previous project about 40% of the code did nothing but move events.
- **Most results are not events.** Nobody needs the history of a result that is simply made again. The context of a statement is the exception, and the log holds it.
- **It is a server to run**, for a load of a few writes a minute.

## Which stores are made for AI?

The name covers five different things.

| Kind | What it is good at | Why not here | What would change that |
| --- | --- | --- | --- |
| **Files the model reads itself** | Anything a model can hold or search step by step. Claude keeps [its own memory this way](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) | This is the choice | |
| **Agent memory** (Zep's Graphiti, Mem0, Letta) | Remembering across chats what a person said. A model decides which facts to keep and which are out of date | It does for itself, unseen, the job this system exists to do in the open: every finding here has to rest on exact words and be a person's to correct. In [one maker's test](https://www.letta.com/blog/benchmarking-ai-agent-memory) plain files did better than such a service, 74.0% to 68.5%; the other maker disputes it and has since published higher scores | An assistant that talks with one person over months |
| **Search by meaning** (LanceDB, turbopuffer, Qdrant) | Passages like this one, among millions | No requirement needs it: a project is read whole, or searched by a model that tries other words itself (DEC-0032). In LanceDB, eight people saving at once waited 31 ms, and removed words stayed in earlier versions until those were cleaned away | Measured answers that miss what other wording would have found. LanceDB is then the first to try, as an index made from the files, which can be thrown away |
| **Many shapes in one engine** (SurrealDB) | Documents, links, and search behind one language | One more product to run, and slower at every question but word search | Projects too large to hold in memory, with links of unknown length |
| **The knowledge inside the model** (training on the conversations) | Tone and habits | It cannot show the words a claim rests on, and nothing can be taken out of it again | Nothing foreseen |

**The languages weigh in too** (DEC-0018). PostgreSQL and KurrentDB are servers in other languages. LanceDB and SurrealDB are Rust and could be
linked. Any of them would hold the promise that nothing confirmed is lost, and Rattle could not vouch for it there.

## Alternatives considered

| Instead | Where it is better | Why not here | What would change that |
| --- | --- | --- | --- |
| PostgreSQL | Any question about anything, by anyone who knows SQL, across all projects at once. Decades of proof | It has to be told to do what the files do by themselves: keep teams apart by a rule on each row, tie history and news to a change by a transaction, and be backed up by a tool of its own. Every text a model reads has to be put together from rows. Its own rule on rows made word search forty times slower until the search was written around it | Exact questions over every statement of the company at once, which overviews cannot answer |
| Graph database (Neo4j) | Paths of unknown length, and measures over a whole network | Every link here is known, and a project's graph fits in memory | "How are these two people connected, however far", over more than fits |
| Database with branches (Dolt) | Trying a change on a copy, and merging it | A folder copies in no time, and results under recipe keys never collide | Several people editing the same texts apart from one another |
| SQLite, one file for each project | Tables with nothing to run | Text, results, and history would again be rows to take apart and put together | Questions that the graph in memory answers badly |

## Consequences

- **A person or program can read everything without this system.** That is also a full export, and the way out.
- **Teams are kept apart by folders.** There is no request that could forget to say whose rows it wants.
- **One log for each fact.** An entry belongs to one conversation, one project, or one space, so no change ever has to be true in two
  places at once. Where an action touches several, each entry stands by itself.
- **This code is ours to get right.** A database brings years of others' tests. Here a small part, the one that adds an
  entry, carries that weight, so it is kept small, is tested by cutting the power (VER-STORE), and is the first candidate for a proof (DEC-0041).
- **What it is bad at:** a project that does not fit in memory; many people changing one conversation in the same
  instant, who wait for one another; and questions over every project, which is what overviews are for (DEC-0049).
- **How it grows.** More than one machine needs the files in object storage, where an entry becomes a small file that is accepted
  only if its number is still free. Object stores can now promise that. It was tried on a disk with eight writers: 6,400 of
  6,400 entries were kept, in order, and none was lost when the writers were killed, five times. The first attempt lost one that had been accepted, because a writer
  used the same temporary name twice; names have to be new each time.
- **Not shown yet:** a power cut, real conversations, and the time object storage takes for each write.

## Revisions

- 2026-12-22: the choice of PostgreSQL was argued again from the work, with measurements, at the owner's request.
- 2026-12-22: the choice changed, from PostgreSQL to files, a log, and a graph in memory. The owner asked for an event store and
  for stores made for AI to be weighed. Measured on the same project, neither those nor PostgreSQL did anything this work needs
  that files and a log do not, and the files do several things by themselves that the others have to be made to do.
- 2026-12-22: accepted by the owner, who added the enriched copy, a history for each statement, artifacts that outlive an analysis, and company-wide questions.
