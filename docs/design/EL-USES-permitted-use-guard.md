# EL-USES Permitted-use guard

- **Level:** Component
- **Parent:** EL-ACCESS
- **Responsibility:** Keep what each conversation's participants agreed to, and refuse anything beyond it.

## The uses

Analysis, quoting, sharing outside the team, use in the company's wider view, sending to outside services, and use as a
reference answer. Each is allowed, refused, or not yet known. Not yet known counts as refused for sharing
outside the team, for the wider view, and for use as a reference answer. Whether it also stops analysis is a setting
the owner makes.

## DR-USES-001 Record permitted uses

The permitted-use guard shall record for each conversation which uses its participants agreed to, starting every use as not yet known.

- **Satisfies:** REQ-09.5.1
- **Acceptance:** A new conversation shows each use as not yet known until someone records it.

## DR-USES-002 Refuse what was not agreed

The permitted-use guard shall refuse a use a conversation does not permit, naming the conversation and the use.

- **Satisfies:** REQ-09.5.2
- **Acceptance:** Sharing, quoting, sending out, and promoting a conversation that forbids each are refused with that reason.

## DR-USES-003 Keep the wider view to what was agreed

The permitted-use guard shall name, for a company-wide question, the conversations whose participants agreed to that use, and the number of the others.

- **Satisfies:** REQ-14.2.4
- **Acceptance:** A conversation with that use not yet known is left out, and counted as such.
