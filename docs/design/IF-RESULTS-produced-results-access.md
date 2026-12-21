# IF-RESULTS Produced results access

- **Kind:** Data
- **Provided by:** EL-PRODUCED
- **Used by:** EL-SVC
- **Carries:** DA-TRN, DA-SPKR, DA-SEG, DA-FINDING, DA-EVID, DA-WHO, DA-THEMES
- **Technology:** SQL (DEC-0017, proposed)
- **Responsibility:** Store and look up results by recipe key.

## Definition

Look up a key; store a step's results under a key; mark a result set as the one in use; read the
set in use at a time; discard a set.

## DR-RESULTS-001 Never overwrite a result

Produced results shall be written once under each key, and never changed after.

- **Satisfies:** REQ-10.5.2
- **Verification:** Test
- **Acceptance:** A second write under the same key leaves the first in place.
