# VER-INSTALL One build, run anywhere

- **Verifies:** DR-PROD-001, DR-DBHOST-001, DR-INSTALL-001, DR-SVC-003, DR-DEVNODE-001
- **Method:** Test
- **Level:** System test
- **Relies on:** REF-ANSWERS, REF-REPLIES, ND-PROD, ND-TESTENV, ND-DEVNODE
- **Purpose:** Show that where it runs changes its settings and nothing else.

## Procedure

Install the same build in production, in unattended testing, and on a machine with no network. Make each setting wrong in turn. Scan the production host from outside and connect to the database from elsewhere.

## Pass when

All three run the reference conversation, each wrong setting is named at start, one port is open and refuses unencrypted requests, and the database answers only the application host.
