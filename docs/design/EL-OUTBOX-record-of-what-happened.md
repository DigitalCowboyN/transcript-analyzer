# EL-OUTBOX Record of what happened

- **Level:** Component
- **Parent:** EL-STORE
- **Responsibility:** Hold what happened in each project, in order, for everyone who has to hear of it.

## DR-OUTBOX-001 Record it with the change

The record of what happened shall take each entry in the same transaction as the change it tells of.

- **Satisfies:** DR-STORE-002
- **Rationale:** Telling afterward loses the news in a crash. Telling before tells of things that never happened.
- **Verification:** Test
- **Acceptance:** Crashes injected around every change leave no change without its entry and no entry without its change.

## DR-OUTBOX-002 Keep entries long enough

The record of what happened shall keep entries for a set number of days.

- **Derived:** A tool or viewer that was away can catch up. Older changes are still in the history.
- **Verification:** Test
- **Acceptance:** An entry can be read until its last day and not after.
