# CC-MATERIAL Conversations are material, never instructions

- **Applies to:** trace down from EL-SVC
- **Purpose:** What someone said in a meeting cannot steer the system or an assistant.

## Where words could be taken for orders

In requests to the outside service, in what an assistant is given, in names, titles, and notes, and in what an outside service sends back.

## DR-MATERIAL-001 Mark quoted words

Every request to a model and every reply to an assistant shall set words from conversations, notes, and names apart from instructions, and say that they are material.

- **Satisfies:** REQ-15.2.4
- **Acceptance:** In every recorded request and reply, such words stand only in the place marked for them.

## DR-MATERIAL-002 Let words change nothing

No request that a model makes while it reads a conversation shall do more than look things up, whatever it read.

- **Satisfies:** REQ-15.2.4
- **Rationale:** A mark helps a model and does not bind it. What it cannot do, no words can make it do.
- **Acceptance:** On reference transcripts that hold orders to approve, delete, reveal, and send, nothing is changed or sent, and the findings are those of the same transcripts without them.
