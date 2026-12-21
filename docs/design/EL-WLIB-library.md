# EL-WLIB Library

- **Level:** Component
- **Parent:** EL-WEB
- **Responsibility:** Show spaces, projects, and conversations, take in new ones, and show how their analysis is going.

## DR-WLIB-001 Add a conversation in one place

The library shall let a person add a transcript by file or paste, and see and change its title, date, participants, and kind before analysis starts.

- **Satisfies:** REQ-01.2.1, REQ-01.2.3
- **Verification:** Demonstration
- **Acceptance:** Each reference conversation is added, and what was read from its heading is shown for confirmation.

## DR-WLIB-002 Explain a refusal in place

The library shall show why a submission was refused, and keep what the person had entered.

- **Satisfies:** REQ-01.1.4
- **Verification:** Test
- **Acceptance:** After an unreadable file is refused, the reason shows and the typed title is still there.

## DR-WLIB-003 Show stage and progress

The library shall show for each conversation its stage, its progress, and, if it stopped, the reason with what can be done.

- **Satisfies:** REQ-10.1.1, REQ-10.2.1
- **Verification:** Test
- **Acceptance:** A run stopped on purpose shows step and reason beside its conversation.
