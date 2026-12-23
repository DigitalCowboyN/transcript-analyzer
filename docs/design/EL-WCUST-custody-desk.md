# EL-WCUST Custody desk

- **Level:** Component
- **Parent:** EL-WEB
- **Responsibility:** Let a custodian see whose a conversation is, open it, draw lines in it, release from it, and account for it.

## What it looks like

The conversation runs down the middle. Beside each statement stands who sees it, as one mark for each audience. A line is drawn by pulling over statements. Where a line may be needed, the
statements are shaded, the darker the likelier.

## DR-WCUST-001 Show who sees what

The custody desk shall show for each statement every audience it is open to, and for the whole every project and release it has reached.

- **Satisfies:** REQ-18.5.6, REQ-18.1.1
- **Acceptance:** For the board meeting example, a custodian says from this view alone who sees s19.

## DR-WCUST-002 Draw a line

The custody desk shall let a custodian choose statements by pulling over them, by topic, or by accepting a suggestion, and show the resulting list before it counts.

- **Satisfies:** REQ-18.3.1, REQ-18.3.5
- **Acceptance:** All three ways give the same opening for the reference part.

## DR-WCUST-003 Look through their eyes

The custody desk shall show the conversation, or a project, exactly as a chosen person, team, or project gets it.

- **Satisfies:** REQ-18.2.6
- **Acceptance:** What is shown before an opening equals the replies the reader gets after it.

## DR-WCUST-004 Read and release

The custody desk shall show a text that waits, and why, with its marks and shares beside the statements they point to, let it be changed, and take a yes for exactly what is shown.

- **Satisfies:** REQ-18.4.7, REQ-18.4.3
- **Acceptance:** After any change to the text, the yes has to be given again.

## DR-WCUST-005 Tell the story

The custody desk shall show the history of custody from the arrival on, and answer who could see a statement on a day.

- **Satisfies:** REQ-18.6.1, REQ-18.6.2
- **Acceptance:** Someone who does not know the conversation finds out who could see s20 on a given day.

## DR-WCUST-006 Say where one is

The web app shall show at all times in which project or space someone works, and mark every conversation of which they see a part there.

- **Satisfies:** REQ-18.5.3, REQ-18.3.4
- **Acceptance:** In the product project the board meeting is marked as a part; in the board project it is not.

## DR-WCUST-007 See what went by itself

The custody desk shall list every text that went further than its sources, newest first, with whom it reached, why it did not wait, and one step to end it.

- **Satisfies:** REQ-18.4.8, REQ-18.4.12
- **Acceptance:** From a message about such a text, a custodian sees all three and has ended it in two steps.
