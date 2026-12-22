# IF-SNAP Consistent copy

- **Kind:** Data
- **Provided by:** EL-LASTING
- **Carries:** DA-GONE, DA-CHG, DA-ORIG
- **Technology:** Files (DEC-0017, proposed)
- **Responsibility:** Give the backup part everything to be kept as it stood at one moment, and take it back.

## Definition

List what is new since a given number: the entries, and the originals and results they name. Load a copy into an empty folder, then
apply the removals recorded since.

## DR-SNAP-001 Copy what the entries name

A copy shall hold every file that its entries name.

- **Satisfies:** DR-STORE-002
- **Rationale:** An entry that names a missing file is a broken record. Files do not change once named, so copying the entries first and the files after is enough.
- **Acceptance:** A copy taken during heavy writing passes every check on links between records.
