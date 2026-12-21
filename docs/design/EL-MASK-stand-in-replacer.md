# EL-MASK Stand-in replacer

- **Level:** Component
- **Parent:** EL-DELIV
- **Responsibility:** Replace names and identifying details with neutral stand-ins in what is shared.

## How it works

It starts from the project's identities, which list each participant's names and aliases, and
asks the outside service for other identifying details in the content to be shared. The person
sharing sees the proposed replacements first, and can add to them.

## DR-MASK-001 Replace what identifies

The stand-in replacer shall replace every known form of a participant's name, and each identifying detail confirmed, in findings and evidence.

- **Satisfies:** REQ-09.4.1
- **Verification:** Test
- **Acceptance:** No participant's name, in any recorded form, appears in a shared export of any reference conversation.

## DR-MASK-002 Use one stand-in for each person

The stand-in replacer shall use the same stand-in for a participant throughout one export or shared reading, and a different one for each participant.

- **Satisfies:** REQ-09.4.2
- **Verification:** Test
- **Acceptance:** In a shared export of the reference project, participants and stand-ins pair one to one.

## DR-MASK-003 Show replacements before sharing

The stand-in replacer shall show the person sharing every replacement, and wait for their confirmation.

- **Derived:** No method finds every identifying detail, so the person who knows the participants looks last.
- **Verification:** Demonstration
- **Acceptance:** Nothing is shared until the list is confirmed, and a detail added to the list is replaced everywhere.
