# SM-MATCHES Identity match

- **Of:** EL-IDENT
- **Purpose:** Show when two appearances count as one person or thing, and who decides.

## Transitions

- [*] → Apart: two appearances are compared
- Apart → Linked: the system is sure
- Apart → Proposed: the system thinks so, but is not sure
- Proposed → Confirmed: a person agrees
- Proposed → Separated: a person disagrees
- Linked → Confirmed: a person agrees
- Linked → Separated: a person splits them
- Apart → Confirmed: a person links them
- Confirmed → Separated: a person undoes it
- Separated → Confirmed: a person undoes that
- Linked → Apart: something new makes the system less sure

## DR-MATCHES-001 Never cross a person

The identity linker shall never move a match out of Confirmed or Separated by itself.

- **Satisfies:** DR-SYS-004
- **Verification:** Test
- **Acceptance:** After each reference decision, adding a conversation changes none of them.
