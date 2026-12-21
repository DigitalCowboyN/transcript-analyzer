# EL-SIGNIN Sign-in keeper

- **Level:** Component
- **Parent:** EL-ACCESS
- **Technology:** OpenID Connect (DEC-0024, proposed)
- **Responsibility:** Turn a sign-in or a program's credential into a known person or program.

## DR-SIGNIN-001 Leave passwords to the identity provider

The sign-in keeper shall accept people only through the identity provider and store no password.

- **Satisfies:** DR-ACCESS-001
- **Verification:** Inspection
- **Acceptance:** No password field exists in any request or table.

## DR-SIGNIN-002 Give each program its own credential

The sign-in keeper shall issue each connected program a credential limited to named projects and actions, which a project's manager can withdraw.

- **Satisfies:** DR-SYS-005, REQ-01.4.4
- **Verification:** Test
- **Acceptance:** A credential allowed only to submit cannot read, and stops working once withdrawn.

## DR-SIGNIN-003 End sessions

The sign-in keeper shall end a session after a set idle time, and at once when the person is removed.

- **Satisfies:** DR-ACCESS-001
- **Verification:** Test
- **Acceptance:** Both cases refuse the next request.
