# EL-PERMS Permission check

- **Level:** Component
- **Parent:** EL-ACCESS
- **Uses:** IF-WHOSE, IF-GROUPS
- **Responsibility:** Say whether a person or program may do one thing to one item, and how much of it they may see.

## DR-PERMS-001 Know three rights

The permission check shall grant viewing, correcting, and managing separately, for each member of a team or project.

- **Satisfies:** REQ-11.4.2
- **Acceptance:** A viewer cannot change a finding, and a corrector cannot change membership.

## DR-PERMS-002 Keep personal spaces private

The permission check shall refuse everyone but its owner anything in a personal space that has not been shared.

- **Satisfies:** REQ-11.1.2
- **Acceptance:** Another member of the same team, and its lead, get nothing from it.

## DR-PERMS-003 Honor project sharing

The permission check shall grant a colleague access to a project while its owner shares it with them, and no longer.

- **Satisfies:** REQ-07.3.1
- **Acceptance:** Access appears on sharing and is gone at the first request after withdrawal.

## DR-PERMS-004 Refuse by default

The permission check shall refuse any action no rule allows.

- **Satisfies:** REQ-09.1.1
- **Acceptance:** An action added without a rule is refused to everyone.

## DR-PERMS-005 Know the wider view

The permission check shall let someone look across the company only while the owner has named them, and only at the teams and kinds of conversation named.

- **Satisfies:** REQ-14.2.1, REQ-14.2.2
- **Acceptance:** A team lead without the right gets answers from their own teams alone, and one with it loses it at the first request after it is withdrawn.

## DR-PERMS-006 Tell patterns from words

The permission check shall refuse words, names, and titles to someone who may see only patterns of a team.

- **Satisfies:** REQ-14.2.2
- **Acceptance:** Such a person gets a theme with its counts, and is refused each statement behind it.

## DR-PERMS-007 Work out a sight

The permission check shall say for a person, program, or project which statements of each conversation may be seen, in which form, and as of when, from the openings in force at that moment.

- **Satisfies:** REQ-18.2.2, REQ-18.2.3, REQ-18.3.1
- **Acceptance:** For a generated set of openings, every sight equals one worked out by hand.

## DR-PERMS-008 Give a project one sight

The permission check shall give the same sight to everyone who asks within a project, and take no notice there of what else they may see.

- **Satisfies:** REQ-18.5.3
- **Acceptance:** A board member and a tester get equal replies to twenty questions asked in the product project.

## DR-PERMS-009 Go by the least open source

The permission check shall count whatever was made from several statements as no more open than the least open of them, unless it is released.

- **Satisfies:** REQ-18.1.3, REQ-18.4.1
- **Acceptance:** A finding that rests on s7 and s18 of the board meeting example is closed to the product project, and one that rests on s7 and s20 is open.

## DR-PERMS-010 Give whoever runs it no sight

The permission check shall give the owner no sight of a conversation without an opening, and otherwise only its custodian, size, dates, and cost.

- **Satisfies:** REQ-18.1.6
- **Acceptance:** The owner's requests for ten closed conversations return those four and no title.
