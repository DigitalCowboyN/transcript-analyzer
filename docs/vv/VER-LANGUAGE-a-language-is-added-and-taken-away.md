# VER-LANGUAGE A language is added and taken away

- **Verifies:** DR-ROUTE-001, DR-ROUTE-002, DR-ROUTE-003, DR-PACKS-001, DR-PLUGIN-002, DR-PLUGIN-003, DR-LANG-001, DR-LANG-002, DR-LANG-003, DR-LCONV-001, DR-LGUIDE-001, DR-LREF-001, DR-EN-001, DR-EN-002, DR-LANGQ-001, DR-SVC-004, DR-SYS-013
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-PACK
- **Purpose:** Show that a new language needs a pack and nothing else, and that a bad pack harms nothing.

## Procedure

Run the reference set with no pack installed, then with English moved into a pack. Add the trial pack, analyze its conversations and a mixed one, and take it out. Start with each incomplete pack, and with one that has a program added.

## Pass when

English gives the same results either way, every quote stays in the language spoken, only the passages in a known language give findings, unmeasured ones are marked, each bad pack is refused with the part named while the service still starts, and nothing else changed.
