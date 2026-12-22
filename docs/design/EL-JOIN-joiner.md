# EL-JOIN Joiner

- **Level:** Component
- **Parent:** EL-PIPE
- **Responsibility:** Make one set of findings from what the readers of the parts returned, and say how far it can be trusted.

## How it works

The readers never see each other's work. The joiner is the one place where everything meets, in this
order:

| Step | By | What happens |
| --- | --- | --- |
| 1. Count | rule | every turn was read by the part that owns it, or the run stops |
| 2. Place | rule | every quote is looked up in the original, so all candidates stand on one line of time, whatever part they came from |
| 3. Overlap | rule | two candidates of one type that rest on the same words become one, with the fuller fields |
| 4. Link | one reading | all candidates in order, with their quotes and open references, are read in one request, which says which are the same thing said again, which complete one another, and which reverse an earlier one |
| 5. Look back | one reading for each | a reference that step 4 could not settle is read again, with the turns it seems to point to |
| 6. Compare | rule | in the margins, which two readers saw, what both found is compared with what only one did |

Step 4 fits because findings are a small fraction of the conversation. Nothing is thrown away: a
candidate that joins another leaves its evidence with it.

The second reader and the confidence scorer then work as for any conversation. A finding joined from
several places is judged against all its quotes.

## DR-JOIN-001 Account for every turn

The joiner shall stop a run in which any turn was not read by the part that owns it, and name the turns.

- **Satisfies:** REQ-03.6.1
- **Verification:** Test
- **Acceptance:** With one part's reply left out, the run stops and names that part's turns.

## DR-JOIN-002 Join what rests on the same words

The joiner shall make one finding of candidates of one type whose evidence overlaps in the original.

- **Satisfies:** REQ-03.6.2
- **Verification:** Test
- **Acceptance:** No two findings of one type on the long reference conversations rest on the same words.

## DR-JOIN-003 Link what was said apart

The joiner shall link findings from different parts that repeat, complete, or reverse one another, and give the one that results the evidence of all.

- **Satisfies:** REQ-03.6.2
- **Verification:** Test
- **Acceptance:** On the long reference conversations, each planted reversal, late owner, and restated decision gives one finding in its final form.

## DR-JOIN-004 Lose nothing in joining

The joiner shall keep, for each candidate a part returned, which finding it became.

- **Satisfies:** REQ-03.6.1
- **Verification:** Test
- **Acceptance:** Every candidate of a run is a finding, is named by the finding it joined, or is held with a reason.

## DR-JOIN-005 Report how well readers agreed

The joiner shall report with each run the share of margin findings that both readers found, and mark the run as in doubt when it is below the set share.

- **Satisfies:** REQ-03.6.3
- **Rationale:** It is a warning and not a score. Readers of one kind tend to miss the same things, so agreement makes a reader look better than it is.
- **Verification:** Test
- **Acceptance:** With one reader made to return half its findings, the run is marked.
