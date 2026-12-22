# ND-STORERT Store process

- **Kind:** Runtime
- **Parent:** ND-HOST
- **Hosts:** EL-STORE
- **Technology:** Rust (DEC-0041, proposed)
- **Responsibility:** Run the store, apart from the processes of the service.

## DR-STORERT-001 Keep the files from everyone else

The store process shall run under an account of its own, which alone can open the files.

- **Satisfies:** DR-SYS-005
- **Acceptance:** Under the service's account, no file of the store can be opened, changed, or listed.

## DR-STORERT-002 Listen to this host alone

The store process shall take requests only from its own host, from a caller that shows the service's credential.

- **Satisfies:** DR-SYS-005, DR-STORE-001
- **Acceptance:** A connection from another machine, or without the credential, is refused.

## DR-STORERT-003 Keep the files apart from the host

The files shall be on a disk that can be attached to another host.

- **Satisfies:** DR-SYS-010
- **Acceptance:** With the host switched off for good, another takes over its disk, and nothing confirmed is missing.
