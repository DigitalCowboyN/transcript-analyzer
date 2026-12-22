# EL-ANCHOR Re-anchorer

- **Level:** Unit
- **Parent:** EL-CORR
- **Responsibility:** Match corrections to newly produced findings.

## Rules

- A correction matches a new finding of the same type whose evidence overlaps the correction's
  place by at least half, counting from either one.
- Of several such findings, the one with the greatest overlap is taken, and a tie matches none.
- Corrections to a statement's context follow its number, and after a new division the statement that holds most of its words.
- Corrections to structure apply by position alone, since positions in the original never move.
- A rejection matches the same way, so a rejected finding stays rejected.

## DR-ANCHOR-001 Match by what was said

The re-anchorer shall match each correction to the new finding that rests on the same words, whatever method produced it.

- **Satisfies:** REQ-05.3.1
- **Acceptance:** Corrections made on one method's findings all apply to another method's findings that rest on the same reference evidence.

## DR-ANCHOR-002 Hand over what does not fit

The re-anchorer shall return each correction it cannot match, or can match equally to two findings, with the reason.

- **Satisfies:** REQ-05.3.3
- **Acceptance:** With the corrected finding removed from a run's results, its correction comes back unmatched; with two equal candidates, it comes back as unclear.
