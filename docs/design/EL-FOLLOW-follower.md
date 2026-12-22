# EL-FOLLOW Follower

- **Level:** Component
- **Parent:** EL-STORE
- **Uses:** IF-RECS
- **Responsibility:** Give what happened in each project, in order, to everyone who has to hear of it.

## How it works

It writes nothing. The log is the news (DEC-0040), and the follower reads it out from wherever a listener left off.

## DR-FOLLOW-001 Tell what the log says

The follower shall give each accepted entry as one piece of news, and nothing that is not in a log.

- **Satisfies:** DR-STORE-002
- **Rationale:** Telling apart from the change loses the news in a crash, or tells of things that never happened.
- **Acceptance:** Crashes injected around every change leave no change untold and no news without a change.

## DR-FOLLOW-002 Go on from any number

The follower shall give the entries of a project after any number asked for, however old.

- **Derived:** A tool or viewer that was away can catch up.
- **Acceptance:** A listener that was away for a month gets every change since, once each.
