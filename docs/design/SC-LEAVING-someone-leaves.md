# SC-LEAVING Someone leaves

- **Realizes:** UC-11.4
- **Purpose:** Show what leaving a team, and leaving altogether, take away.

## Steps

1. EX-LEAD → EL-WTEAM: removes a member (IF-UI)
2. EL-WTEAM → EL-API: the same (IF-APP)
3. EL-API → EL-TEAMS: end this membership (IF-GROUPS)
4. EL-TEAMS → EL-LASTING: drop every reference to the team's material from their projects (IF-RECS)
5. EL-LASTING → EL-FOLLOW: the entry that ended their access (IF-RECS)
6. EL-FOLLOW → EL-API: for whoever has the team's pages open (IF-FEED)
7. EL-API → EL-WLIVE: closes the team's pages they have open (IF-LIVE)
8. EX-OWNER → EL-WOWN: closes the person's account, handing one project to a colleague (IF-UI)
9. EL-WOWN → EL-API: the same (IF-APP)
10. EL-API → EL-REMOVE: close this account, with one project handed over (IF-WIPE)
11. EL-REMOVE → EL-TEAMS: hand that project over, and close the space (IF-GROUPS)
12. EL-REMOVE → EL-LASTING: remove the rest of the space (IF-RECS)
13. EL-LASTING → EL-FOLLOW: the entry that says it is done (IF-RECS)

## Left undecided

What becomes of the corrections and notes a leaver made for themselves on team material (OQ-8). As
designed they go with the reference, since they rest on the team's words.
