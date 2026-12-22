# VER-RIGHTS Only allowed people, on every request

- **Verifies:** DR-ACCESS-001, DR-PERMS-001, DR-PERMS-002, DR-PERMS-003, DR-PERMS-004, DR-MAY-001, DR-SIGNIN-002, DR-SIGNIN-003, DR-LOOKS-001, DR-SYS-005
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show that no request reaches content without a right to it.

## Procedure

Make every published request with no credential, one for another project, one withdrawn a moment before, and each right in turn. Add an action with no rule. Run a scripted session and read the access record.

## Pass when

Every such request gets nothing, a withdrawal counts at the next request, a personal space is closed to its team and lead, and the record lists exactly what was viewed and exported, with the conversations, statements, and form.
