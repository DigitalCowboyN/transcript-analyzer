# EL-EVAL Evaluation tool

- **Level:** Software item
- **Parent:** EL-SYS
- **Uses:** IF-PLUGIN
- **Technology:** Rattle (DEC-0018)
- **Responsibility:** Say how good a method is, in numbers, without knowing how it works.

## Overview

Its reference check and scorer exist in Python, in `evals/extraction/`, until they are written again in Rattle. The runner, the comparison, and
promotion do not yet.

## DR-EVAL-001 Know nothing of the methods it scores

The evaluation tool shall score a method only from the predictions it writes, and share no code with the analysis service.

- **Satisfies:** REQ-08.2.1
- **Rationale:** A tool that shares code with what it measures shares its mistakes.
- **Acceptance:** The tool imports nothing from the service and scores a hand-written prediction file.

## DR-EVAL-002 Work without a person

The evaluation tool shall run the reference set, score it, and finish with a scorecard and an exit status, asking nothing.

- **Satisfies:** REQ-08.4.1
- **Acceptance:** A run started by a schedule, with no terminal attached, ends with a scorecard.
