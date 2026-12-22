# VER-DOUBT Doubt is measured and shown

- **Verifies:** DR-SECOND-001, DR-SECOND-002, DR-CONF-001, DR-CONF-002, DR-CONF-003
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS, REF-FAULTS
- **Purpose:** Show that a finding's confidence means something.

## Procedure

Give the second reader findings paired on purpose with another finding's quotes. Compare each band of confidence with the reference answers, and ask for a finding type with no record.

## Pass when

Wrong pairs are held back up to the target (OQ-4) and wait in the queue with a reason, each higher band is right more often than the one below, and the new type is marked as unproven.
