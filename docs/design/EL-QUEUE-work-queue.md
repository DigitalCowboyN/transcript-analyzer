# EL-QUEUE Work queue

- **Level:** Component
- **Parent:** EL-STORE
- **Responsibility:** Hold analysis work until it is done.

## DR-QUEUE-001 Lose no work

The work queue shall keep each piece of work until its result is stored, and offer it again if its worker stops.

- **Satisfies:** REQ-10.2.2
- **Verification:** Test
- **Acceptance:** Stopping a worker mid-step gives its work to another within a minute.

## DR-QUEUE-002 Accept a conversation with its work

The work queue shall take a conversation's first piece of work in the same transaction that stores the conversation.

- **Satisfies:** DR-SYS-010
- **Verification:** Test
- **Acceptance:** A crash at any point during submission leaves both or neither.
