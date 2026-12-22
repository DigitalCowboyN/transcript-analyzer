# VER-EXPORT Exports are complete and repeatable

- **Verifies:** DR-EXPORT-001, DR-EXPORT-002, DR-EXPORT-003, DR-EXPORT-004, DR-EXPORT-005, DR-EXPORT-006, DR-BUNDLE-001, DR-PROV-001, DR-DELIV-001
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show that what leaves can be read, checked, and brought back.

## Procedure

Export the reference project whole, twice, limited to reviewed decisions, and after one correction. Import the whole one into an empty space and export it again. Try with a conversation not cleared for use outside.

## Pass when

Every finding leaves with its evidence and origin, unchanged work gives equal bytes, one correction differs in one place, the imported project gives the same bundle, and the uncleared conversation is named, with no file written.
