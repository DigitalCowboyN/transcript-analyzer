# SC-TEAMUSE Use a team's interview in one's own project

- **Realizes:** UC-01.3, UC-11.1, UC-11.3
- **Purpose:** Show how a personal layer sits on team material, and how something from it goes back.

## Steps

1. EX-MEMBER → EL-WEB: includes a team conversation in their own project (IF-UI)
2. EL-WEB → EL-API: the same (IF-APP)
3. EL-API → EL-TEAMS: give it to the project, under the opening it has to the team (IF-GROUPS)
4. EX-MEMBER → EL-WFIX: corrects a finding there (IF-UI)
5. EL-WFIX → EL-API: sends it, for the personal layer (IF-APP)
6. EL-API → EL-CORR: correct this in the personal layer (IF-CHANGE)
7. EL-API → EL-COMP: the conversation, with the team's corrections and theirs on top (IF-CURRENT)
8. EX-MEMBER → EL-WFIX: offers the correction to the team (IF-UI)
9. EL-WFIX → EL-API: the same (IF-APP)
10. EL-API → EL-CORR: offer it (IF-CHANGE)
11. EL-REVIEW → EL-CORR: what has been offered? asked when the lead opens the desk (IF-CHANGE)
12. EX-LEAD → EL-WDESK: accepts it (IF-UI)
13. EL-WDESK → EL-API: settled (IF-APP)
14. EL-API → EL-REVIEW: accepted (IF-DOUBT)
15. EL-REVIEW → EL-CORR: apply it for the team (IF-CHANGE)
