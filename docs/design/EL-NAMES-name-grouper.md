# EL-NAMES Name grouper

- **Level:** Component
- **Parent:** EL-EXT
- **Responsibility:** Collect the organizations, products, and people mentioned, with every form of each name.

## DR-NAMES-001 List what is mentioned

The name grouper shall list each organization, product, and person mentioned, with every place it is mentioned.

- **Satisfies:** REQ-03.3.1
- **Verification:** Test
- **Acceptance:** Each required entity in the reference conversations is listed with all its forms.

## DR-NAMES-002 Group forms within a conversation

The name grouper shall group the forms of one name within a conversation, and keep different things apart.

- **Satisfies:** REQ-03.3.2
- **Verification:** Test
- **Acceptance:** "Acme Corp", "Acme", and "acme corp" form one group wherever they occur together, and Ledgerline is in no other group.
