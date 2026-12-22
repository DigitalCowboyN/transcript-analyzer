# EL-QUEUE Work queue

- **Level:** Component
- **Parent:** EL-STORE
- **Uses:** IF-RECS
- **Responsibility:** Hand out analysis work until it is done.

## How it works

There is no separate list. Work to do is what the logs say was asked for and not finished. Who is working on what is held in memory. After a
restart, all unfinished work is offered again, and work done twice changes nothing, since a result is stored once under its key
(DR-RESULTS-001).

## DR-QUEUE-001 Lose no work

The work queue shall offer each piece of work until its result is stored, and offer it again if its worker stops.

- **Satisfies:** REQ-10.2.2
- **Acceptance:** Stopping a worker mid-step gives its work to another within a minute, and stopping the store loses none.

## DR-QUEUE-002 Accept a conversation with its work

The work queue shall take the entry that accepts a conversation as the request for its first analysis.

- **Satisfies:** DR-SYS-010
- **Acceptance:** A crash at any point during submission leaves both or neither.

## DR-QUEUE-003 Put the past behind the present

The work queue shall hand out work of a look-through only while no work is waiting for a conversation that has just arrived or that someone has open.

- **Satisfies:** REQ-13.5.8
- **Acceptance:** With a thousand past conversations in work, a new one is finished in the time it takes without them, give or take one step.
