# EL-GCHECK Reference checker

- **Level:** Component
- **Parent:** EL-EVAL
- **Technology:** Python
- **Responsibility:** Check that every reference answer agrees with its conversation.

## DR-GCHECK-001 Find answers that do not fit

The reference checker shall report each answer whose evidence, speaker, or name form is not in its conversation, with the file and the answer.

- **Satisfies:** REQ-08.1.2
- **Verification:** Test
- **Acceptance:** Changing one word of one evidence quote is reported as an error in that file.

## DR-GCHECK-002 Report what is not covered

The reference checker shall report the labeling states and finding types that have no answers.

- **Satisfies:** REQ-08.1.1
- **Verification:** Test
- **Acceptance:** Removing the only file with a type reports that type.
