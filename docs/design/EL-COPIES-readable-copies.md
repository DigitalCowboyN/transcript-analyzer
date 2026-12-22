# EL-COPIES Readable copies

- **Level:** Component
- **Parent:** EL-STORE
- **Uses:** IF-LINKED
- **Responsibility:** Keep an enriched copy of every conversation and artifact, and an overview of every level above them, in the form models read best.

## What it writes

| Copy | Of | Holds |
| --- | --- | --- |
| Enriched copy | a conversation | its statements with their context, in the form of DEC-0044 |
| Readable artifact | an artifact | its parts, each with the statements it rests on and their words |
| Overview | a conversation, project, or team | what it holds, in lines that lead to it: themes with counts by month, decisions, names, artifacts |

It listens to the opened project. After each change it writes the copies that the change touches, whole, beside the old ones, and then puts them in their place.

## DR-COPIES-001 Let every piece stand alone

Each statement, finding, and part in a readable copy shall carry who said or made it, when, its context, its doubt, and its address.

- **Satisfies:** REQ-15.1.1
- **Acceptance:** Any one piece cut out of a copy answers who, when, to what, and how surely, without the rest.

## DR-COPIES-002 Be written with the change

The readable copies part shall write every copy that a change touches before it confirms that change as shown, and name in it the last entry it includes.

- **Satisfies:** REQ-15.1.2
- **Acceptance:** A copy read right after a correction holds it; a store stopped between the entry and the copy writes the copy anew when it starts.

## DR-COPIES-003 Keep an overview of every level

The readable copies part shall keep an overview of each conversation, project, and team, each line of which leads to what it stands for.

- **Satisfies:** REQ-15.1.3, REQ-14.1.1
- **Acceptance:** On the generated company, every overview names each thing below it, and each line opens what it names.

## DR-COPIES-004 Keep apart what may leave the team

The readable copies part shall write each overview above a conversation twice, once from everything and once only from conversations that may be used outside the team.

- **Satisfies:** REQ-14.2.4
- **Acceptance:** The second one is the same whether or not a conversation without that agreement exists.

## DR-COPIES-005 Be safe to throw away

The readable copies part shall be able to write every copy anew, in this or another form, from originals, logs, and results.

- **Satisfies:** REQ-15.3.2
- **Acceptance:** With all copies deleted, new ones are equal; written in a second form and back, they are equal again.
