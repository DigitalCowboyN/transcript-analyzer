# EL-COPIES Enriched copies

- **Level:** Component
- **Parent:** EL-STORE
- **Uses:** IF-LINKED
- **Responsibility:** Keep the enriched copy of every conversation and artifact, and an overview of every level above them, and write out from them what is asked for.

## What it writes

| Copy | Of | Holds |
| --- | --- | --- |
| Enriched copy | a conversation | a record for each statement with its words, meaning, and context, and one for each point (DEC-0044) |
| Enriched artifact | an artifact | its parts, each with the statements it rests on and their words |
| Overview | a conversation, project, or team | what it holds, in lines that lead to it. For a conversation: its map (DA-MAP). Above that: kinds of content, themes with counts by month, decisions, names, artifacts |

It listens to the opened project. After each change it writes the copies that the change touches, whole, beside the old ones, and then puts them in their place.

## How it writes them out

Nobody has to read a copy from end to end. What is asked for by address or by meaning is given as records to a program, or as a few lines to a reader or a language model. Lines are
written from the records by a fixed rule, at the moment they are asked for. [An example](../../data/examples/one-meeting/asked.txt) shows some.

## DR-COPIES-001 Let every piece stand alone

Each statement, finding, and part in an enriched copy shall carry who said or made it, when, its meaning and context, its doubt, and its address.

- **Satisfies:** REQ-15.1.1
- **Acceptance:** Any one piece cut out of a copy answers who, when, to what, and how surely, without the rest.

## DR-COPIES-002 Be written with the change

The enriched copies part shall write every copy that a change touches before it confirms that change as shown, and name in it the last entry it includes.

- **Satisfies:** REQ-15.1.2
- **Acceptance:** A copy read right after a correction holds it; a store stopped between the entry and the copy writes the copy anew when it starts.

## DR-COPIES-003 Keep an overview of every level

The enriched copies part shall keep an overview of each conversation, project, and team, each line of which leads to what it stands for.

- **Satisfies:** REQ-15.1.3, REQ-14.1.1
- **Acceptance:** On the generated company, every overview names each thing below it, and each line opens what it names.

## DR-COPIES-004 Keep apart what may leave the team

The enriched copies part shall write each overview above a conversation twice, once from everything and once only from conversations that may be used outside the team.

- **Satisfies:** REQ-14.2.4
- **Acceptance:** The second one is the same whether or not a conversation without that agreement exists.

## DR-COPIES-005 Be safe to throw away

The enriched copies part shall be able to write every copy anew, in this or another form, from originals, logs, and results.

- **Satisfies:** REQ-15.3.2
- **Acceptance:** With all copies deleted, new ones are equal; written in a second form and back, they are equal again.

## DR-COPIES-006 Write out without interpreting

The enriched copies part shall write out any statement, point, or set of them from its records by a fixed rule that adds and leaves out nothing but what the request names.

- **Satisfies:** REQ-15.1.5
- **Rationale:** What is understood was settled when it was judged. A step that words it anew would be one more place to get it wrong.
- **Acceptance:** Lines written from any record of the reference meeting and read back by a program give the same record.

## DR-COPIES-007 Keep a copy for each opened part

The enriched copies part shall keep for each different set of opened statements a copy that holds these statements, what was understood from them alone, and nothing else.

- **Satisfies:** REQ-18.3.2, REQ-18.3.3
- **Acceptance:** The copy for the product project is the same whatever the closed part of the meeting says. Two projects given the same statements get the same copy.

## DR-COPIES-008 Give a state as it stood

The enriched copies part shall write out a copy as it stood at any entry of its log, marked as no longer the latest where it is not.

- **Satisfies:** REQ-18.2.4
- **Acceptance:** A reader given the state of one day gets the same after ten corrections.
