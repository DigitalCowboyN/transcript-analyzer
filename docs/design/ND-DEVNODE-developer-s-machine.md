# ND-DEVNODE Developer's machine

- **Kind:** Node
- **Parent:** ND-DEVENV
- **Hosts:** EL-SVC, EL-LANG, EL-STORE, EL-EVAL, EL-WEB
- **Technology:** Containers (DEC-0027, proposed)
- **Responsibility:** Run everything on one machine with the reference conversations.

## DR-DEVNODE-001 Work without outside services

A developer's machine shall run the whole system with recorded replies in place of outside services.

- **Derived:** Most work on the system needs no model, and should cost nothing and send nothing.
- **Verification:** Test
- **Acceptance:** With no network, a reference conversation added to a fresh copy shows its recorded findings.
