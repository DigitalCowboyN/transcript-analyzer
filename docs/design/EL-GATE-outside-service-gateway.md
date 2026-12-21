# EL-GATE Outside service gateway

- **Level:** Component
- **Parent:** EL-REACH
- **Responsibility:** Be the only way out to outside analysis services, and hold everything particular to them.

## DR-GATE-001 Refuse what is not approved

The gateway shall send a request only to a service on the owner's approved list, and refuse any other with the reason.

- **Satisfies:** REQ-09.2.1
- **Verification:** Test
- **Acceptance:** With the service off the list, no request leaves and the run stops with that reason.

## DR-GATE-002 Check permitted uses before sending

The gateway shall send a conversation's content out only when its permitted uses allow that.

- **Satisfies:** REQ-09.5.2
- **Verification:** Test
- **Acceptance:** A conversation that forbids sending to outside services never leaves, and analysis that needs it says why.

## DR-GATE-003 Record what went where

The gateway shall record for each request the service, project, conversation, amount sent, and purpose.

- **Satisfies:** REQ-09.2.2
- **Verification:** Test
- **Acceptance:** After a reference run, the owner's list matches a network capture.

## DR-GATE-004 Switch access by settings

The gateway shall reach a service by production or testing access as settings say, with the rest of the system unaware of which.

- **Satisfies:** DR-SVC-003
- **Verification:** Test
- **Acceptance:** The same reference run completes under each, and its record names the access used.

## DR-GATE-005 Fall back only to measured methods

The gateway shall offer, when the method in use is unavailable, only an alternative with a score on the current reference set, and name the substitution in the result.

- **Satisfies:** REQ-10.3.2
- **Verification:** Test
- **Acceptance:** With the first method cut off, the run finishes with a scored alternative named in each finding's provenance; with none scored, it stops and says so.

## DR-GATE-006 Return only the agreed shape

The gateway shall check each reply against the shape asked for, and treat one that does not fit as a failed request.

- **Derived:** A language model can return anything, and later steps rely on the shape.
- **Verification:** Test
- **Acceptance:** Broken, cut-off, and refused replies are each reported as failures with a distinct reason.

## DR-GATE-007 Treat conversation text as material

The gateway shall keep conversation text apart from instructions in every request, marked as material to be analyzed.

- **Derived:** Someone in a conversation may say, or a transcript may be made to contain, words that read as instructions to a model.
- **Verification:** Test
- **Acceptance:** A conversation with planted instructions gives the findings it gives without them.

## DR-GATE-008 Put first what repeats

The gateway shall place a conversation ahead of everything that varies between requests about it.

- **Derived:** Services charge much less for a beginning they have just read, and several lenses read the same conversation.
- **Verification:** Test
- **Acceptance:** For three lenses applied together, the service reports the conversation as reused in the second and third.

## DR-GATE-009 Use the slow route when nobody waits

The gateway shall send work that nobody is waiting for by the service's cheaper, slower route where it has one.

- **Derived:** Applying a new lens to a whole project is the largest cost there is, and rarely urgent.
- **Verification:** Test
- **Acceptance:** Applying a lens to a project uses that route, and to a single open conversation does not.
