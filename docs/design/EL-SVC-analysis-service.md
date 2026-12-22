# EL-SVC Analysis service

- **Level:** Software item
- **Parent:** EL-SYS
- **Uses:** IF-OPLOG, IF-PAGES, IF-RECS, IF-RESULTS
- **Technology:** Rattle, Rust (DEC-0018)
- **Responsibility:** Do all analysis, apply every rule, and stand between everyone and the data.

## Overview

One program that runs as two processes: one answers requests, the other does analysis. Eight
components, in layers, divide the work. Each uses only those below it (DEC-0039).
| Layer | Component | Does |
| --- | --- | --- |
| 8 | EL-API Front door | Takes every request, from people, programs, and assistants, and pushes changes out |
| 7 | EL-OPS Operations | Carries runs and removals through from start to end |
| 6 | EL-DELIV Delivery | Exports, shares, and tells |
| 5 | EL-SYN Synthesis | Works across conversations: people, names, themes, search, answers, analyses, artifacts, the company |
| 4 | EL-CUR Curation | Keeps corrections, puts together what people see, and knows what rests on what |
| 3 | EL-PIPE Analysis pipeline | Turns a transcript into turns, speakers, topics, statements with their context, and findings |
| 2 | EL-REACH Outside work | Reaches outside analysis services, and knows methods and costs |
| 1 | EL-ACCESS Access | Knows who is asking, where they belong, and what is allowed |

## DR-SVC-001 Be the only way to the store

The analysis service shall be the only software item that reads or writes the store.

- **Satisfies:** DR-SYS-005
- **Rationale:** A second way in would need its own copy of every permission rule.
- **Met by:** the whole: only the service holds the credential the store asks for (DR-STORERT-002)
- **Acceptance:** Only the service's credentials open the store in every environment.

## DR-SVC-002 Keep requests quick while analysis runs

The analysis service shall do analysis in a process apart from the one that answers requests.

- **Satisfies:** DR-SYS-009
- **Rationale:** An analysis that fails badly ends the program it runs in, and people should not notice.
- **Acceptance:** With ten analyses running, request times stay within target. Ending one of them by force stops no request.

## DR-SVC-003 Take its surroundings from settings

The analysis service shall take the outside services it uses, how it reaches them, and its limits from settings alone.

- **Satisfies:** REQ-08.4.2
- **Acceptance:** The same build runs in production and in unattended testing with different settings and no other difference.

## DR-SVC-004 Find plugins when it starts

The analysis service shall find the installed language plugins at start and report each one it loads or refuses.

- **Satisfies:** DR-SYS-013
- **Acceptance:** Starting with one valid and one broken plugin loads the first, names the second with the reason, and serves requests.

## DR-SVC-005 Depend downward only

Each component of the analysis service shall use only components in layers below its own.

- **Derived:** Parts that depend on each other in a circle can only be understood, tested, and changed together.
- **Met by:** every part
- **Acceptance:** A check of what each part imports, run on every change, finds nothing pointing up.
