# IF-APP Application requests

- **Kind:** Call
- **Provided by:** EL-API
- **Carries:** DA-CONV, DA-TRN, DA-SPKR, DA-SEG, DA-FINDING, DA-FIX, DA-LENSDEF, DA-THEMES, DA-ANSWER, DA-REMARK, DA-STMT, DA-CTX, DA-ART, DA-MAP, DA-SWEEP, DA-HELD, DA-OPENING, DA-PASSED
- **Technology:** HTTP, JSON (DEC-0022)
- **Responsibility:** Everything the web app asks of the analysis service.

## Definition

| Group | Requests | Passed to |
| --- | --- | --- |
| People and places | who am I; spaces, teams, members, rights, projects | EL-ACCESS |
| Conversations | add, describe, give to a project, take out, record permitted uses | EL-INTAKE, EL-ACCESS |
| Custody | whose, hand on, open, end, ask; see as someone else; suggestions for lines; where it went, history; draft, release | EL-CUSTODY, EL-PERMS, EL-RELEASE |
| What it holds | make a map; list conversations by kind of content; what a project lacks; which analyses would find something | EL-STEPS, EL-SEARCH |
| Analysis | make a first pass, apply a lens, see progress, resume, stop, estimate cost | EL-STEPS, EL-COST |
| Past conversations | choose, see what it takes, start, pause, widen, bring up to a new version, take back; where an analysis has looked | EL-STEPS, EL-SEARCH, EL-COST, EL-CORR |
| Reading | conversation, statements, findings, history, state at a time | EL-COMP |
| What rests on this | uses, what waits for another look | EL-IMPACT |
| Correcting | change, reject, accept, add, structure changes, undo, offer to the team | EL-CORR |
| Review | list, settle | EL-REVIEW |
| Notes | list, leave, remove | EL-TALK |
| Across | search, filter, themes, identities, ask | EL-SYN |
| Lenses, analyses, kinds of content | list, draw up from passages, write, try, run, set defaults | EL-LENS, EL-STUDY |
| Artifacts | make, fill, choose, write, approve, give out, compare | EL-ARTIF |
| Company | ask, themes, what is known, rights to look | EL-WIDE, EL-TEAMS |
| Out | export, import, share, withdraw, stand-ins | EL-DELIV |
| Owner | services, limits, methods, retention, removal, access record | EL-REACH, EL-OPS, EL-LOOKS |
Every refusal carries a kind (not signed in, not allowed, not found, not valid, in conflict, over
the limit, unavailable), a sentence for the person, and what they can do about it.

## DR-APP-001 Refuse in one form

Every refusal by the application interface shall carry its kind, a reason in plain words, and what can be done.

- **Satisfies:** DR-WEB-003, REQ-01.1.4
- **Acceptance:** Every refusal in the test suite has all three.

## DR-APP-002 Hide what exists

The application interface shall answer the same for something that does not exist and something the asker may not see.

- **Satisfies:** DR-SYS-005
- **Acceptance:** The two replies are equal but for the address asked about.

## DR-APP-003 Carry the version a change was made on

Each change sent through the application interface shall name the version it was made on.

- **Satisfies:** REQ-07.3.4
- **Acceptance:** A change without one is refused, and one made on an old version is kept as a conflict.

## DR-APP-004 Return long work at once

The application interface shall return a run to follow, rather than wait, for anything that needs an outside service.

- **Satisfies:** DR-SVC-002
- **Acceptance:** Applying a lens returns within the time of an ordinary request. Asking a question is the exception, and shows that work has begun.
