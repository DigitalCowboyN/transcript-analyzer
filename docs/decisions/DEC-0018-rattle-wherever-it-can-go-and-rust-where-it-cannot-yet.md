# DEC-0018 Rattle wherever it can go, and Rust where it cannot yet

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("Prefer rust where rattle is not possible or impractical due to the newness", 2026-12-22)
- **Applies to:** from EL-SVC, EL-EVAL, EL-STORE follow parts

## Context

[Rattle](https://github.com/anthropics/rattle) is Anthropic's form of Rust in which a program can be proved to do what it says.
Four promises of this system have to hold for every input, not only for those a test tries: no
confirmed correction is lost, nobody sees what they may not, every quote stands in the text, and removed words are gone.

## Decision

Every part of the service, the store, and the evaluation tool is written in Rattle. Rust stands in where Rattle cannot do the job
today: as libraries that Rattle calls through a few narrow functions, and for nothing else.

| What is needed | What Rattle's library has | Rust stands in at |
| --- | --- | --- |
| The web's protocol, over encrypted connections | Network connections and name look-up. No encryption, no HTTP | EL-API, EL-GATE, EL-NOTICE |
| Checking the signatures of a sign-in | No cryptography | EL-SIGNIN |

Files, forcing a write to the disk, file locks, local sockets, and threads are there. JSON is not, and is little enough to
write. If something else turns out not to be practical in Rattle, that part is written in Rust and gets a line in this table. When Rattle
gains what is missing, the line goes.

The web app is not part of this: it runs in the browser (DEC-0019).

## Alternatives considered

- **Rust for all of it**: mature, on every kind of machine, with a library for everything. But it can only test the four
  promises above.
- **TypeScript for all of it**: one language with the web app. It cannot show any of the four either.
- **Python**: nothing here needs it. It is slow as soon as several people ask at once.

## Consequences

- Rattle takes what the Rust functions do on trust, and does not vouch for a finished program that has any in it. So they are few, and stand
  in parts that decide nothing. The store has none (DEC-0041).
- Rattle makes programs for x86-64 Linux only. Production is that. A developer on another kind of machine needs one like it to
  build and run on.
- It is a research preview that nobody promises to keep up. Its version is pinned.
- A panic in Rattle ends the whole program, so analysis runs in a process apart from the one that answers people (DR-SVC-002).
- Rattle's compiler has to be built from its source, which takes many hours, and not every machine can run it. So what exists is written in
  the part of Rust that Rattle reads as it is: the standard library alone and nothing unsafe. Rust compiles that anywhere today,
  and Rattle later without a change. What is to be proved gets its contracts when Rattle compiles it.
- That was tried with the evaluation tool. Rattle's own compiler, built from its source on four cores and 16 GB of memory in about half a day,
  takes the whole tool, about 2,200 lines, without a change. The result gives the same output, files, and exit codes as the one Rust
  builds, in 25 runs on good and damaged answers.
- Two other programs in the same part of the language were timed, a reader of source files and a checker of records. With both compilers
  set to optimize fully, neither was clearly faster.
- One small proof was tried as well: that a reader which cuts any bytes into pieces always ends, never fails, and leaves nothing out. It took
  half as many lines as the code. The four promises above say far more than that and are not tried yet.
- Until contracts are written and checked nothing is proved, and the four promises rest on tests.

## Revisions

- 2026-12-22: was Python for the service and the evaluation tool, which had no reason but that some of it existed. The owner chose Rattle, then Rust.
- 2026-12-22: the reference check and the scorer were Python, and are written again; the Python is gone.
