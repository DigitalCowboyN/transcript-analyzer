# IF-RECS Lasting records access

- **Kind:** Data
- **Provided by:** EL-LASTING
- **Used by:** EL-SVC
- **Carries:** DA-ACCT, DA-SPACE, DA-PROJ, DA-CONV, DA-ORIG, DA-PERMIT, DA-LENSDEF, DA-FIX, DA-CHG, DA-REMARK, DA-SHARED
- **Technology:** SQL (DEC-0017, proposed)
- **Responsibility:** Read and write what people gave and changed.

## Definition

Reads name the projects they are for. A write carries the change, who made it, and the version
it was made on; the record and its log entry are stored together. Removal uses a credential of
its own.

## DR-RECS-001 Name the project

Every read and write of lasting records shall name the projects it is for.

- **Satisfies:** DR-STORE-001
- **Verification:** Test
- **Acceptance:** One that names none returns or changes nothing.

## DR-RECS-002 Separate the right to remove

Removal from lasting records shall need a credential that only the remover holds.

- **Satisfies:** DR-STORE-001, DR-SYS-012
- **Verification:** Inspection
- **Acceptance:** The service's everyday credential cannot delete an original or a log entry.
