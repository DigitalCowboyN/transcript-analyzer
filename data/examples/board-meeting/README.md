# One meeting, and three readers who may see different things of it

A made-up board meeting of 23 statements, worked through by hand to show what custody means (CAP-18, DEC-0055 to DEC-0059). It is an illustration and not a
reference answer: Claude, the assistant working on this project, wrote the meeting and the records, and no person has checked them.

The board talks about a tool, the importer (s1 to s8). Then it decides to dismiss somebody (s9 to s18). Then it says what
that does to the tool (s19 to s23).

| File | Shows |
| --- | --- |
| [seen.txt](seen.txt) | **start here**: the same questions from three readers, and what each gets |
| [meeting.txt](meeting.txt) | what arrived |
| [whole.jsonl](whole.jsonl) | the enriched version, for those who may see everything |
| [opened.jsonl](opened.jsonl) | the enriched version of the opened part, understood from that part alone |
| [custody.json](custody.json) | who answers for the meeting, what was opened to whom, which insights went further and why, and one that was turned back |

What it shows:

- **Hiding statements is not enough.** Leave out s9 to s18, and the meaning of s19 still says that somebody is dismissed. So the
  opened part is understood again by itself.
- **An insight can give away what it rests on.** "Because engineering gets a new head in January" was in the first text for the support team. Each text is checked for
  whom it reaches and what it tells. This one waited for a person, who turned it back. Another one told the importer project nothing it could not know, went by itself, and the custodian was told.
- **What is left still tells something.** A careful reader of the opened part sees that something else was decided, that it delays engineering work by a month, and, from the numbers, about how
  long it was talked about. Whoever finds that too much closes s19 as well, or opens no part and releases the insight.
