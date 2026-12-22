# Design

The chosen solution. What goes into design, how it breaks down, and the format of each kind of record
come from the `context-records` tool: `context-records formats design`. How records and code link into
one graph is in `context-records formats links`.

Status: the first full design is written, from the System down to the units that need records. Of all
of it, only the scorer and the reference checker exist as code, and that code says so with marks. Most
of the [decisions](../decisions/INDEX.md) the design rests on are Proposed, so any of it can still
change.

**Start here:**

1. [EL-SYS](EL-SYS-transcript-analyzer.md), the whole system, and its
   [context](VW-CONTEXT-the-system-and-what-lies-around-it.md): who and what it deals with.
2. The [five software items](VW-ITEMS-the-five-software-items.md) it is made of, then the
   [layers of the analysis service](VW-INSVC-inside-the-analysis-service.md).
3. Three scenarios that show the parts working together:
   [a new conversation and its first findings](SC-ADDING-add-a-conversation-and-read-its-first-findings.md),
   [one lens applied to one conversation](SC-ONELENS-apply-one-lens-to-one-conversation.md), and
   [a correction that survives a new analysis](SC-FIXING-correct-a-finding-then-analyze-again.md).
4. The [review of the first full design](reviews/2026-12-21-first-full-design.md): what it does
   differently from the previous project, why, and what is still open.
5. The [index](INDEX.md) of every record, with the design requirements still to review.
