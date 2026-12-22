# EL-SURVEY Surveyor

- **Level:** Component
- **Parent:** EL-PIPE
- **Uses:** IF-CHOOSE, IF-LENSES, IF-METHODS, IF-OUTSIDE
- **Responsibility:** Find out what a conversation is, what it is about, which kinds of content it holds, how likely each is, and where.

## How it works

It makes the map of a conversation (DA-MAP), in three looks. The first two come before anything is read closely. The third asks nothing.

| Look | At | Finds | How |
| --- | --- | --- | --- |
| 1. The whole | the conversation, or the frame and topics of a very long one | what it is, what it was about, what came of it | sentences from a language model, and one yes-or-no question for each conversation kind |
| 2. Place by place | each stretch of about ten statements within one topic | which kinds of content the stretch holds | one yes-or-no question for each kind, all kinds in one request for the stretch |
| 3. By rule | statements once their meaning is known, and points | the kinds that follow from what was done, such as a decision where a point stands decided | the rule in the kind's description (DA-CONTENT). The share is that of the judgments it rests on |

Neighboring stretches that hold the same kind become one place. Then one more question for each kind takes its likeliest places together: does the conversation hold this at all?

Who answers the questions is open, as for all judging (EL-JUDGE, DEC-0051). Why it is done this way, and what was measured, is in DEC-0053.

## DR-SURVEY-001 Say what kind of conversation it is

The surveyor shall give each conversation, and each part of it that is of another kind, a share for every conversation kind, each asked for by itself.

- **Satisfies:** REQ-17.1.1, REQ-17.1.3
- **Acceptance:** The five reference conversations each have the highest share for their known kind, and a conversation joined from an interview and a planning meeting is given as both, each with its part.

## DR-SURVEY-002 Say what it was about

The surveyor shall state in at most three sentences what a conversation was about, what it was for, and what came of it, and take in what was understood of its statements once that is known.

- **Satisfies:** REQ-17.1.2
- **Acceptance:** From these sentences alone, a person who knows none of the reference conversations matches all five to their transcripts.

## DR-SURVEY-003 Name no nearest kind

The surveyor shall give a conversation as none of the known kinds when no kind reaches the threshold of its method version, with a description of a few words.

- **Satisfies:** REQ-17.1.4
- **Acceptance:** With "focus group" taken off the list, the focus group is given as none of them and described as several customers talking about a product with a moderator.

## DR-SURVEY-004 Ask about each kind of content by itself

The surveyor shall ask of each stretch, for each kind of content, whether it holds that kind, and let no answer lower another.

- **Satisfies:** REQ-17.2.1
- **Rationale:** Where several kinds are chosen from one list, their shares add up to one and compete, and depend on the order of the list.
- **Acceptance:** On the reference meeting, decisions, promises, and a user's experience are all above the threshold, and the shares are the same with the list of kinds turned around.

## DR-SURVEY-005 Name places

The surveyor shall give for each kind of content the runs of statements likely to hold it, each with its share, and let one statement stand in places of several kinds.

- **Satisfies:** REQ-17.2.2
- **Acceptance:** On the reference meeting, each statement that a reference answer quotes stands within two statements of a place of its kind.

## DR-SURVEY-006 Judge the whole anew

The surveyor shall have the share for the whole conversation judged from its likeliest places, and never work it out from the shares of the places.

- **Satisfies:** REQ-17.2.1, REQ-17.2.5
- **Rationale:** Mistakes add up. If one stretch in twenty is wrongly said to hold a decision, then of conversations with forty stretches that hold none, 87 in a hundred have at least one such stretch.
- **Acceptance:** On two hundred made-up conversations of forty stretches that hold no decision, with one stretch in twenty marked wrongly, the share of conversations said to hold one stays below the target (OQ-4).

## DR-SURVEY-007 Tell retold from first hand

The surveyor shall mark each place as somebody's own or as retold, with whose it is where the conversation says.

- **Satisfies:** REQ-17.2.4
- **Acceptance:** On the reference meeting, the places with the user's experience are marked as retold by Maya Chen.

## DR-SURVEY-008 Show what it was told by

The surveyor shall name for each kind above the threshold up to three statements that show it best.

- **Satisfies:** REQ-17.2.6
- **Acceptance:** On the reference meeting, a person who reads only these statements agrees with each kind named.

## DR-SURVEY-009 Take what follows by rule

The surveyor shall replace the shares and places of a kind that has a rule by what the rule gives, as soon as the statements concerned are understood or corrected.

- **Satisfies:** REQ-17.5.3
- **Rationale:** What was judged at a glance gives way to what was judged closely, and it costs nothing.
- **Acceptance:** After the only reply that settled a proposal is corrected to mere listening, its place is no longer one of decisions, no request goes out, and the history shows both.

## DR-SURVEY-010 Ask only what is new

The surveyor shall, when a kind is added or changed, ask only about that kind, and mark it as not looked for in every conversation it has not reached yet.

- **Satisfies:** REQ-17.5.4, REQ-17.2.7
- **Acceptance:** Adding a kind to a project of ten conversations sends one set of questions for each and changes no other share; stopped after four, six say that it was not looked for.

## DR-SURVEY-011 Suggest where a line may be needed

The surveyor shall name the runs of statements that hold a kind of content that often needs closing, each with its share, the kind, and the statements that show it.

- **Satisfies:** REQ-18.3.5
- **Acceptance:** In the board meeting example, s9 to s18 are named, for talk about a person who is not present and for pay, and s1 to s8 are not.

## DR-SURVEY-012 Look again at what is open

The surveyor shall name to the custodian an opened statement whose share for such a kind has come to stand above the threshold.

- **Satisfies:** REQ-18.3.8
- **Acceptance:** After a correction that makes "the lead" a person, that statement is named once.
