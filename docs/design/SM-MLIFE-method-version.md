# SM-MLIFE Method version

- **Of:** EL-METHOD
- **Purpose:** Show the only ways a method version gets into use.

## Transitions

- [*] → Draft: something that decides findings is changed
- Draft → Scored: a scorecard on the current reference set is recorded
- Draft → Flagged: its scorecard has a score worse than the current method's by more than the tolerance
- Scored → In use: the owner puts it into use
- Flagged → In use: the owner accepts the worse score, with a reason
- Scored → Out of date: the reference set changes
- Out of date → Scored: it is scored again
- In use → Retired: another version takes its place
- Retired → Scored: it is scored again

## DR-MLIFE-001 Keep the method in use when the reference set changes

A change to the reference set shall leave the method in use where it is, marked as due for scoring, for a set time.

- **Derived:** Stopping all analysis whenever one reference answer is corrected would discourage correcting them.
- **Verification:** Test
- **Acceptance:** After an answer changes, analysis goes on, and the owner sees that the method is due for scoring.
