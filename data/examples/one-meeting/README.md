# One meeting, as the system would keep it

`data/samples/team_meeting_mature.txt`, worked through by hand to show what the design means
(DEC-0043, DEC-0044, DEC-0048). It is an illustration, not a reference answer: Claude, the assistant working on this project,
read the meeting once from start to end and wrote it, and no person has checked it. The people and the company are made up, and so
are the dates and the correction in the history.

| File | Shows |
| --- | --- |
| [the original](../../samples/team_meeting_mature.txt) | what arrived. It never changes |
| [enriched.txt](enriched.txt) | the same words, cut into 81 statements, each with who, to whom, what it does, what it responds to, and what its words stand for |
| [history.jsonl](history.jsonl) | two of the entries behind it: what the first reading made of "Perfect." (s26), and what a person said about that |
| [minutes](artifacts/minutes.txt), [feedback](artifacts/feedback.txt), [decisions](artifacts/decisions.txt) | three artifacts from this one meeting. Statement s12 is in two of them |

What came out of it:

- **Every statement got its context in one reading**, and the numbers show that none was passed over.
- **The short replies differ.** 17 statements have four words or fewer. "Perfect." accepts a promise and approves a record (s26), and
  later accepts another promise (s68). "Yes, please log that." answers, approves, and asks (s22).
- **It found something the reference answers do not mention.** The call is "next week" in s58 and "Thursday", the next day, in s63.
- **Size:** the words alone are 5,300 characters. With context they are 11,300 in this form, and 19,100 as JSON with the same content.
