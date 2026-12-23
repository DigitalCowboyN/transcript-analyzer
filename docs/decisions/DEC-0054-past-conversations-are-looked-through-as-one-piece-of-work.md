# DEC-0054 Past conversations are looked through as one piece of work

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decisions we'll accept", 2026-12-23), who had asked for it: "I want this to be smooth and have the option to scan all or a subset of past transcripts for that content"
- **Applies to:** trace down from UC-13.5; DA-SWEEP

## Context

More analyses will be added (DEC-0046), and each time there are conversations that arrived before. So far the design started a run for each of them and left it at that. Nobody could choose a part, nor
tell afterward which conversations an analysis had looked at. And that changes what every number means.

## Decision

- **One record for the whole** (DA-SWEEP): the choice, the list it came to, what was left out, and what became of each conversation. Each conversation on the list is a run of its own.
- **The list is fixed at the start.** What arrives later is covered by the same analysis going forward, if that was asked for. Both begin at the same entry of the project's log, so nothing falls between them
  and nothing is done twice.
- **What is known about a conversation is used as it stands.** Its speakers, meanings, points, and map were worked out when it arrived. Only what the new analysis asks for is new. If an earlier step is missing, it is
  made up for and is part of the estimate.
- **All means all.** A new analysis has no measurements yet, so nothing is passed over (DEC-0053). A person may choose only the likely conversations. The others then count as not looked through.
- **Where an analysis has looked is worked out** from the logs and the results, and not kept as a list of its own.
- **A few first.** Whoever starts one is offered a few conversations to judge before the rest. Nobody is forced to.
- **No surprises.** Additions to artifacts wait as one proposal, one message says that it is done, and one step takes it all back.

## What it costs

By arithmetic, not measured. An hour of talk is about 13,500 tokens as words (DEC-0020). In the worked example the enriched copy is 6.4 times as large as its words, so about 86,000 with everything written out. For two hundred such conversations, at 4 and 20 dollars
per million tokens read and written, and half of that by the slow route (DR-GATE-009):

| Read for each conversation | Written | Two hundred, at once | By the slow route |
| --- | --- | --- | --- |
| the words alone | 1,500 tokens | $17 | $8 |
| everything written out | 3,000 tokens | $81 | $40 |

Without a second reading, and without what a model spends on thinking. So money hardly stands in the way of "all". Attention does: at five results each, two hundred conversations bring a thousand results. Hence the few first.

## Alternatives considered

- **A run for each conversation and nothing above them**, as before: less to build. But it cannot be chosen, stopped, widened, or taken back as one, and sends two hundred messages.
- **Always everything**: no choice to make. But it costs the most where the description is least tried, and two teams' old projects may not matter at all.
- **Only when someone opens a conversation or asks**: pays for nothing that nobody reads. But there would never be a count over all, and each first reader waits.
- **Leave it to a question to the project** (UC-06.4): there already, and right for asking once. But its answers are not kept as findings, and cannot be corrected, counted, or followed over time.
- **Bring everything up to each new version by itself**: always one version. But people would see findings change that they had read and used, and pay for it unasked.

## Consequences

- An analysis can stand at different versions in different conversations. Counts over several say so.
- A project's numbers now depend on where somebody looked, and the screens have to say it each time.
- What would change this: if judging a whole project became so cheap and sure that every analysis could always cover everything.
