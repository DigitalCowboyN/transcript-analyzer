# EL-API Front door

- **Level:** Component
- **Parent:** EL-SVC
- **Uses:** IF-ADD, IF-ARTS, IF-ASKER, IF-BUDGET, IF-CHANGE, IF-CURRENT, IF-DELIVER, IF-DOUBT, IF-FEED, IF-FIND, IF-GROUPS, IF-LENSES, IF-LOOKED, IF-MAY, IF-METHODS, IF-RELEASES, IF-RESTS, IF-STUDIES, IF-TALKING, IF-USECHK, IF-WHOSE, IF-WIDEQ, IF-WIPE, IF-WORK
- **Technology:** HTTP, JSON (DEC-0022)
- **Responsibility:** Hand out the web app, take every request from people and programs, pass each to the part that does it, and push changes to those watching.

## DR-API-001 Refuse the unnamed

The front door shall refuse a request that carries no valid credential, whether a sign-in, a program's, or a shared reading's, before any part but the sign-in keeper sees it.

- **Satisfies:** DR-SYS-005
- **Acceptance:** Requests with no credential, an expired one, and an altered one are refused, and only the sign-in keeper is called.

## DR-API-002 Publish its description

The front door shall publish a versioned, machine-readable description of every request and of what a finding contains.

- **Satisfies:** REQ-07.2.2
- **Acceptance:** Every response in the test suite conforms to the description version it names.

## DR-API-003 Offer tools the same reads as the app

The front door shall let a program list conversations and read their findings and evidence through the requests the web app uses.

- **Satisfies:** REQ-07.2.1
- **Acceptance:** A program with a credential for the reference project retrieves every finding with no manual step.

## DR-API-004 Push changes to viewers

The front door shall send each change in a project to everyone viewing it, within the target time.

- **Satisfies:** REQ-07.3.2
- **Acceptance:** A correction by one reviewer reaches a second viewer within target (OQ-4) without a request from them.

## DR-API-005 Let versions overlap

The front door shall keep serving the previous version of its interface for a stated time after a new one.

- **Derived:** Outside programs cannot change on the day the system does.
- **Acceptance:** Requests written for the previous version succeed until its stated end.
