# DEC-0041 The store is a program of its own that calls no foreign code

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-STORE follow hosted by

## Context

If files and a log hold everything and a graph in memory answers (DEC-0017), something has to add the entries and hold the
graph. Several processes need it: the one that answers people, and the workers that analyze.

## Decision

The store is a program of its own on the application host, written in Rattle (DEC-0018), under an account of its own. It alone opens the
files. The service asks it over a socket on the same host. It calls no code in another language.

- **It can be proved whole.** Rattle vouches for a finished program, down to the machine code, only if it holds no foreign code. The service
  needs Rust libraries to reach the web. The store does not. So the part that everything is entrusted to is the one that can be proved.
- **One program adds to the logs**, so entries have an order without locks between programs.
- **Trouble stays outside.** A panic in Rattle ends the program it happens in. A transcript nobody foresaw may end a worker, but not the
  store.
- **The service's account cannot touch a file.**

## Alternatives considered

- **A part inside the service**: no socket. But each process would hold a graph of its own, two could add to one log, and Rattle
  would no longer vouch for it.
- **The same program in Rust**: it could be built today with ready-made libraries. But nothing it needs is out of Rattle's reach.

## Consequences

- If it stops, everything waits for it. In the trial a project of a thousand conversations opened in a quarter of a second.
- It reads and writes JSON with code of its own.
- **Not shown yet in Rattle.** The trial of DEC-0017 was in ordinary Rust, with four libraries.

## Revisions

- 2026-12-22: was a program in Rust because the service was to be in Python. With both in Rattle the reasons for keeping it apart are others, given above.
