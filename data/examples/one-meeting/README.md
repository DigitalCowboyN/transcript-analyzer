# One meeting, as the system would keep it

`data/samples/team_meeting_mature.txt`, worked through by hand to show what the design means
(DEC-0043, DEC-0044, DEC-0048, DEC-0052, DEC-0053). It is an illustration, not a reference answer: Claude, the assistant working on this project,
read the meeting and wrote the records, and no person has checked them. The people and the company are made up, and so
are the dates, the shares, and the confirmation in the history.

| File | Shows |
| --- | --- |
| [the original](../../samples/team_meeting_mature.txt) | what arrived. It never changes |
| [enriched.jsonl](enriched.jsonl) | what is kept: 81 statements, each with its words, what was meant, and what it does; and the 23 points they act on |
| [about.json](about.json) | what the meeting is, what it was about, and which kinds of content it holds, how likely, and where |
| [asked.txt](asked.txt) | **start here**: some requests, and the replies that a rule writes from those records |
| [history.jsonl](history.jsonl) | two of the entries behind it: what the first reading made of "Perfect." (s26), and what Priya said about that |
| [minutes](artifacts/minutes.txt), [feedback](artifacts/feedback.txt), [decisions](artifacts/decisions.txt) | three artifacts from this one meeting. Statement s12 is in two of them |

What came out of it:

- **A meeting that is more than a meeting.** Seven statements retell what a user said, in five places. One word for the whole would hide them. Where the map says "rule", its places follow from
  the records; the other shares were made up.
- **An "okay" is what it does to a point.** 17 statements have four words or fewer. "Perfect." accepts Ravi's promise to write the design and approves Sam's record of it (s26), and
  later accepts another promise (s68).
- **Where each point stands follows by rule.** Budgets as a range were raised, became a stretch goal, and ended as an objective that may come.
- **Two things were settled and left out when Sam read back the decisions and actions**, and Priya said it was right. The records show which.
- **A question takes a few lines.** Ten usual ones were answered with 230 to 440 characters each. The meeting has 5,600.
- **It found something the reference answers do not mention.** The call is "next week" in s58 and "Thursday", the next day, in s63.
