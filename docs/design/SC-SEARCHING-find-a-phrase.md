# SC-SEARCHING Find a phrase

- **Realizes:** UC-06.5
- **Purpose:** Show how word search reaches corrected and original wording.

## Steps

1. EX-RES → EL-WASK: searches for a phrase, in interviews since June (IF-UI)
2. EL-WASK → EL-API: the same (IF-APP)
3. EL-API → EL-PERMS: which projects may they view? (IF-MAY)
4. EL-API → EL-SEARCH: find this (IF-FIND)
5. EL-SEARCH → EL-OPENED: passages with these words, in these projects (IF-WORDS)
6. EL-SEARCH → EL-COMP: their speakers and wording as corrected (IF-CURRENT)
7. EL-API → EL-WASK: the passages (IF-APP)
8. EL-WASK → EL-WREAD: open at the first (IF-OPENAT)
