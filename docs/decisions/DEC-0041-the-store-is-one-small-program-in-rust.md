# DEC-0041 The store is one small program in Rust

- **Status:** Proposed
- **Date:** 2026-12-22
- **Decided by:** Not yet decided
- **Applies to:** from EL-STORE follow hosted by

## Context

Files and a log hold everything, and a graph in memory answers (DEC-0017). Something has to add the entries and
hold the graph. The analysis service is in Python (DEC-0018) and runs as several processes.

## Decision

The store is a program of its own on the application host, under an account of its own. It alone opens the files. The service
asks it over a socket on the same host. It is written in Rust, and the part that adds entries uses only what Rattle also accepts.
Rattle is Anthropic's form of Rust in which a program can be proved to do what it says.

## What was tried

The same project held in memory by Python, against the Rust trial of DEC-0017. The middle time and the 95th of 100, in
milliseconds, with eight people asking at once.

| Request | Python | Rust |
| --- | --- | --- |
| Open a project of 1,000 conversations | 1,190 | 230 |
| Filter findings | 3, 105 | 0.1, 1.1 |
| Who shares a person's themes | 219, 529 | 5, 12 |
| Find words | 252, 792 | 7, 27 |
| Memory | 239 MB | 78 MB |

With one person asking, Python is quick enough at everything. With eight it is not, since only one of its threads computes at a time.

## Alternatives considered

- **Hold the graph inside the service, in Python**: nothing more to write. But it is too slow with several people
  at once, and every process would hold a copy of its own.
- **A Rust library loaded into the service**: no socket. But every process again holds a copy, two of them could add to one log, and the service's
  account could then change or delete any file.
- **Rust for the whole service**: one language. The service mostly waits for models, and its methods will change weekly at first
  (DEC-0018).

## Consequences

- One program adds to the logs, so entries have an order without locks between programs, and the everyday account cannot touch a file.
- If it stops, everything waits for it. It opens a large project again in a quarter of a second.
- The project has two languages behind the web app.
- **Rattle is not shown to work here yet.** It is a research preview for Linux with no promise of upkeep. The trial used
  ordinary Rust and four libraries. If Rattle goes nowhere, what is left is ordinary Rust.
