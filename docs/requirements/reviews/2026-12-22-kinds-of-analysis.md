# Kinds of analysis

**Asked for by the owner on 2026-12-22**, so that the needs are known early enough to shape the architecture. The list was drawn up from what the previous project
did, from the usual [ways of analyzing interviews](https://www.bristol.ac.uk/media-library/sites/primaryhealthcare/documents/hera/Qualitative%20data%20analysis%20session.pdf), from what
[products for sales calls](https://blog.hubspot.com/sales/best-conversation-intelligence-software) advertise, and from asking what each reader of a conversation would want next.
It says what is wanted and not how. **What is new** has no requirement before today. The owner has read the list and calls it good "for a start", with
a good spread (2026-12-22).

## Within one conversation

| # | What one gets | Looks at | Needs to know of each statement | Requirement |
| --- | --- | --- | --- | --- |
| 1 | What each statement does, and what it responds to | a statement and what came before | | REQ-16.1.2, REQ-16.1.3, new |
| 2 | Who is addressed, and what "that" stands for | the same | | REQ-16.1.4, REQ-16.1.5, new |
| 3 | Topics, in order | the whole | about what | REQ-02.3.1 |
| 4 | Decisions | the whole | decides, accepts, objects | REQ-03.1.1 |
| 5 | Action items, with owner and date | the whole | asks, promises, accepts | REQ-03.1.2 |
| 6 | Objectives, and how firm they are | the whole | commits, softens | REQ-03.1.4 |
| 7 | Goals, problems, requests | one speaker | relays, or speaks for oneself | REQ-03.2.1 to REQ-03.2.3 |
| 8 | Quotable lines | one statement | | REQ-03.2.4 |
| 9 | Claims, as fact or opinion | one statement | | REQ-03.4.1, REQ-03.4.2 |
| 10 | Names mentioned | one statement | what its words stand for | REQ-03.3.1 |
| 11 | Who agreed, objected, or said nothing | a proposal and all replies | what it responds to | REQ-13.1.1, new |
| 12 | Reasons for and against | the same | supports, objects | REQ-13.1.2, new |
| 13 | Questions left open, contradictions | the whole | asks, answers | REQ-13.1.3, new |
| 14 | How strongly something was felt | one statement | | REQ-13.1.4, new |
| 15 | How each person took part | the whole | who, to whom | REQ-13.1.5, new |
| 16 | How the interview was led | the interviewer's statements, and the plan | asks | REQ-13.1.6, new |
| 17 | What a conversation is and holds, and where | the whole, then each stretch | relays, decides | CAP-17, new. First written as one requirement, REQ-12.1.1 |

## Across a project

| # | What one gets | Looks at | Builds on | Requirement |
| --- | --- | --- | --- | --- |
| 18 | The same person, the same thing | all names | 10 | REQ-06.1.1, REQ-06.2.1 |
| 19 | Themes, and how widespread they are | all findings of a type | 7 | REQ-06.3.1, REQ-06.3.2 |
| 20 | An answer to a question | whatever it needs | | REQ-06.4.1 |
| 21 | Groups compared | findings by group | 7, 19 | REQ-13.3.1, new |
| 22 | One profile from several people | the same | 7, 19 | REQ-13.3.2, new |
| 23 | Needs in order of weight | themes | 14, 19 | REQ-13.3.3, new |
| 24 | What speaks for and against an assumption | whatever it needs | 9, 12 | REQ-13.3.4, new |
| 25 | An experience, step by step | one or more people | 7, 14 | REQ-13.3.5, new |
| 26 | What further conversations still add | findings in order of arrival | 19 | REQ-13.3.6, new |

## Over time

| # | What one gets | Looks at | Builds on | Requirement |
| --- | --- | --- | --- | --- |
| 27 | What became of a promise | later conversations | 5 | REQ-13.2.1, new |
| 28 | The course of a decision | the same | 4, 12 | REQ-13.2.2, new |
| 29 | What is rising and fading | themes by month | 19 | REQ-13.2.3, new |
| 30 | A change of mind | one person, or a group | 9, 18 | REQ-13.2.4, new |

## Across the company

| # | What one gets | Looks at | Builds on | Requirement |
| --- | --- | --- | --- | --- |
| 31 | An answer from every team | overviews, then statements | all | REQ-14.1.1, new |
| 32 | Themes that teams share | overviews | 19, 29 | REQ-14.1.3, new |
| 33 | What another team already knows | overviews | 19 | REQ-14.1.4, new |
| 34 | Everything about one customer or product | overviews | 18 | REQ-14.1.5, new |
| 35 | Decisions that conflict | overviews | 4, 28 | REQ-14.1.6, new |
| 36 | A standing body of feedback, decisions, or commitments | conversations as they arrive | 4, 5, 7, 17 | REQ-12.3.1, new |

## What the list asks of the architecture

1. **Everything rests on the statement.** Twelve of the 17 analyses of one conversation need to know what a statement does, to whom, or what it responds to, and most of the others build on
   those twelve. So that is worked out once, for
   every conversation, and kept, instead of by each analysis for itself (UC-16.1). Numbers 4 to 6, 11 to 13, 27, 28, 35, and 36 ask where something stands, so that is
   worked out once and kept as well (UC-16.2).
2. **Analyses build on one another**, up to four deep: a statement, an action item, what became of it, whether a team keeps its promises. What
   builds on what has to be known, so that a correction travels up and only what it touches is made again (REQ-13.4.2, REQ-05.5.3).
3. **They differ in what they look at, and hardly in anything else.** One way to describe and run them seems to cover all 36 (REQ-13.4.1).
4. **Two kinds of work are in them.** What a statement means has to be read. How many, how often, and in which order has to be counted.
5. **Time matters in at least six** (26 to 30, and 36). What was said when, and what was known when, both have to be kept.
6. **Results last.** Whatever follows something over time or gathers it from many places is worth little if it is made once. It has to be kept, and to grow (CAP-12).
7. **Every one of them can begin with number 17.** It says which conversations and places are worth a closer look, and which of the others would find something (UC-17.3).
8. **The company is another size**, not a bigger project. It needs something between a project and all projects to look at first (CAP-14).

## Left out

| Kind | Why |
| --- | --- |
| Tone of voice, pauses, laughter | They are in the recording. The audio project could hand them over |
| Rating a person's performance | It uses what people said against them, and nobody asked for it |
| Guessing at health, honesty, or character | Words do not show it, and it harms people |
| Forecasts, such as whether a customer will leave | They need data beyond conversations. An analysis can supply its part |
