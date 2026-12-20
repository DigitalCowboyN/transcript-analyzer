# DEC-0001 Language support as plugins with English built in

- **Kind:** Architecture
- **Status:** Accepted
- **Date:** 2026-12-20
- **Decided by:** Owner (answer to OQ-3)
- **Satisfies:** REQ-01.5.1, REQ-01.5.2, REQ-01.5.3

## Context

UC-01.5 asks for English as standard and other languages once support for them is added, with
a conversation in an unsupported language flagged rather than analyzed badly. The owner's
answer was "English with support for plugins".

## Decision

English support is built in. Support for every other language is a plugin, added without
changing the system (REQ-01.5.2). Before analysis the system determines each conversation's
language and flags any conversation in a language that neither English nor an installed plugin
covers (REQ-01.5.3).

## Alternatives considered

None were weighed: the owner gave the direction. Building each language into the system was the
implicit alternative; it would change the system for every language added, against REQ-01.5.2.

## Consequences

- What a plugin holds and how the system finds and runs it is an interface decision still to
  be made. Likely contents: guidance for extraction in that language, how it writes dates,
  times, and names, and its reference conversations with answers.
- Each plugin brings reference answers so its language is measured like English (REQ-08.1.6).
- Quotes stay in the conversation's own language whatever plugin is used (REQ-01.5.4).
- Determining a conversation's language reliably, including conversations that mix languages,
  needs a design element of its own.
