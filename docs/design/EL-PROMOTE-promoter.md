# EL-PROMOTE Promoter

- **Level:** Component
- **Parent:** EL-EVAL
- **Responsibility:** Turn a reviewed conversation into reference answers.

## DR-PROMOTE-001 Promote only what is permitted and reviewed

The promoter shall take a conversation into the private part only when its participants permit that use and every finding has been reviewed.

- **Satisfies:** REQ-08.3.2, REQ-09.5.2
- **Verification:** Test
- **Acceptance:** One that forbids the use, and one with an unreviewed finding, are each refused with the reason.

## DR-PROMOTE-002 Check before adding

The promoter shall add a conversation only after the reference checker passes it.

- **Satisfies:** REQ-08.3.2, REQ-08.1.2
- **Verification:** Test
- **Acceptance:** A promoted conversation passes the checker, and one with a corrected quote that no longer fits is returned with the problem.
