# VER-INSTALL One build, run anywhere

- **Verifies:** DR-PROD-001, DR-STORERT-001, DR-STORERT-002, DR-STORERT-003, DR-INSTALL-001, DR-SVC-003, DR-DEVNODE-001
- **Method:** Test
- **Level:** System test
- **Relies on:** REF-ANSWERS, REF-REPLIES, ND-PROD, ND-TESTENV, ND-DEVNODE
- **Purpose:** Show that where it runs changes its settings and nothing else.

## Procedure

Install the same build in production, in unattended testing, and on a machine with no network. Make each setting wrong in turn. Scan the production host from outside. Reach for the store from another machine, without its credential, and through its files under the service's account. Give its disk to a second host.

## Pass when

All three run the reference conversation, each wrong setting is named at start, one port is open and refuses unencrypted requests, the store and its files answer nobody but the service, and the second host goes on with everything the first had confirmed.
