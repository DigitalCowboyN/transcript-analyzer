# SC-LINKING Follow a person and a theme across interviews

- **Realizes:** UC-06.1, UC-06.2, UC-06.3, UC-04.2
- **Purpose:** Show what happens across conversations after a new one is analyzed, and where a person decides.

## Steps

1. EL-STEPS → EL-SYN: bring identities and themes up to date (IF-FIND)
2. EL-SYN → EL-COMP: the project's speakers, names, and findings as corrected (IF-CURRENT)
3. EL-IDENT → EL-GATE: are these two the same person, given what each said? (IF-OUTSIDE)
4. EL-IDENT → EL-PRODUCED: store the links it is sure of (IF-RESULTS)
5. EL-IDENT → EL-PRODUCED: two people named Priya may or may not be one; store this as proposed (IF-RESULTS)
6. EL-THEME → EL-GATE: which of these goals say the same thing? (IF-OUTSIDE)
7. EL-THEME → EL-PRODUCED: store the themes (IF-RESULTS)
8. EL-REVIEW → EL-COMP: which matches are proposed? (IF-CURRENT)
9. EX-REV → EL-WDESK: says they are two people (IF-UI)
10. EL-WDESK → EL-API: settles the match (IF-APP)
11. EL-API → EL-REVIEW: settled this way (IF-DOUBT)
12. EL-REVIEW → EL-CORR: record it, so that no later run links them (IF-CHANGE)
