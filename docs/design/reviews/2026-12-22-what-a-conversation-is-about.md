# What a conversation is about

How the first pass came about, and what it rests on. Written on 2026-12-22. Where this note and a record disagree, the record holds.

## What the owner asked for

> You should add another capability that deals with discovering what the interview is about. Classifying it by kinds and likelihood of different kinds of content being present and where (somehow, this needs analysis). This can be used when an analysis spins up as a first pass. This means it should take multiple kinds and likelihoods in addition to some overall classification of the transcript itself.

## Three questions that sound like one

| Question | Answer looks like | Why it is a question of its own |
| --- | --- | --- |
| What is this conversation? | a meeting 0.99, and an interview from s210 on 0.81 | it can be two things, and people want one line to know it by |
| What does it hold, and how likely? | decisions 0.97, a user's experience 0.94, an argument 0.2 | each kind can be there or not, whatever the others are |
| Where? | s8 to s13, s19, s30, s43 to s44, retold by Maya Chen | kinds are scattered, and overlap |

A fourth is easily mixed up with the second: **how much** there is. One sure promise in an hour of small talk is very likely and very little. The map keeps the two apart (DR-MAP-001).

## Ways to find out

Six were weighed ([DEC-0053](../../decisions/DEC-0053-a-conversation-is-mapped-before-it-is-analyzed-kind-by-kind.md) has the reasons and the figures):

| Way | Several kinds | Likelihood | Where | Finds what is not said in so many words | Cost |
| --- | --- | --- | --- | --- | --- |
| Telltale words | yes | no | yes | no: 12 of 56 | none |
| One label for the whole | no | yes | no | yes | one question |
| One list, shares that add up to one | badly | bent by the others | no | yes | one question |
| Likeness to examples | yes | no | yes | hardly | little |
| **One question for each kind and stretch** | yes | yes, once checked | yes | yes | some hundred short questions, read once for each stretch |
| **By rule from what each statement means** | yes | that of the judgments beneath | to the statement | yes | none, once meaning is known |

The last two are used together: the first of them looks ahead, and the second takes over once the close reading is done.

## What a first pass is good for

The figures gave a different answer than expected. Within a conversation of normal length there is little to skip: in the three samples with answers, seven to nine of ten stretches hold something. What a first pass
is good for:

- **To say what something is** before anyone has read it, and to list conversations by what they hold.
- **To choose analyses**: which of the 36 are worth running on this one.
- **To choose conversations**: which of two hundred to read for one new question.
- **To choose parts** of very long ones.
- **To give the close reading its setting**, as a person skims before reading (DR-MEANING-015).

## What could go wrong

| Danger | What the design does |
| --- | --- |
| It says "hardly", and there was something | nothing is passed over for a kind that was not measured; what is passed over is named; a sample of it is read (DR-STEPS-012 to DR-STEPS-014) |
| Many small mistakes make "somewhere in here" always true | the whole is judged from its likeliest places, and not added up (DR-SURVEY-006) |
| An analysis finds what it was told to find | it is not told (DR-EXT-001, DEC-0053) |
| A retold story passes for a first-hand one | every place says whose it is (DR-SURVEY-007) |
| 0.8 does not mean eight in ten | shares are checked for each kind, and until then said to be unchecked (REQ-17.2.5, DR-SCORER-007) |
| "Not found" and "not looked for" look alike | the map tells them apart (DR-SURVEY-010) |

## What this does not show

- No model has answered these questions yet, and the studies behind DEC-0053 were read as summaries. The [example](../../../data/examples/one-meeting/about.json) was made from hand-made records, and its shares for what no rule gives are made up.
- Three conversations with answers for five kinds of content, all written for testing. Real ones ramble more, so more of them may be passed over than measured here, or less.
- The list of kinds is a first one.

## Next

These questions go into [the trial](2026-12-22-what-people-mean.md#the-trial). Who marks which kinds of content a conversation holds can do it while marking its statements (REF-MIXED).
