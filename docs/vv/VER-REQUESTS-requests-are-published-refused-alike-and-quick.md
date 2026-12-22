# VER-REQUESTS Requests are published, refused alike, and quick

- **Verifies:** DR-API-001, DR-API-002, DR-API-003, DR-API-004, DR-API-005, DR-APP-001, DR-APP-002, DR-APP-003, DR-APP-004, DR-TOOLS-001, DR-TOOLS-002, DR-LIVE-001, DR-LIVE-002
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show the interface that people and tools build on being what it says it is.

## Procedure

Run the test suite against the published description, with requests of the version before, without credentials, about things the caller may not see, and with a change made on an old version. Break a live connection for three changes and for very many, and withdraw access while one is open.

## Pass when

Every reply conforms to the version it names, every refusal has the same three parts and does not reveal what exists, long work returns at once, exactly the missed changes arrive, and an open connection ends with the access.
