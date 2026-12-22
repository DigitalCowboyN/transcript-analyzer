# DEC-0017 One relational database holds records, results, search, and the work queue

- **Status:** Proposed
- **Date:** 2026-12-22
- **Decided by:** Not yet decided
- **Applies to:** trace down from EL-STORE

## Context

The obvious choice for a new system about people, themes, and quotes is a graph database, a vector
database, or both, and the previous project had an event store, a graph database, a cache, and a
task queue. So this decision starts from the work, and not from the products. The work is:

| What the system does | What that asks of a store |
| --- | --- |
| Save a correction with its history and the news of it, together or not at all (REQ-05.4.1) | One transaction over all three |
| Open a conversation, with findings, evidence, and corrections laid over them | Many small rows by key |
| Filter findings by any mix of type, person, theme, date, and standing (REQ-06.3.3) | Combined conditions, sorted |
| Follow a person or theme across conversations | Known links, three to six steps |
| Find every passage with certain words, corrected or original (REQ-06.5.1) | Exact word search that follows each change at once |
| Remove a person's words everywhere (REQ-09.3.2) | Few places to look, and proof that all were reached |
| Never show one team another's material | A rule the store applies to every row |
| Carry on with interrupted work (REQ-10.2.2) | A queue that cannot lose or repeat a job |

Four of the eight are about several things being true at the same moment. Amounts are modest: a
thousand hours of talk are about three hundred thousand turns.

## Decision

One PostgreSQL database holds all of it.

**What was measured.** A made-up store of 10,000 hour-long conversations, ten times what is expected:
3 million turns, 600,000 findings, 900,000 pieces of evidence, 1.3 GB. Eight people at once, on four
processor cores. The requests that follow links were also run on Neo4j, a leading graph database.
Times are the middle one and the 95th of 100, in milliseconds.

| Request | PostgreSQL | Neo4j |
| --- | --- | --- |
| Open a conversation with its findings and corrections | 2.5, 5.2 | |
| Filter a project's findings by type, theme, and confidence | 1.3, 3.3 | |
| Everything one person said that became a finding, three links | 1.7, 4.5 | 0.3, 4.4 |
| Who spoke about a theme, four links | 2.4, 5.6 | 0.8, 6.0 |
| Who else shares a person's themes, six links | 8.9, 19 | 9.7, 20 |
| What rests on a passage | 0.3, 0.7 | 0.02, 0.03 |
| Save a correction, its history, and its news | 1.0, 1.6 | 0.8, 1.9 |
| Take the next job from the queue | 0.4, 0.8 | |
| Find words in a project | 16, 41 | |

PostgreSQL applied the rule on who may read each row, and returned the text. Neo4j ran inside
the test program, with no network between, a simpler check, and only identifiers returned, all of
which favor it. It is quicker at short hops, and level at the longest. Neither difference can be felt: people notice about a tenth of a second.

So speed does not decide it. What decides it is the other half of the table above. With a second store,
a correction and what follows from it are no longer saved together, a removal has to be proven
in two places, permissions are written twice, and a backup can catch the two out of step.

**What the trial found against it.** Word search took 670 ms at first and not 16. PostgreSQL will not
use a word index under its own rule on who may read which rows. The search has to apply the rule
itself (DR-INDEX-002). Finding that in production would have been unpleasant.

## Alternatives considered

| Instead, or beside it | Where it is better | Why not here | What would change that |
| --- | --- | --- | --- |
| Graph database (Neo4j) | Paths of unknown length, and measures over a whole network | Every link here is known, and six steps at most | A requirement such as "how are these two people connected, however far" |
| Vector database (Qdrant, Pinecone) | Search by meaning over many millions of passages | No requirement needs it yet: a project is read whole or searched by a model that tries other words itself (DEC-0032) | Measured answers that miss what other wording would have found. The pgvector extension comes first, in the same database, and a separate product only beyond what one machine holds in memory |
| Event store (EventStoreDB) | Thousands of changes a second, read by many independent systems | A log table gives the history. In the previous project about 40% of the code did nothing but move events | Several systems that each need every change |
| Document database (MongoDB) | Records that each have their own shape | Only the fields of a finding vary, and one JSON column holds those | Nothing foreseen |
| Search engine (Elasticsearch) | Ranking, misspellings, many languages | The need is to find every passage, not the best ten | A need for ranked search across all projects |
| Separate queue (Redis, RabbitMQ) | Tens of thousands of jobs a second | A job here takes seconds to minutes, and has to be saved with the conversation it belongs to | Nothing foreseen |
| SQLite | Nothing to run | Several processes write at once, and teams share the data | A version for one person on one machine |

## Consequences

- Removal, backup, and permission each have one place to get right.
- The trial used made-up text and no real load. It is repeated on the built store, with real requests,
  before the first release.
- Links are followed by requests written for each question. A new kind of question needs a new request,
  where a graph database would let someone ask freely.
- If one of the changes in the last column comes about, the new store is fed from the log and the
  news, holds only copies, and can be thrown away. The database stays the only place where anything is saved first.

## Revisions

- 2026-12-22: the choice stands. The argument was rewritten from the work to be done, with measurements, at
  the owner's request.
