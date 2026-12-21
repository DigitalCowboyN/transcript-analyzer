# EL-ROUTE Language router

- **Level:** Component
- **Parent:** EL-PIPE
- **Responsibility:** Identify the language of each passage and choose what analyzes it.

## How it works

A small library inside the service names the language of each passage. Nothing leaves the service to
find out, since whether anything may leave is not settled yet.

## DR-ROUTE-001 Identify the language of each passage

The language router shall identify the language of every passage, and of the conversation as a whole.

- **Satisfies:** REQ-01.5.3, REQ-01.5.5
- **Verification:** Test
- **Acceptance:** Every passage of the reference conversations is identified as English, and of a mixed sample as its own language.

## DR-ROUTE-002 Flag what is not supported

The language router shall send passages to analysis only where a language is supported, and flag the others with their language.

- **Satisfies:** REQ-01.5.3, REQ-01.5.5
- **Verification:** Test
- **Acceptance:** An unsupported conversation gives no findings and names its language; in a mixed one, only supported passages give findings.

## DR-ROUTE-003 Mark unmeasured languages

The language router shall mark every finding made in a language with no reference conversations as unmeasured.

- **Satisfies:** REQ-08.1.6
- **Verification:** Test
- **Acceptance:** With an unmeasured trial plugin, each of its findings says so.
