# EL-GCHECK Reference checker

- **Level:** Component
- **Parent:** EL-EVAL
- **Uses:** IF-ANSWERS, IF-HITS
- **Technology:** Rattle (DEC-0018)
- **Responsibility:** Check that every reference answer agrees with its conversation.

## DR-GCHECK-001 Find answers that do not fit

The reference checker shall report each answer whose evidence, speaker, or name form is not in its conversation, with the file and the answer.

- **Satisfies:** REQ-08.1.2
- **Acceptance:** Changing one word of one evidence quote is reported as an error in that file.

## DR-GCHECK-002 Report what is not covered

The reference checker shall report the labeling states and finding types that have no answers.

- **Satisfies:** REQ-08.1.1
- **Acceptance:** Removing the only file with a type reports that type.
