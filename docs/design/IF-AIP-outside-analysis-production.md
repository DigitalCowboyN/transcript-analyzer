# IF-AIP Outside analysis, production

- **Kind:** Call
- **Provided by:** EX-AI
- **Used by:** EL-GATE
- **Technology:** The service's published programming interface (DEC-0021, proposed)
- **Responsibility:** Have a language model work on conversation content in production.

## Definition

A request holds instructions, the material to be analyzed, the shape wanted back, and a limit on
length. A reply holds the result in that shape and the amount of use to be paid for. Known
failures: too many requests, unavailable, refused, cut off, credential not accepted.

## DR-AIP-001 Keep its credential out of reach

The production credential shall be readable by the gateway alone.

- **Satisfies:** DR-SYS-006
- **Verification:** Inspection
- **Acceptance:** It is in no source file, log, message, or reply, and no other process can read it.
