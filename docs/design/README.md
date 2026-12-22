# Design

The chosen solution. What goes into design, how it breaks down, and the format of each kind of record
come from the `context-records` tool: `context-records formats design`. How records and code link into
one graph is in `context-records formats links`.

Status: the first full design is written, from the System down to the units that need records. Of all
of it, only the scorer and the reference checker exist as code, and that code says so with marks. The owner has
accepted the [decisions](../decisions/INDEX.md) it rests on, except DEC-0053 to DEC-0059, which are new. The last five are about [custody](EL-CUSTODY-custody-keeper.md). Accepted
means chosen, and not that it can no longer change: nothing is built on it yet.

**Start here:**

1. [EL-SYS](EL-SYS-transcript-analyzer.md), the whole system, and its
   [context](VW-CONTEXT-the-system-and-what-lies-around-it.md): who and what it deals with.
2. The [five software items](VW-ITEMS-the-five-software-items.md) it is made of, then the
   [layers of the analysis service](VW-INSVC-inside-the-analysis-service.md).
3. Three scenarios that show the parts working together:
   [a new conversation and its first findings](SC-ADDING-add-a-conversation-and-read-its-first-findings.md),
   [one lens applied to one conversation](SC-ONELENS-apply-one-lens-to-one-conversation.md), and
   [a correction that survives a new analysis](SC-FIXING-correct-a-finding-then-analyze-again.md).
4. The heart: [what an "okay" means](SC-OKAY-work-out-what-an-okay-means.md), [where a point
   stands](SM-COURSE-point-standing.md), and [how an assistant asks](SC-STANDS-an-assistant-asks-where-something-stands.md).
   Who or what does the judging is [open, and the next step](../decisions/DEC-0051-how-meaning-is-judged-is-settled-by-a-trial.md).
5. The first look: [what a conversation is and holds](EL-SURVEY-surveyor.md), as in [finding out what an unknown one holds](SC-HOLDS-find-out-what-an-unknown-conversation-holds.md)
   and [an analysis that begins with a first pass](SC-FIRST-an-analysis-begins-with-a-first-pass.md). The [review](reviews/2026-12-22-what-a-conversation-is-about.md) has the figures.
6. [Adding an analysis and running it over the past](SC-PAST-look-through-past-conversations.md), with a [chart](reviews/2026-12-22-adding-an-analysis.md#the-chart) of every step.
7. Four more for what came with the owner's answers of 2026-12-22:
   [changing what a reply was taken for](SC-RETHINK-change-what-a-reply-was-taken-for.md),
   [one meeting that feeds three artifacts](SC-THREE-one-meeting-feeds-minutes-feedback-and-decisions.md),
   [a question to the whole company](SC-COMPANY-ask-what-the-whole-company-has-heard.md), and
   [an assistant at work](SC-HELPER-an-assistant-prepares-a-meeting.md). What a conversation looks like once it
   is enriched is shown in [an example](../../data/examples/one-meeting/README.md).
7. The [review of the first full design](reviews/2026-12-21-first-full-design.md): what it does
   differently from the previous project, why, and what is still open.
8. The [index](INDEX.md) of every record, with the design requirements still to review.
