# CAP-18 Hold conversations in custody

**Intent.** Make sure that someone answers for every conversation, and that each person sees of it what they
should and no more. Three things are kept apart that are easily taken for one: the transcript, which never changes; its
enriched version, which goes on changing; and the insights drawn from it, which travel furthest. A product team
can then learn what a board meeting said about its product, and nothing of what the leadership said among themselves in the same hour.

**Sources.** OWNER (2026-12-22: "who it belongs to and who can see it", "the inclusion of it in a project", the transcript and
"the enriched version of it which changes over time", "access to certain insights about a tool from a board
meeting"); NEW. What participants agreed to is in CAP-09, personal and team spaces are in CAP-11, and the view across the company is in CAP-14.
Whatever a custodian opens stays within what participants agreed to.

## UC-18.1 Know whose a conversation is

- **Actor:** Custodian
- **Goal:** Be the one who answers for a conversation, and be known as such.
- **Outcome:** Every conversation has one custodian from the day it arrives, and nobody else decides about it.

### REQ-18.1.1 One custodian

The system shall keep for each conversation exactly one custodian, a person or a team, from its arrival to its removal.

- **Acceptance:** In a random sequence of arrivals, handovers, and leavings, every conversation has one custodian at every step.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-18.1.2 The custodian decides

The system shall let only its custodian open a conversation to others, hand it on, or have it removed, apart from removals that a participant or its retention period asks for.

- **Acceptance:** A project lead who works with a conversation of another team is refused all three, with the custodian named.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-18.1.3 Custody covers what is made from it

The system shall keep everything made from a conversation within what its custodian opened or released, whoever made it and whenever.

- **Rationale:** Otherwise closing a transcript closes nothing: what matters in it is already in the minutes.
- **Acceptance:** A finding, a theme, an artifact, and an answer made in three projects from one closed conversation are all closed to those it is closed to.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.1.4 Hand custody on

The system shall let a custodian hand a conversation to another person or team, once they accept it, with everything that was opened staying as it was.

- **Acceptance:** After a handover the new custodian can close it and the old one cannot, and nobody else sees more or less than before.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.1.5 Never without a custodian

The system shall pass a conversation whose custodian leaves to someone the owner names, and open it to nobody new until then.

- **Acceptance:** When a reference person leaves, each of their conversations waits for a name, and a request to open one in between is refused.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.1.6 Running it is not reading it

The system shall give whoever runs it no words, titles, or insights of a conversation that its custodian has not opened to them.

- **Rationale:** Nobody brings a board meeting to a system whose keeper can read it.
- **Acceptance:** The owner of a reference company sees how many conversations there are, their size, cost, and custodians, and not what one of them is about.
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-22)

## UC-18.2 Open a conversation to the right people

- **Actor:** Custodian
- **Goal:** Let others work with a conversation, as far as they need to.
- **Outcome:** Those it was opened to see what was opened, in the form chosen, for as long as it was meant.

### REQ-18.2.1 Closed until opened

The system shall show a new conversation to its custodian alone, until they, or a default they set for its kind, open it.

- **Rationale:** Closing what everyone has read comes too late.
- **Acceptance:** A meeting added to a team space with no default is seen by its lead alone; one whose kind was only found, and stated by nobody, is opened by no default.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.2.2 Open to people, teams, and projects

The system shall let a custodian open a conversation to people, to teams, and to projects.

- **Acceptance:** One reference conversation opened to one of each is seen by exactly those.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-18.2.3 Choose what is opened

The system shall let a custodian open the transcript, the enriched version, or only the insights drawn from it, each without the others.

- **Rationale:** A participant may be given the words they spoke and not what was made of them. A product team may need the insight and not the words.
- **Acceptance:** Three readers of one conversation, given one each, are each refused the other two.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-18.2.4 As it stands, or as it stood

The system shall let a custodian open an enriched version either with every later change or as it stood at a moment they choose.

- **Rationale:** The enriched version goes on changing. Whoever opened it in March did not agree to what it says in June.
- **Acceptance:** After a correction, a reader given the first sees it, and a reader given the second sees the state of the chosen day, and that it is no longer the latest.
- **Priority:** Should
- **Source:** OWNER (2026-12-22)

### REQ-18.2.5 End what was opened

The system shall end an opening on the date set for it or when the custodian says so, from the next request on.

- **Acceptance:** The first request after either is refused, in every project and answer the conversation had reached.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.2.6 See it as they see it

The system shall show a custodian exactly what a given person, team, or project sees of a conversation, before it is opened and after.

- **Rationale:** Nobody can tell from a list of rights what somebody will read.
- **Acceptance:** For ten openings, what the custodian was shown before equals what the reader then gets.
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.2.7 Ask for more

The system shall let a person ask a custodian to open something, and tell them nothing about it by the asking.

- **Acceptance:** A request about a closed conversation and one about something that does not exist get the same reply.
- **Priority:** Could
- **Source:** NEW (custody, 2026-12-22)

## UC-18.3 Open part of a conversation

- **Actor:** Custodian
- **Goal:** Let the product team see what a board meeting said about their product, and nothing else of it.
- **Outcome:** The part is open and useful by itself, and tells nothing of the rest.

### REQ-18.3.1 Draw lines within a conversation

The system shall let a custodian give any run of statements an audience of its own.

- **Acceptance:** In the reference board meeting, statements 1 to 8 and 19 to 23 are opened to the product team, and the rest to nobody.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-18.3.2 Show nothing of the rest

The system shall show those who may see only a part no words, speakers, subjects, or insights of the rest.

- **Acceptance:** A search of everything the product team can reach finds none of the names, words, and subjects planted in the closed part.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-18.3.3 Keep the rest out of what an open part is said to mean

The system shall let nothing in the enriched version of an opened part tell what only the closed rest tells.

- **Rationale:** What a statement means often comes from another one. The meaning then carries the closed part out through the open one.
- **Acceptance:** "Does that move the importer?" is given to the product team as asking about something they cannot see, and not as asking about a dismissal.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.3.4 Say that it is not everything

The system shall tell whoever sees a part, or an answer that something was left out of, that it is not everything, and not what is missing.

- **Rationale:** "The board raised no objection" is wrong if it only means that none was in the open part.
- **Acceptance:** Every view of the opened part says so, and none says how it could be named.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.3.5 Suggest where to draw the lines

The system shall suggest to a custodian which statements may need to stay closed, how likely each is, and for what reason, such as talk about a person who is not present, pay, health, legal advice, or plans not yet announced.

- **Acceptance:** On conversations marked by two people, the share of such statements that no suggestion names stays below the target (TBD).
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.3.6 Open nothing on a likelihood

The system shall open nothing that a person, or a default a person set, has not opened, however sure it is.

- **Acceptance:** With every suggestion at its surest, nothing is opened until the custodian says so.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.3.7 Keep the lines where they were drawn

The system shall keep each audience with its statements when a conversation is corrected, divided differently, or understood anew.

- **Acceptance:** After its topics are redrawn, exactly the same statements of the reference board meeting are open.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.3.8 Tell when an open statement looks different

The system shall tell the custodian when an opened statement comes to be understood as something that may need to stay closed.

- **Acceptance:** After a correction shows that "the lead" was a person and not a product, the custodian of the reference meeting is asked to look at that statement.
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-22)

## UC-18.4 Pass on an insight without its source

- **Actor:** Custodian
- **Goal:** Let people act on what a conversation showed when they may not see the conversation.
- **Outcome:** They have the insight, know that something stands behind it and whom to ask, and cannot tell more.

### REQ-18.4.1 No more open than what it rests on

The system shall show an insight only to those who may see insights from everything it rests on, unless it was released.

- **Acceptance:** A finding that rests on one open and one closed statement is closed; one that rests on two open ones is open.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-18.4.2 Check how far it goes

The system shall compare, before an insight goes to people who may not see what it rests on, whom it reaches and what it tells with what its sources were open to.

- **Rationale:** What is wrong with passing something on is that it goes further than was meant. That can be checked without anybody reading it.
- **Acceptance:** No path to such a reader exists for an unchecked text, and for ten pairs of sources and readers the difference equals one worked out by hand.
- **Priority:** Must
- **Source:** OWNER (2026-12-23: a check on scope, and not a person, for each)

### REQ-18.4.3 Point out what would give it away

The system shall show with an insight that waits for a custodian which words of the text repeat a closed statement, and how likely it is that the text tells what only a closed one tells.

- **Acceptance:** "The fix moves to April because engineering gets a new head" is marked with the statements it gives away; "the fix is due in April" is not.
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.4.4 Say that something stands behind it

The system shall show with a released insight that it rests on something closed, since when it has been open to its readers, and whom to ask.

- **Rationale:** An insight without evidence would otherwise pass for one that nobody can support.
- **Acceptance:** A reader of a released insight finds all three, and nothing that leads further.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.4.5 Keep a release as it was read

The system shall show a released insight in the words that were checked, and check it again when what it rests on has changed.

- **Acceptance:** After a correction beneath it, the released text is unchanged, and its readers see that it is being looked at again until the check is done.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.4.6 Ask every custodian

The system shall release an insight that waits for a person, and rests on conversations of several custodians, only when each of them has said yes.

- **Acceptance:** With three custodians and two yeses, nothing is released.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.4.7 Wait for a person when it goes much further

The system shall hold an insight that goes much further than its sources until its custodian has read it as it will be shown, and said yes.

- **Acceptance:** Of twenty insights of the reference meeting, ten of which go much further, those ten wait, and none of them reaches anybody before a yes.
- **Priority:** Must
- **Source:** OWNER (2026-12-23)

### REQ-18.4.8 Tell the custodian every time

The system shall tell the custodian of each insight that goes further than its sources, whether or not it waited for them.

- **Acceptance:** For the twenty, the custodian hears of all twenty, and of ten of them after they went.
- **Priority:** Must
- **Source:** OWNER (2026-12-23)

### REQ-18.4.9 Record each choice to go further

The system shall record each choice to let an insight go further, with whom it reached before and after, what was found, and who or what chose.

- **Acceptance:** From the record alone, somebody else says for each of the twenty why it went or waited.
- **Priority:** Must
- **Source:** OWNER (2026-12-23)

### REQ-18.4.10 Be stricter where it matters

The system shall let a custodian have every insight from a conversation, or from chosen statements, wait for them.

- **Acceptance:** With that wish on one statement, an insight that rests on it waits, and one that does not goes as before.
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-23)

### REQ-18.4.11 Pass the rest on without waiting

The system shall pass on an insight that goes only a little further than its sources without waiting for anybody.

- **Acceptance:** The other ten of the twenty reach their readers with nobody at hand.
- **Priority:** Must
- **Source:** OWNER (2026-12-23)

### REQ-18.4.12 End it

The system shall let a custodian end a released insight at any time.

- **Rationale:** What went out by itself may be found wrong by the first person who reads it.
- **Acceptance:** From the next request on, nobody it was released to gets it, and the record says who had seen it.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-23)

### REQ-18.4.13 Set what "much further" means

The system shall let the company set what makes an insight go much further than its sources.

- **Rationale:** Where that line runs differs from company to company, and it moves as people learn which insights they would rather have read first.
- **Acceptance:** One insight goes by itself under one setting and waits under another, and the record names the line that made the difference.
- **Priority:** Must
- **Source:** OWNER (2026-12-24: expansion of scope is configured by each project)

## UC-18.5 Take a conversation into a project

- **Actor:** Researcher
- **Goal:** Work with conversations that others answer for.
- **Outcome:** A project holds what it was given, on the terms it was given, and what is made there is its own.

### REQ-18.5.1 In any number of projects

The system shall let a conversation be part of any number of projects without being copied or changing hands.

- **Acceptance:** The reference board meeting is in a board project whole and in a product project in part, and is one conversation.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-18.5.2 On the terms it was given

The system shall take a conversation into a project only as its custodian allows: which part, in which form, for which purpose, and for how long.

- **Acceptance:** A project given one part for one purpose is refused the rest, and refused that part for another purpose.
- **Priority:** Must
- **Source:** OWNER (2026-12-22)

### REQ-18.5.3 A project sees what it was given

The system shall show and use in a project the same of each conversation for everyone in it, whatever any of them may see elsewhere.

- **Rationale:** What people make together goes to all of them. If each saw something else, the one who sees most would give it away without noticing.
- **Acceptance:** A board member who works in the product project finds only the opened part there, and an analysis they start there rests on nothing else.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.5.4 Keep a project's work its own

The system shall keep the findings, corrections, and notes made in a project with that project, until the custodian takes them into the conversation.

- **Acceptance:** Two projects correct one statement differently; each sees its own, and the custodian sees both offered.
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.5.5 Take it back

The system shall close to a project, when a conversation is taken back from it, the words and every insight that rests on them, and say at each place that something was taken back.

- **Acceptance:** After the reference board meeting is taken back, the product project holds none of its words and names each finding, theme, and artifact part that lost something.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.5.6 See how far it has gone

The system shall show a custodian every project, artifact, release, and reader that a conversation or a part of it has reached.

- **Acceptance:** For the reference board meeting, the list equals the one kept by hand.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.5.7 Tell when a project grows

The system shall tell a custodian when more people come into a project that holds their conversation, and close it to them until the custodian agrees where they asked for that.

- **Acceptance:** With that asked for, a newcomer to the product project sees everything but the opened part of the board meeting.
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.5.8 Point out what a project was not given

The system shall point out to someone who writes in a project any words that repeat a statement they may see elsewhere and the project was not given.

- **Acceptance:** A board member who types a sentence from the closed part into a note of the product project is asked before it is kept.
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-22)

## UC-18.6 Account for what happened to a conversation

- **Actor:** Custodian
- **Goal:** Show, when asked, where a conversation has been and in whose hands.
- **Outcome:** The answer is there, for any day, without anyone having to remember.

### REQ-18.6.1 Keep the whole history of custody

The system shall record when and from whom a conversation came, each custodian, each opening and release with what it covered, and when each ended.

- **Acceptance:** For the reference board meeting, the record read from start to end gives who was responsible on every day.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.6.2 Say who could see it

The system shall say who could see a given statement at a given time, in which form, and by whose leave.

- **Acceptance:** For ten statements and ten times in a generated history, each answer equals the one worked out by hand.
- **Priority:** Should
- **Source:** NEW (custody, 2026-12-22)

### REQ-18.6.3 Show that the transcript is the one that came

The system shall show for any conversation whether its transcript is still exactly the one that arrived, and what was taken out of it if not.

- **Acceptance:** For an untouched one it says so; for one with a removed participant it names the removal; one altered outside the system is reported.
- **Priority:** Must
- **Source:** NEW (custody, 2026-12-22)
