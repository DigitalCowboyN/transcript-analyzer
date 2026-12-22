# VER-SEARCH Search finds every passage, fast, and no one else's

- **Verifies:** DR-SEARCH-001, DR-SEARCH-002, DR-SEARCH-003, DR-INDEX-001, DR-INDEX-002, DR-SYN-001
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-SCALE
- **Purpose:** Show search complete, current, and kept inside a project, at the size the system is for.

## Procedure

Search for known phrases in the reference project and the large one, before and after a correction and a removal, as a member of one project, of two teams, and of none. Try every pair of filters.

## Pass when

Exactly the passages and findings that match come back, in the words as said and as corrected, 95 of 100 within a tenth of a second at three million turns, and nothing from a project the person may not read.
