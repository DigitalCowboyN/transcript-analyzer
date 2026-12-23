# DEC-0053 A conversation is mapped before it is analyzed, kind by kind

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decisions we'll accept", 2026-12-23), who had asked for it: "Classifying it by kinds and likelihood of different kinds of content being present and where (somehow, this needs analysis). This can be used when an analysis spins up as a first pass"
- **Applies to:** from EL-SURVEY follow parts, provides, owns; DA-CONTENT; trace down from CAP-17

## Context

An analysis has to know whether a conversation holds what it looks for, and where. People rarely say so. One word for the whole, such as "meeting", hides most of it: in the reference
meeting, 7 of 81 statements retell a user's interview, in five places.

## Decision

- **Every conversation gets a map** (DA-MAP): what it is, what it is about, and for each kind of content how likely, how much, and where.
- **Each kind is a yes-or-no question of its own**, asked of each stretch of about ten statements. Shares do not compete and do not add up to one.
- **The whole is judged anew** from the likeliest places, not calculated from them.
- **What follows from meaning is taken from meaning.** Once statements are understood, decisions, promises, aims, problems, and open questions come from the points by rule, and replace the first look.
- **An analysis names the kinds of content it needs.** Its first pass is the map, plus questions about any kind the map does not have yet.
- **The first pass chooses conversations and analyses. It chooses places only in conversations too long to read whole.** Shorter ones are read whole (DEC-0020).
- **It passes something over only for kinds where the loss was measured and is small**, names all of it, and has a sample of it read.
- **An analysis that reads a conversation whole is not told what the map says.** What it finds outside the places then shows, at no cost, what the map misses.

## What was measured

On the five sample conversations and their reference answers:

| Question | Result |
| --- | --- |
| Can telltale words find the places? | No. They find 24 of 69 statements that the answers rest on: 12 of 13 for action items, and 12 of 56 for all others. Of 30 in which someone tells of a problem they find 2 |
| Is one kind found in one corner? | No. With stretches of 12 sentences, action items are in 6 of 7 stretches of the meeting, and problems in 14 of 24 stretches of the two interviews. One of the kinds with answers is in three quarters of all stretches |
| Do smaller stretches point better? | Yes. With 6 sentences, problems are in 19 of 48 stretches, and aims in 12 of 48 |
| How far does the rule get, once meaning is known? | On the worked example, 18 of the 24 quoted passages stand in a statement that the rule names, and 22 within two statements of one |

And by arithmetic: if one stretch in twenty is wrongly said to hold something, 87 of 100 conversations of forty stretches will seem to. To say with 95 percent certainty that fewer than one in
twenty of the things passed over hold something, 59 of them have to be read, and for one in a hundred, 299. So the check is made over a project or a method, and not for each conversation.

**What follows for the design.** In a conversation of normal length a first pass saves little reading, since most stretches hold something. Its use there is to say what the conversation is and which
analyses are worth running. It saves reading across many conversations, and in very long ones.

The answers cover five kinds of content, and quotable lines, in three conversations, all made up. How well a model answers the questions has not been tried. The meanings behind the last row were written by hand.

## What others found

Read as summaries only.

- Asked to choose several labels from one list, language models [spread their certainty badly and depend on the order](https://arxiv.org/html/2505.17510v2). One question for each label, with the text read
  once for all of them, [works and is affordable](https://arxiv.org/html/2511.03830).
- What a question needs is [sparse and scattered](https://arxiv.org/pdf/2104.05938) through a meeting.
- A conversation consists of [activities, such as telling a story, planning, or advising](https://isl.iar.kit.edu/english/5788.php), which can be told apart by what people do with their words.
- Texts that are several kinds at once are normal, and [telling them from the plain ones is the hard part](https://arxiv.org/html/2406.19892v4).
- Reviews of legal documents, which have used first passes for years, [measure what was passed over by reading a sample of it](https://arxiv.org/pdf/2108.12746).
- [Tools for recorded calls](https://help.recruiterflow.com/en/articles/15705785-how-meeting-type-auto-tagging-works) name one type for each call.

No study was found that classifies one conversation as several kinds, with likelihoods and places.

## Alternatives considered

- **One label for each conversation**, as the tools do: simple, and easy to correct. But it cannot say that a meeting also holds feedback, nor where.
- **One list of labels with shares that add up to one**: one question. But a conversation rich in everything looks unsure of everything.
- **Search for telltale words**: free and instant. But see above.
- **Compare by likeness to examples, with numbers for meaning** (embeddings): cheap, and good at subjects. But whether something was decided or only talked about hardly changes the likeness. And it gives no
  likelihood.
- **Only by rule from meanings and points**: exact where a rule exists. But it needs the closest and dearest reading first, and nine of the sixteen kinds have no rule.
- **No first pass, every analysis on everything**: misses nothing. It is what happens for a single conversation. Over hundreds, most of the cost goes into finding nothing.
- **Tell the analysis where to look**: it might find more there. But it might also find less elsewhere, and then nothing would show what the map misses. It can be tried once there are measurements.

## Consequences

- The questions of the map join those of the trial (DEC-0051), since they are the same sort: closed, many, and about the same words.
- What a conversation is now has two sources, a person and the map. The person's stands (REQ-17.5.1), and the map says when it sees something else (REQ-17.5.2).
- Adding a kind of content to a large project means asking about every stretch of it once. The cost is shown first.
- Marked conversations that are several things at once are needed (REF-MIXED). None of today's five was written for it.
