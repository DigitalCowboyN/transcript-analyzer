# EL-NOTICE Notifier

- **Level:** Component
- **Parent:** EL-DELIV
- **Uses:** IF-FEED, IF-SEND
- **Responsibility:** Tell people and connected tools what happened.

## How it works

No part calls the notifier. It follows the store's log (IF-FEED), decides who is to
hear of each thing and how, and remembers how far it has come. The front door follows the same
log for those who are watching.

## DR-NOTICE-001 Tell whoever started it

The notifier shall tell the person who started an analysis when it finishes or fails, with the reason, whether or not they are in the app.

- **Satisfies:** REQ-10.1.2
- **Acceptance:** After signing out, the person gets a message for a finished run and for a failed one, with the reason.

## DR-NOTICE-002 Tell connected tools

The notifier shall send each connected tool a notice when findings it may read are produced or corrected.

- **Satisfies:** REQ-07.2.3
- **Acceptance:** A test tool gets one notice for new findings and one for a correction, without asking.

## DR-NOTICE-003 Carry no conversation content

The notifier shall put no words from a conversation, and no finding, in any message or notice.

- **Satisfies:** REQ-09.1.1
- **Rationale:** Messages pass through systems the project does not control.
- **Acceptance:** Messages and notices from a full reference run contain no text of an original.

## DR-NOTICE-004 Try again, then say so

The notifier shall repeat a failed delivery for a set time and then record it as undelivered, where the owner can see it.

- **Derived:** Outside systems are down now and then, and a lost notice is otherwise invisible.
- **Acceptance:** With a test tool down for five minutes, its notices arrive afterward, and with it down for good they are listed as undelivered.

## DR-NOTICE-005 Go on where it stopped

The notifier shall continue after an interruption from the last thing it told of.

- **Satisfies:** REQ-10.1.2, REQ-07.2.3
- **Acceptance:** Stopping it while ten runs finish, then starting it, tells of all ten once.

## DR-NOTICE-006 Tell of a look-through once

The notifier shall tell the person who started a look-through once when it is done or has stopped, with how many conversations gave results and how many failed, and not for each conversation.

- **Satisfies:** REQ-10.1.2
- **Acceptance:** A look-through of two hundred conversations sends one message.

## DR-NOTICE-007 Tell the custodian

The notifier shall tell a custodian when someone asks for access, a handover waits for them, a project that holds their conversation grows, an insight goes further than their conversation or waits to, or an open statement needs another look.

- **Satisfies:** REQ-18.3.8, REQ-18.4.8, REQ-18.5.7, REQ-18.2.7
- **Acceptance:** Each of these sends one message, with an address and none of the words.
