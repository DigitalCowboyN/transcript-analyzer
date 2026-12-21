# EL-PERMS Permission check

- **Level:** Component
- **Parent:** EL-ACCESS
- **Responsibility:** Say whether a person or program may do one thing to one item.

## DR-PERMS-001 Know three rights

The permission check shall grant viewing, correcting, and managing separately, for each member of a team or project.

- **Satisfies:** REQ-11.4.2
- **Verification:** Test
- **Acceptance:** A viewer cannot change a finding, and a corrector cannot change membership.

## DR-PERMS-002 Keep personal spaces private

The permission check shall refuse everyone but its owner anything in a personal space that has not been shared.

- **Satisfies:** REQ-11.1.2
- **Verification:** Test
- **Acceptance:** Another member of the same team, and its lead, get nothing from it.

## DR-PERMS-003 Honor project sharing

The permission check shall grant a colleague access to a project while its owner shares it with them, and no longer.

- **Satisfies:** REQ-07.3.1
- **Verification:** Test
- **Acceptance:** Access appears on sharing and is gone at the first request after withdrawal.

## DR-PERMS-004 Refuse by default

The permission check shall refuse any action no rule allows.

- **Satisfies:** REQ-09.1.1
- **Verification:** Test
- **Acceptance:** An action added without a rule is refused to everyone.
