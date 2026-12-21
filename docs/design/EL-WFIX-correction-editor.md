# EL-WFIX Correction editor

- **Level:** Component
- **Parent:** EL-WEB
- **Responsibility:** Let a person correct a finding or a conversation's structure where they see it.

## DR-WFIX-001 Correct in place

The correction editor shall offer change, reject, accept, and add on findings, with evidence chosen by marking the words in the conversation.

- **Satisfies:** REQ-05.1.1
- **Verification:** Test
- **Acceptance:** Each is done from the reader without leaving it, and added evidence equals the marked words.

## DR-WFIX-002 Correct structure in place

The correction editor shall offer every structure correction on the passage it concerns.

- **Satisfies:** REQ-05.2.1, REQ-05.2.2, REQ-05.2.3, REQ-05.2.4
- **Verification:** Test
- **Acceptance:** Each is done on a reference conversation from the passage itself.

## DR-WFIX-003 Show history and undo

The correction editor shall show the history of a finding or passage, and undo any entry.

- **Satisfies:** REQ-05.4.1, REQ-05.4.2
- **Verification:** Test
- **Acceptance:** After three changes, all three are listed, and undoing the second leaves the other two.

## DR-WFIX-004 Send what the person saw

The correction editor shall send with each change the version it was made on.

- **Satisfies:** REQ-07.3.4
- **Verification:** Test
- **Acceptance:** Two changes made at once from one version reach the service as a conflict.
