# ND-PROD Production

- **Kind:** Environment
- **Technology:** Containers (DEC-0027, proposed)
- **Responsibility:** Serve the teams that use the system.

## DR-PROD-001 One door

Production shall accept connections from outside only at the front door, encrypted.

- **Satisfies:** REQ-09.1.1
- **Verification:** Test
- **Acceptance:** A scan from outside finds one open port, which refuses unencrypted requests.

## DR-PROD-002 Start again by itself

Production shall return to service after a restart of any of its machines with no person's help.

- **Satisfies:** REQ-10.2.2
- **Verification:** Test
- **Acceptance:** Each machine is restarted during a reference run, and the run finishes.
