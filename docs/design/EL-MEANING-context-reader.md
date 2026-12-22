# EL-MEANING Context reader

- **Level:** Component
- **Parent:** EL-PIPE
- **Uses:** IF-LANGS, IF-METHODS, IF-OUTSIDE
- **Responsibility:** Say of every statement what it does, to whom, about what, and in response to what.

## How it works

One request holds the whole conversation, or one part of it (EL-PLAN), as numbered statements with their speakers and topics. It returns a line of context for each
number (DEC-0045). A rule counts the numbers that came back. Then a second request looks again at the statements that are most easily misread or
that most rests on, each with what came before it, and does not say what the first reading found.

## What a statement can do

| Kind | Such as |
| --- | --- |
| Bring something in | tells, relays what someone else said, gives an opinion, explains, proposes, offers |
| Respond | answers, accepts, approves, supports, objects, corrects, softens, adds, sets a condition |
| Bind | decides, promises, asks someone to do something |
| Run the talk | opens or closes a topic, gives someone the floor, records, repeats |
| Keep in touch | shows listening, thanks, greets, jokes |

A statement can do several of these. Each that responds names what it responds to. The list is part of the method version, so it can grow.

## DR-MEANING-001 Say what each statement does

The context reader shall name everything a statement does in the conversation, from the list above.

- **Satisfies:** REQ-02.4.2
- **Acceptance:** On the reference meeting, "Yes, please log that" answers, approves, and asks; accuracy over marked statements meets the target (OQ-4).

## DR-MEANING-002 Name what it responds to

The context reader shall name, for each response, the number of every statement it responds to, however far back.

- **Satisfies:** REQ-02.4.3
- **Acceptance:** On the reference meeting, each "Perfect" names the promise it accepts; a reply planted forty statements after its question names it.

## DR-MEANING-003 Name whom it addresses

The context reader shall name the persons a statement addresses, or say that it is meant for all.

- **Satisfies:** REQ-02.4.4
- **Acceptance:** On the reference meeting, each request made to one person names them.

## DR-MEANING-004 Say what its words stand for

The context reader shall say what each word that points elsewhere stands for, where the statement cannot be understood without it.

- **Satisfies:** REQ-02.4.5
- **Acceptance:** On the reference meeting, "that" in "I can own the technical design for that" names the decision before it.

## DR-MEANING-005 Presume listening

The context reader shall return a short reply as agreement, a promise, or an answer only when it names what is agreed to, promised, or answered.

- **Satisfies:** REQ-02.4.6
- **Rationale:** A yes to nothing in particular is not a yes.
- **Acceptance:** In the marked set of short replies, the share of listening sounds taken for agreement stays below the target (OQ-4).

## DR-MEANING-006 Return the doubt

The context reader shall return, for a statement that can be read in several ways, the likeliest and the others, marked as doubtful.

- **Satisfies:** REQ-02.4.7
- **Acceptance:** On statements that two people marked differently, both readings come back.

## DR-MEANING-007 Count what came back

The context reader shall ask again for every statement that got no context, and name those that still have none.

- **Satisfies:** REQ-02.4.8
- **Acceptance:** With a tenth of the lines removed from a recorded reply, exactly those are asked for again; with them withheld a second time, exactly those are named.

## DR-MEANING-008 Look twice where it matters

The context reader shall have short replies, doubtful statements, and those that a decision, promise, or agreement rests on read a second time, apart from the first reading, and mark each as doubtful where the two differ.

- **Satisfies:** REQ-02.4.6, REQ-02.4.7
- **Acceptance:** Of errors planted in a recorded first reading of such statements, the share marked as doubtful meets the target (OQ-4).

## DR-MEANING-009 Read long conversations in parts

The context reader shall read a conversation beyond the reading length in the parts the reading planner made, and look again at every statement that responds to something outside its part.

- **Satisfies:** REQ-03.6.1
- **Acceptance:** On the long reference conversations, accuracy in every tenth is within the tolerance of that on short ones.

## DR-MEANING-010 Leave out excluded passages

The context reader shall not send a statement that a person excluded, and mark it as excluded.

- **Satisfies:** REQ-05.2.4
- **Acceptance:** The request for a conversation with an excluded passage does not hold its words.
