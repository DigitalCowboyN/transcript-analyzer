# EL-WOWN Owner console

- **Level:** Component
- **Parent:** EL-WEB
- **Responsibility:** Give the owner services, cost, methods, retention, and removal in one place.

## DR-WOWN-001 Show where content goes

The owner console shall list each outside service with what it has processed, what it keeps, and its approval, which the owner can withdraw.

- **Satisfies:** REQ-09.2.2, REQ-09.2.1
- **Verification:** Test
- **Acceptance:** Withdrawing approval stops the next request to that service.

## DR-WOWN-002 Show and limit cost

The owner console shall show cost by conversation, lens, and project, and take the spending limit.

- **Satisfies:** REQ-10.4.1, REQ-10.4.3
- **Verification:** Test
- **Acceptance:** The figures equal the cost keeper's, and a new limit applies to the next run.

## DR-WOWN-003 Show methods and their scores

The owner console shall show each method's scores, correction rates, and standing, and let the owner put a scored one into use.

- **Satisfies:** REQ-08.3.1, REQ-08.2.2
- **Verification:** Test
- **Acceptance:** An unscored method offers no way to use it.

## DR-WOWN-004 Confirm a removal

The owner console shall say what a removal will take before it starts, and show the confirmation after.

- **Satisfies:** REQ-09.3.3
- **Verification:** Demonstration
- **Acceptance:** Removing a reference conversation shows both.
