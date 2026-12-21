# IF-BUNDLE Export bundle

- **Kind:** Data
- **Provided by:** EL-EXPORT
- **Used by:** EX-RES, EX-STAKE, EX-TOOL
- **Carries:** DA-EXPDOC
- **Technology:** Markdown, JSON (DEC-0025, proposed)
- **Responsibility:** Carry findings, or a whole project, as files.

## Definition

| File | Holds |
| --- | --- |
| Cover page | project, date of the analysis, what was included, and the description version |
| One page for each conversation | its turns and its findings with evidence |
| Themes page | themes with counts and members |
| Data file | all of the above for programs |
| Lasting records (full export only) | originals, context, own lenses, corrections |

## DR-BUNDLE-001 Fix the order

The export bundle shall list everything in an order set by its content, never by when it was stored.

- **Satisfies:** REQ-07.1.3
- **Verification:** Test
- **Acceptance:** A project imported from an export gives the same bundle again.
