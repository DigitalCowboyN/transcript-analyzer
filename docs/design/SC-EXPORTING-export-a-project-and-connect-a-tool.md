# SC-EXPORTING Export a project, and connect a tool

- **Realizes:** UC-07.1, UC-07.2
- **Purpose:** Show the two ways findings leave for other programs.

## Steps

1. EX-RES → EL-WSHARE: chooses reviewed decisions and asks for an export (IF-UI)
2. EL-WSHARE → EL-API: export this choice (IF-APP)
3. EL-API → EL-EXPORT: make it (IF-DELIVER)
4. EL-EXPORT → EL-USES: may these conversations be exported? (IF-USECHK)
5. EL-EXPORT → EL-COMP: the analysis at this moment (IF-CURRENT)
6. EL-EXPORT → EL-LOOKS: exported (IF-LOOKED)
7. EL-EXPORT → EX-RES: pages to read and a data file (IF-BUNDLE)
8. EL-LASTING → EL-FOLLOW: the entry of a later correction (IF-RECS)
9. EL-FOLLOW → EL-NOTICE: who has to hear of this? (IF-FEED)
10. EL-NOTICE → EX-TOOL: findings of this conversation changed (IF-HOOK)
11. EX-TOOL → EL-API: what changed since last time? (IF-TOOLS)
