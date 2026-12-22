# EL-STUDY Analysis runner

- **Level:** Component
- **Parent:** EL-SYN
- **Uses:** IF-FIND, IF-LENSES, IF-PROOF
- **Responsibility:** Carry out any analysis that looks at more than one conversation, as its description says.

## How it works

It takes a description from the library (DEC-0046), gathers what the analysis looks at and builds on, has the model read what has to be read and the counter count the
rest, checks every quote, and returns results in the shape of findings. What goes into one request is chosen as for a question (DEC-0032): all of it while it fits, and otherwise
overviews first.

## DR-STUDY-001 Follow the description

The analysis runner shall carry out an analysis from its description alone, whichever level it looks at.

- **Satisfies:** REQ-13.4.1
- **Acceptance:** Five descriptions, one for each level, written after the runner was built, give results on the reference sets.

## DR-STUDY-002 Build on other results

The analysis runner shall take the results of the analyses a description builds on as people have corrected them, and record which ones it used.

- **Satisfies:** REQ-13.4.2
- **Acceptance:** After an action item is corrected, the analysis of promises that used it is marked, and run again gives a changed result; one that did not use it is left alone.

## DR-STUDY-003 Prove like a lens

The analysis runner shall return results with the same evidence, provenance, and confidence as findings of one conversation.

- **Satisfies:** REQ-13.4.4
- **Acceptance:** A result of an analysis added by description is traced, corrected, undone, and shown as unmeasured, like any finding.

## DR-STUDY-004 Say what it rests on

The analysis runner shall say with each result how many conversations and people it rests on, and how many it looked at.

- **Satisfies:** REQ-13.3.4, REQ-13.3.2
- **Acceptance:** For an assumption about which the reference project says nothing, the answer is that there is too little to tell, with both numbers.
