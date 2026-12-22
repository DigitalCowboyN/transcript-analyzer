# IF-RESULTS Produced results access

- **Kind:** Data
- **Provided by:** EL-PRODUCED
- **Carries:** DA-TRN, DA-SPKR, DA-SEG, DA-FINDING, DA-EVID, DA-WHO, DA-THEMES, DA-STMT, DA-CTX, DA-POINT, DA-JUDG
- **Technology:** Local socket, JSON (DEC-0041, proposed)
- **Responsibility:** Store and look up results by recipe key.

## Definition

Look up a key; store a step's results under a key; read a set; discard a set. Which set is in use, and since when, is an entry in the
conversation's log.

## DR-RESULTS-001 Never overwrite a result

Produced results shall be written once under each key, and never changed after.

- **Satisfies:** REQ-10.5.2
- **Acceptance:** A second write under the same key leaves the first in place.
