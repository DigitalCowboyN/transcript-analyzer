# EL-INDEX Word index

- **Level:** Component
- **Parent:** EL-STORE
- **Responsibility:** Find passages by their words.

## DR-INDEX-001 Follow the text

The word index shall change in the same transaction as the wording it covers.

- **Satisfies:** REQ-06.5.1
- **Verification:** Test
- **Acceptance:** A search right after a wording correction, or a removal, reflects it.

## DR-INDEX-002 Keep to the project inside the search

The word index shall apply the rule on whose projects may be read inside the search itself, so that a search reads only passages that contain the words.

- **Satisfies:** REQ-10.1.4, DR-STORE-001
- **Rationale:** The database will not use a word index under its own row rule, because the search could then leak what it skipped. In a trial that made each search read all three million turns (DEC-0017).
- **Verification:** Test
- **Acceptance:** With three million turns, 95 of 100 searches of a project finish within a tenth of a second, and a search of a project the person may not read returns nothing.
