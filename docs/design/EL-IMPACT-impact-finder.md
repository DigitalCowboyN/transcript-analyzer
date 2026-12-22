# EL-IMPACT Impact finder

- **Level:** Component
- **Parent:** EL-CUR
- **Uses:** IF-LINKED, IF-MAY
- **Responsibility:** Say what rests on a statement, and mark it when the statement changes.

## DR-IMPACT-001 Find everything that rests on it

The impact finder shall list every finding, theme, analysis result, kept answer, and artifact part that rests on a statement, directly or through another.

- **Satisfies:** REQ-05.5.3, REQ-12.4.1
- **Acceptance:** For a statement at the bottom of a chain of four, all four above it are listed, and nothing else is.

## DR-IMPACT-002 Mark for another look

The impact finder shall mark each thing that rests on a changed statement for another look, naming the change, until it is made again or a person confirms it.

- **Satisfies:** REQ-05.5.3, REQ-12.2.3
- **Acceptance:** Changing the reply under a reference decision marks the decision and the minutes that hold it, and leaves every other part unmarked.

## DR-IMPACT-003 Tell only what matters

The impact finder shall mark a thing only when a part of the statement changed that it was made from.

- **Derived:** A mark on everything after every small change would soon be ignored.
- **Acceptance:** Changing whom a statement addresses does not mark a quote made from its words alone.

## DR-IMPACT-004 Count what the asker may not see

The impact finder shall name only those uses the asker may see, and give the number of the others.

- **Satisfies:** REQ-12.4.1
- **Acceptance:** For a statement also used in a project closed to the asker, that use is counted and not named.
