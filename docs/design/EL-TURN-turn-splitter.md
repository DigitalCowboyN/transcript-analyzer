# EL-TURN Turn splitter

- **Level:** Unit
- **Parent:** EL-STRUCT
- **Responsibility:** Cut a transcript into turns that together cover all of it.

## Rules

- Labeled text: a turn starts at each label that begins a line. The label belongs to the turn's
  record, not its words.
- Unlabeled text: a turn starts at each place the speaker resolver gives. It gives them as the first
  words of each turn, which are looked up in the text as a quote is.
- Turns, times, and labels given by a transcriber are used as they are, unless the intake
  reported them as contradicting.

## DR-TURN-001 Cover the text exactly

The turn splitter shall return turns that are in order, do not overlap, and leave out no spoken word.

- **Satisfies:** DR-STRUCT-001, REQ-02.2.1
- **Verification:** Test
- **Acceptance:** For each reference conversation, the turns joined in order reproduce every word; generated texts of random labels and line breaks do too.

## DR-TURN-002 Give exact positions

The turn splitter shall give each turn the start and end of its own words in the original.

- **Satisfies:** REQ-02.2.1
- **Verification:** Test
- **Acceptance:** The original cut at each turn's positions equals the turn's words.
