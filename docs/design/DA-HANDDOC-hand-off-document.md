# DA-HANDDOC Hand-off document

- **Kind:** Message
- **Owner:** EL-INTAKE
- **Relates to:** DA-CONV, DA-ORIG
- **Meaning:** A transcript with all its source knows about it.

## Fields

| Field | Holds | Needed |
| --- | --- | --- |
| Format version | which description it follows | yes |
| Text | the transcript | yes |
| Title, date, kind, participants | context | no |
| Language | of the whole | no |
| Recording | identity and location of the source, and its length | no |
| Passages | start and end in the text; start and end in time; label; confidence in the words and in the label | no |

## DR-HANDDOC-001 Point into the text

The hand-off document shall tie each passage to the text by position, and repeat none of its words.

- **Satisfies:** REQ-01.4.2
- **Rationale:** Two copies of the words could disagree.
- **Verification:** Test
- **Acceptance:** Every passage of a sample cuts the right words from its text.
