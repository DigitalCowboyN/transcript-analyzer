# EL-WLIB Library

- **Level:** Component
- **Parent:** EL-WEB
- **Uses:** IF-ONSCREEN, IF-OPENAT
- **Responsibility:** Show spaces, projects, and conversations, take in new ones, and show how their analysis is going.

## DR-WLIB-001 Add a conversation in one place

The library shall let a person add a transcript by file or paste, and see and change its title, date, participants, and kind before analysis starts.

- **Satisfies:** REQ-01.2.1, REQ-01.2.3
- **Acceptance:** Each reference conversation is added, and what was read from its heading is shown for confirmation.

## DR-WLIB-002 Explain a refusal in place

The library shall show why a submission was refused, and keep what the person had entered.

- **Satisfies:** REQ-01.1.4
- **Acceptance:** After an unreadable file is refused, the reason shows and the typed title is still there.

## DR-WLIB-003 Show stage and progress

The library shall show for each conversation its stage, its progress, and, if it stopped, the reason with what can be done.

- **Satisfies:** REQ-10.1.1, REQ-10.2.1
- **Acceptance:** A run stopped on purpose shows step and reason beside its conversation.

## DR-WLIB-004 Show what each conversation is and holds

The library shall show for each conversation what it was about, what kind it is and whether that was stated or found, the kinds of content it is likely to hold, and the analyses that would find something in it.

- **Satisfies:** REQ-17.1.1, REQ-17.1.2, REQ-17.3.2
- **Acceptance:** For the five reference conversations added without a kind, all four show, and one action starts an analysis that is offered.

## DR-WLIB-005 Point out what does not fit

The library shall point out a conversation whose stated kind differs from the one found, with the reason, and change nothing.

- **Satisfies:** REQ-17.5.2
- **Acceptance:** A reference interview recorded as a meeting carries the hint until a person confirms or changes its kind.
