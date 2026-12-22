# EL-MEANING Meaning reader

- **Level:** Component
- **Parent:** EL-PIPE
- **Uses:** IF-CHOOSE, IF-LANGS, IF-METHODS, IF-OUTSIDE
- **Responsibility:** Find out what was meant by every statement and what it does to what is on the table, and leave no statement out.

## How it works

This is the heart of the system. Every finding, artifact, and overview is made from what this part gives.

It names the points a conversation puts on the table and says what each statement means in full. Whatever is a choice between readings it puts to the
judge as a closed question (IF-CHOOSE): what does this statement do, to which point, to whom, is this a yes or only listening? It puts the answers together
into the statement's context, compares them with what came later, and counts that every statement has one.

**How the judging is done is open** (DEC-0051). It is the next step, and settled by a trial. So the requirements below say what has to come out and not how.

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

The meaning reader shall name everything a statement does in the conversation, from the list above.

- **Satisfies:** REQ-16.1.2
- **Acceptance:** On the reference meeting, "Yes, please log that" answers, approves, and asks; accuracy over marked statements meets the target (OQ-4).

## DR-MEANING-002 Name what it responds to

The meaning reader shall name, for each response, the number of every statement it responds to, however far back.

- **Satisfies:** REQ-16.1.3
- **Acceptance:** On the reference meeting, each "Perfect" names the promise it accepts; a reply planted forty statements after its question names it.

## DR-MEANING-003 Name whom it addresses

The meaning reader shall name the persons a statement addresses, or say that it is meant for all.

- **Satisfies:** REQ-16.1.4
- **Acceptance:** On the reference meeting, each request made to one person names them.

## DR-MEANING-004 Say what its words stand for

The meaning reader shall say what each word that points elsewhere stands for, where the statement cannot be understood without it.

- **Satisfies:** REQ-16.1.5
- **Acceptance:** On the reference meeting, "that" in "I can own the technical design for that" names the decision before it.

## DR-MEANING-005 Presume listening

The meaning reader shall return a short reply as agreement, a promise, or an answer only when it names what is agreed to, promised, or answered.

- **Satisfies:** REQ-16.1.6
- **Rationale:** A yes to nothing in particular is not a yes.
- **Acceptance:** In the marked set of short replies, the share of listening sounds taken for agreement stays below the target (OQ-4).

## DR-MEANING-006 Return the doubt

The meaning reader shall return, for a statement that can be read in several ways, the likeliest and the others, marked as doubtful.

- **Satisfies:** REQ-16.1.7
- **Acceptance:** On statements that two people marked differently, both readings come back.

## DR-MEANING-007 Count what came back

The meaning reader shall ask again for every statement that got no context, and name those that still have none.

- **Satisfies:** REQ-02.4.8
- **Acceptance:** With a tenth of the lines removed from a recorded reply, exactly those are asked for again; with them withheld a second time, exactly those are named.

## DR-MEANING-008 Look twice where it matters

The meaning reader shall have short replies, doubtful statements, and those that a decision, promise, or agreement rests on read a second time, apart from the first reading, and mark each as doubtful where the two differ.

- **Satisfies:** REQ-16.1.6, REQ-16.1.7
- **Rationale:** Retired: it settled how judging is done before anything was tried. One judgment checking another is now one of the ways to be compared (DEC-0051, DR-JUDGE-004).
- **Acceptance:** Of errors planted in a recorded first reading of such statements, the share marked as doubtful meets the target (OQ-4).
- **Status:** retired

## DR-MEANING-009 Read long conversations in parts

The meaning reader shall read a conversation beyond the reading length in the parts the reading planner made, and look again at every statement that responds to something outside its part.

- **Satisfies:** REQ-03.6.1
- **Acceptance:** On the long reference conversations, accuracy in every tenth is within the tolerance of that on short ones.

## DR-MEANING-010 Leave out excluded passages

The meaning reader shall not send a statement that a person excluded, and mark it as excluded.

- **Satisfies:** REQ-05.2.4
- **Acceptance:** The request for a conversation with an excluded passage does not hold its words.

## DR-MEANING-011 Say in full what was meant

The meaning reader shall give for each statement one sentence that says what was meant, with the names, things, and dates it is about in place of words that point to them.

- **Satisfies:** REQ-16.1.1
- **Acceptance:** On the reference meeting, "Perfect." becomes a sentence that names Priya, Ravi, the design document, and 2026-03-27. A person who reads only these sentences answers ten questions about the meeting as someone who read it does.

## DR-MEANING-012 Mark what is said indirectly

The meaning reader shall mark each statement whose words say something else than what was meant, and give both.

- **Satisfies:** REQ-16.1.8
- **Acceptance:** Of the marked indirect statements and the plain ones that look like them, the shares found and falsely found meet the target (OQ-4).

## DR-MEANING-013 Say what each statement did to each point

The meaning reader shall name for each statement the points it raises or acts on, and what it does to each, from the list in SM-COURSE.

- **Satisfies:** REQ-16.2.2
- **Acceptance:** On the reference meeting, the promise to write the design is offered in s23, promised in s24, recorded in s25, accepted in s26, read back in s74, and confirmed in s78.

## DR-MEANING-014 Look again when something bears on it

The meaning reader shall judge a statement again when a later statement, conversation, or correction names the same point and does not fit what was understood, and leave all others as they are.

- **Satisfies:** REQ-16.4.1, REQ-16.3.2
- **Acceptance:** A later meeting in which Ravi denies having agreed to the date has s24 and s26 judged again, and nothing else.

## DR-MEANING-015 Know what kind of talk it is

The meaning reader shall have in view, when it reads any part of a conversation, what kind of conversation it is and what it is about.

- **Satisfies:** REQ-16.1.1, REQ-16.1.6
- **Rationale:** An interviewer's "right" mostly keeps the other talking. The same word from a manager in a meeting can settle something.
- **Acceptance:** Every request about a part of a reference conversation holds both, as the map or a person gives them.

## DR-MEANING-016 Understand a part from itself

The meaning reader shall be given for an opened part only its statements, their speakers, and the corrections to these, and say of whatever points outside that it is not shown.

- **Satisfies:** REQ-18.3.3
- **Acceptance:** No request for the opened part of the board meeting holds a word of the closed one, and "that" in s19 comes back as not shown.
