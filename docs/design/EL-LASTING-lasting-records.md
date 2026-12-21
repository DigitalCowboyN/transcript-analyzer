# EL-LASTING Lasting records

- **Level:** Component
- **Parent:** EL-STORE
- **Responsibility:** Hold what people gave and changed, with its history.

## DR-LASTING-001 Never lose an accepted record

The lasting records part shall confirm a write only when it would survive a crash.

- **Satisfies:** DR-SYS-010
- **Verification:** Test
- **Acceptance:** Cutting power right after a confirmation loses nothing confirmed.

## DR-LASTING-002 Only add to the log

The lasting records part shall refuse any change or deletion of a log entry, except by the remover.

- **Satisfies:** REQ-05.4.1
- **Verification:** Test
- **Acceptance:** An attempt with the service's everyday credentials is refused.

## DR-LASTING-003 Refuse a changed original

The lasting records part shall refuse any change to a stored original, except the blanking of a removed participant's words.

- **Satisfies:** REQ-01.1.2
- **Verification:** Test
- **Acceptance:** An update with the service's everyday credentials is refused.
