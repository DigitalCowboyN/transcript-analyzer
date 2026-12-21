# IF-SNAP Consistent copy

- **Kind:** Data
- **Provided by:** EL-STORE
- **Used by:** EL-BACKUP
- **Carries:** DA-GONE
- **Technology:** SQL (DEC-0017, proposed)
- **Responsibility:** Give the backup part everything to be kept as it stood at one moment, and take it back.

## Definition

Read lasting records, operating records, and seen result sets as of one moment; follow changes
after it; load a copy into an empty store, then apply the removals recorded since.

## DR-SNAP-001 Copy one moment

A copy shall hold every part of the store as it stood at one moment.

- **Satisfies:** DR-STORE-002
- **Rationale:** A correction without its log entry, or a finding without its run, is a broken record.
- **Verification:** Test
- **Acceptance:** A copy taken during heavy writing passes every check on links between records.
