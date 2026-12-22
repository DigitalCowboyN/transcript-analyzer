# SC-CLASH Two people change the same finding at once

- **Realizes:** UC-07.3
- **Purpose:** Show that neither change is lost.

## Steps

1. EX-REV → EL-WFIX: changes a finding's text (IF-UI)
2. EX-MEMBER → EL-WFIX: rejects the same finding, before seeing that change (IF-UI)
3. EL-WFIX → EL-API: sends the first change, made on version 4 (IF-APP)
4. EL-WFIX → EL-API: sends the second change, also made on version 4 (IF-APP)
5. EL-API → EL-CORR: passes both on (IF-CHANGE)
6. EL-CORR → EL-LASTING: adds the first; the second comes back, since its version is no longer the last, and is added as conflicting with the first (IF-RECS)
7. EL-LASTING → EL-FOLLOW: both entries (IF-RECS)
8. EL-FOLLOW → EL-API: for whoever has the project open (IF-FEED)
9. EL-API → EL-WLIVE: shows the conflict to both (IF-LIVE)
10. EX-REV → EL-WDESK: chooses one, with both in view (IF-UI)
11. EL-WDESK → EL-API: settles the conflict (IF-APP)
12. EL-API → EL-REVIEW: settled this way (IF-DOUBT)
13. EL-REVIEW → EL-CORR: make it so (IF-CHANGE)
