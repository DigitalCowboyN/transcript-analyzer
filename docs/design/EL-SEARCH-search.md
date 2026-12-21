# EL-SEARCH Search

- **Level:** Component
- **Parent:** EL-SYN
- **Responsibility:** Find passages and filter findings across a project.

## DR-SEARCH-001 Find every passage

Search shall return every passage in a project that contains the words asked for, narrowed by speaker, conversation kind, and date.

- **Satisfies:** REQ-06.5.1
- **Verification:** Test
- **Acceptance:** For 50 phrases taken from the reference project, each search returns exactly the passages that contain it.

## DR-SEARCH-002 Filter and compare findings

Search shall filter a project's findings by type, speaker, conversation, date, theme, and status, in any combination, and return two groups side by side.

- **Satisfies:** REQ-06.3.3
- **Verification:** Test
- **Acceptance:** Each filter, and every pair of them, returns exactly the matching reference findings.

## DR-SEARCH-003 Search corrected and original words

Search shall find a passage by its corrected wording and by its original wording.

- **Derived:** A person may remember either.
- **Verification:** Test
- **Acceptance:** After a wording correction, both forms find the passage.
