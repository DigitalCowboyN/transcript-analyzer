# DEC-0017 One relational database holds records, results, search, and the work queue

- **Status:** Proposed
- **Date:** 2026-12-21
- **Decided by:** Not yet decided
- **Applies to:** trace down from EL-STORE

## Context

The system keeps lasting records with history, replaceable results, a word search over
conversations (REQ-06.5.1), and a queue of analysis work that survives interruption
(REQ-10.2.2). Amounts are small: a thousand conversations are a few hundred megabytes at most.

## Decision

One PostgreSQL database holds all of it. A change and its log entry are written in one
transaction, as are a new conversation and its first piece of work.

## Alternatives considered

- **A product for each job**, such as an event store, a graph database, a cache, and a task queue:
  each is best at its own. But that is four to run, back up, secure, and erase from, and nothing
  can be changed in two of them at once.
- **A graph database** for people, names, and themes: made for links. But the links here are one or
  two steps long, which any database follows.
- **SQLite**: nothing to run. But several processes write at once, and teams share the data.
- **A separate search engine or vector index**: better ranking and search by meaning. Projects
  are small enough today that a question can be answered from the text itself.

## Consequences

- Removal, backup, and access control each have one place to get right.
- Search by meaning can be added beside word search when a project outgrows a single reading.
