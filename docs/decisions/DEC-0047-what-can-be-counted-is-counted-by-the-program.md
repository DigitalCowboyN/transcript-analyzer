# DEC-0047 What can be counted is counted by the program

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-STUDY, EL-WIDE, EL-COUNT, EL-THEME follow parts

## Context

"Five of eight participants" is worth something only if it is five. Models make mistakes in counting over long texts, and give another number the next time.

## Decision

The model says what a statement means and which findings say the same. The program does the rest from the graph: how many people, how often, in which month, whose share, in
which order. No number a model wrote is shown as a count.

## Alternatives considered

- **Have the model count**: one step less, and it can weigh things that are hard to define. But nobody can check it without counting again.
- **Have the model write a small program that counts**: can count anything. But that program runs on people's words and has to be trusted.

## Consequences

- Every count leads to what was counted.
- A new way of counting is added to the program. Eight cover the list: how many people, conversations, statements, or words; share; order; by time; and by group.
