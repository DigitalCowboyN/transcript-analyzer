# EL-COST Cost keeper

- **Level:** Component
- **Parent:** EL-REACH
- **Responsibility:** Know what analysis costs, before and after, and stop at the limit.

## DR-COST-001 Report cost at three levels

The cost keeper shall report the cost of analysis by conversation, lens, and project, from the use each request reports.

- **Satisfies:** REQ-10.4.1
- **Acceptance:** After the reference run, the three levels add up to the total of all requests.

## DR-COST-002 Estimate first

The cost keeper shall estimate a run's cost before it starts, from the length of what the first pass leaves to be read, the lenses, and past runs, with the first pass itself.

- **Satisfies:** REQ-10.4.2
- **Acceptance:** On the reference set, estimates are within the target share of actual cost (OQ-4).

## DR-COST-003 Stop at the limit

The cost keeper shall refuse to start new analysis once the owner's spending limit is reached, counting estimates of work in progress.

- **Satisfies:** REQ-10.4.3
- **Acceptance:** With a limit below the reference set's cost, analysis stops at the limit and says why.
