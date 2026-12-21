# SC-SHARING Share findings with a stakeholder, without names

- **Realizes:** UC-07.4, UC-09.4, UC-09.5
- **Purpose:** Show the checks between a finding and an outside reader.

## Steps

1. EX-RES → EL-WSHARE: chooses findings and asks for stand-ins (IF-UI)
2. EL-WSHARE → EL-API: prepares the shared reading (IF-APP)
3. EL-API → EL-SHARE: prepare these for sharing (IF-DELIVER)
4. EL-SHARE → EL-USES: do the participants allow sharing outside the team? (IF-USECHK)
5. EL-SHARE → EL-COMP: the chosen findings as corrected (IF-CURRENT)
6. EL-SHARE → EL-MASK: propose replacements (IF-NAMEOFF)
7. EL-MASK → EL-COMP: every name and alias of these participants (IF-CURRENT)
8. EL-MASK → EL-GATE: what else here identifies someone? (IF-OUTSIDE)
9. EL-API → EL-WSHARE: here is every replacement; confirm or add (IF-APP)
10. EX-RES → EL-WSHARE: adds one, and confirms (IF-UI)
11. EL-WSHARE → EL-API: confirmed (IF-APP)
12. EL-API → EL-SHARE: open it to this reader (IF-DELIVER)
13. EL-SHARE → EL-LASTING: store the shared reading (IF-RECS)
14. EX-STAKE → EL-WSHARE: opens the link (IF-READ)
15. EL-WSHARE → EL-API: reads the shared findings (IF-APP)
16. EL-API → EL-LOOKS: read as shared (IF-LOOKED)
