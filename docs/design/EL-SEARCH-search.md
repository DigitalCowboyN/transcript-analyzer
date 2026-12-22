# EL-SEARCH Search

- **Level:** Component
- **Parent:** EL-SYN
- **Uses:** IF-LANGS, IF-WORDS
- **Responsibility:** Find passages, and conversations by what they hold, and filter findings across a project.

## DR-SEARCH-001 Find every passage

Search shall return every passage in a project that contains the words asked for, narrowed by speaker, conversation kind, and date.

- **Satisfies:** REQ-06.5.1
- **Acceptance:** For 50 phrases taken from the reference project, each search returns exactly the passages that contain it.

## DR-SEARCH-002 Filter and compare findings

Search shall filter a project's findings by type, speaker, conversation, date, theme, and status, in any combination, and return two groups side by side.

- **Satisfies:** REQ-06.3.3
- **Acceptance:** Each filter, and every pair of them, returns exactly the matching reference findings.

## DR-SEARCH-003 Search corrected and original words

Search shall find a passage by its corrected wording and by its original wording.

- **Satisfies:** REQ-06.5.2
- **Acceptance:** After a wording correction, both forms find the passage.

## DR-SEARCH-004 Find conversations by what they hold

Search shall list the conversations of a project likely to hold the kinds of content asked for, likeliest first, with places, and name apart those nobody has looked at for that kind.

- **Satisfies:** REQ-17.4.1, REQ-17.2.7
- **Acceptance:** Asked for users' experiences, the reference project gives the user interview first and the team meeting after it with its five places.
