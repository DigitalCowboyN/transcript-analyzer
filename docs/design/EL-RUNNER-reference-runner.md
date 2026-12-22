# EL-RUNNER Reference runner

- **Level:** Component
- **Parent:** EL-EVAL
- **Uses:** IF-ANSWERS, IF-REFRUN, IF-SOUND
- **Responsibility:** Have the analysis service analyze the reference set, and collect its predictions.

## DR-RUNNER-001 Run the whole set unattended

The reference runner shall submit every reference conversation, wait for the results, score them, and end with an exit status, asking nothing.

- **Satisfies:** DR-EVAL-002
- **Acceptance:** A run started by the code host ends with a scorecard and a status.

## DR-RUNNER-002 Record the access used

The reference runner shall record in each scorecard the method version and whether testing or production access was used.

- **Satisfies:** REQ-08.4.2
- **Acceptance:** Scorecards of two runs that differ only in access name each.

## DR-RUNNER-003 Repeat runs

The reference runner shall run a method a chosen number of times with nothing reused between runs.

- **Satisfies:** REQ-08.1.7
- **Acceptance:** Five runs make five sets of fresh requests.

## How length is measured

1. **Longer and longer.** Reference conversations with known answers are set inside others of the
   same kind, to make 10, 25, 50, 100, and 200 thousand tokens, about one hour to two days of
   talk. Each answer appears early, midway, and late. Each length is read whole.
2. **Whole against parts.** The same conversations are read again in parts. Where the whole reading
   still holds up, the parts have to find the same.
3. **Natural long ones.** Both ways are run on the long conversations of the reference set, whose
   parts belong together in ways that a made-up mixture does not.

## DR-RUNNER-004 Find where a method falls off

The reference runner shall run a method on conversations of five or more lengths, with the same answers at different places in each.

- **Satisfies:** REQ-08.1.8
- **Acceptance:** With a stand-in that ignores everything after a set length, the reading length found is that length.

## DR-RUNNER-005 Compare whole and divided reading

The reference runner shall run each long reference conversation both whole and in parts, and report what each found that the other did not.

- **Satisfies:** REQ-08.1.8
- **Rationale:** It shows what dividing costs, and it is the test the joiner has to pass before parts are used at all.
- **Acceptance:** With a joiner made to drop reversals, the report lists each one.

## DR-RUNNER-006 Compare two forms

The reference runner shall have the same tasks done with two forms of what assistants are given, everything else being equal, and report the results and the cost of each.

- **Satisfies:** REQ-15.3.1
- **Acceptance:** The bare words, the words with their context as one text, and records asked for by meaning are compared on finding, answering, and preparing a meeting, by one method.

## DR-RUNNER-007 Put the same questions to every judge

The reference runner shall put every question about the marked statements to each way of judging named, three times or more, with the same material, and hand over all answers with their time and cost.

- **Satisfies:** REQ-16.5.1
- **Acceptance:** For two ways of judging, the answers cover the same questions, and leaving one question out of one of them is reported.
