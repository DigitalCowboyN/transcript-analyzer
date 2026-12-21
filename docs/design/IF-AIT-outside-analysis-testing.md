# IF-AIT Outside analysis, testing

- **Kind:** Call
- **Provided by:** EX-AI
- **Used by:** EL-GATE
- **Technology:** The service's own tool run headless under a licence (DEC-0021, proposed)
- **Responsibility:** Have the same service work on test content under separate access.

## Definition

Takes the same request and returns the same reply as in production. Use may be reported as an
amount rather than a price.

## DR-AIT-001 Carry only test content

The testing access shall carry only conversations of the reference set's public part.

- **Satisfies:** REQ-08.4.2, REQ-09.5.2
- **Rationale:** Terms on keeping content may differ from production (OQ-6).
- **Verification:** Test
- **Acceptance:** Under testing access, a request with any other conversation is refused.
