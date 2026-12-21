# EL-IDENT Identity linker

- **Level:** Component
- **Parent:** EL-SYN
- **Responsibility:** Recognize the same person, organization, or product across a project's conversations.

## How it works

The same full name in the same role, or an alias a person recorded, is linked by rule. The rest go out in
one request: every person, or every name, in the project with a line of context each. It returns
proposed groups with reasons, which a reviewer sees beside the match.

## DR-IDENT-001 Link a person's appearances

The identity linker shall link appearances of one person across a project's conversations where name and context agree.

- **Satisfies:** REQ-06.1.1
- **Verification:** Test
- **Acceptance:** Maya Chen, Jordan Alvarez, and Priya Nandan are each linked across their two conversations.

## DR-IDENT-002 Propose what is uncertain

The identity linker shall mark a match below the linking threshold as proposed, and leave the appearances apart until a person confirms it.

- **Satisfies:** REQ-06.1.2
- **Verification:** Test
- **Acceptance:** Priya Nandan and Priya Nair stay apart unless a person links them.

## DR-IDENT-003 Stay within the project

The identity linker shall compare people and things only within one project, unless a person links two themselves.

- **Satisfies:** REQ-06.1.3
- **Verification:** Test
- **Acceptance:** The same name in two projects gives two identities.

## DR-IDENT-004 Keep to people's decisions

The identity linker shall keep to every merge, split, and alias a person made in everything it links afterward.

- **Satisfies:** REQ-06.1.4
- **Verification:** Test
- **Acceptance:** After each, a conversation added afterward uses the result, and after it is undone, no longer.

## DR-IDENT-005 Give each thing one name

The identity linker shall group the forms of an organization or product across a project under one canonical name.

- **Satisfies:** REQ-06.2.1
- **Verification:** Test
- **Acceptance:** On the reference project, name grouping scores no wrong split or merge for forms that differ only in case.
