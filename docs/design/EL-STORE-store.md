# EL-STORE Store

- **Level:** Software item
- **Parent:** EL-SYS
- **Technology:** PostgreSQL (DEC-0017, proposed)
- **Responsibility:** Hold everything the system knows, durably, and keep projects apart.

## Overview

One database in six parts. What people gave is kept with its history. What the system produced
is kept apart and can be discarded.

## DR-STORE-001 Mark every row with its project

The store shall record on every row of conversation content the project it belongs to, and return rows only for projects named in the request.

- **Satisfies:** DR-SYS-005
- **Rationale:** A second barrier: a mistake in the service then exposes nothing.
- **Verification:** Test
- **Acceptance:** A query issued without naming a project returns no content from any table.

## DR-STORE-002 Make a change and its record together

The store shall commit a change and its log entry together or not at all.

- **Satisfies:** REQ-05.4.1
- **Verification:** Test
- **Acceptance:** Stopping the store at every point of a write leaves both or neither.

## DR-STORE-003 Encrypt what it holds

The store shall keep its data and backups encrypted where they rest.

- **Satisfies:** DR-SYS-005
- **Verification:** Inspection
- **Acceptance:** Disk and backup files are unreadable without the key.
