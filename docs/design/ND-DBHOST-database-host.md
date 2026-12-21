# ND-DBHOST Database host

- **Kind:** Node
- **Parent:** ND-PROD
- **Hosts:** EL-STORE
- **Technology:** PostgreSQL (DEC-0017, proposed)
- **Responsibility:** Run the store, apart from the application host.

## DR-DBHOST-001 Talk only to the application host

The database host shall accept connections from the application host alone.

- **Satisfies:** DR-STORE-001
- **Verification:** Test
- **Acceptance:** A connection from anywhere else is refused.
