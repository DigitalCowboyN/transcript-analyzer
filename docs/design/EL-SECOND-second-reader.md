# EL-SECOND Second reader

- **Level:** Component
- **Parent:** EL-PIPE
- **Responsibility:** Judge whether the words quoted support the finding they stand under.

## How it works

One request for each lens holds all candidates whose quotes were found, each with the turns around
its quotes, and nothing of how it was reached. When that is longer than the reading length, it is
several requests: each finding is judged by itself, so dividing them loses nothing. It returns for each: supported, partly supported, or not,
and for the last two, what is missing.

## DR-SECOND-001 Judge apart from the finding

The second reader shall have each finding judged against its quotes in a request separate from the one that found it.

- **Satisfies:** REQ-04.1.4
- **Rationale:** A real quote can stand under a wrong conclusion, and whoever drew it is the worst judge of that.
- **Verification:** Test
- **Acceptance:** Of findings given another finding's quotes on purpose, the share judged supported stays below the target (OQ-4).

## DR-SECOND-002 Hold back what is not supported

The second reader shall mark a finding judged not supported as held, which keeps it out of the analysis and in the review queue until a person accepts it.

- **Satisfies:** DR-SYS-003
- **Verification:** Test
- **Acceptance:** A finding with a mismatched quote does not appear among findings, and is in the queue with the reason.
