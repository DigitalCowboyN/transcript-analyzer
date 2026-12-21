# SC-LANGUAGE Add a language

- **Realizes:** UC-01.5
- **Purpose:** Show that a language arrives as data, without a change to the system.

## Steps

1. EX-OWNER → EL-LANG: installs the plugin on the host (IF-INSTALL)
2. EL-PACKS → EL-LANG: at start, reads it and checks its shape (IF-PLUGIN)
3. EL-PACKS → EL-EN: the same for English, which is always there (IF-BUILTIN)
4. EL-PACKS → EL-OPREC: records it as loaded, and unmeasured until it is scored (IF-OPLOG)
5. EL-ROUTE → EL-PACKS: is the language of these passages supported? (IF-LANGS)
6. EL-ROUTE → EL-ROUTE: marks their findings as unmeasured
7. EX-OWNER → EL-EVAL: scores the language's own reference conversations (IF-EVALCMD)
8. EL-RUNNER → EL-LANG: reads them (IF-PLUGIN)
9. EL-COMPARE → EL-METHOD: puts the scorecard on record, and the mark goes (IF-SCORED)
