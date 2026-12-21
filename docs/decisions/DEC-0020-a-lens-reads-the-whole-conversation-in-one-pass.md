# DEC-0020 A lens reads the whole conversation in one pass

- **Status:** Proposed
- **Date:** 2026-12-21
- **Decided by:** Not yet decided
- **Applies to:** EL-PIPE, EL-EXT, EL-SPEAK, EL-TOPIC, EL-GATE

## Context

What a sentence means depends on what was said around it. Current models read up to a million
tokens at once, and an hour of talk is roughly ten to fifteen thousand. Analysis has to finish in
reasonable time (REQ-10.1.3), and any lens can be applied on demand (REQ-03.5.3).

## Decision

Each lens is one request that holds the whole conversation and the lens definition, and returns all
findings of that lens with quotes. Speakers and topics are found the same way. Lenses run side by
side. The conversation stands first in every request and is the same for every lens, since
services charge much less for a beginning they have just read.

## Alternatives considered

- **Sentence by sentence or in windows**: small requests. But each is judged with little around it,
  and one interview takes over a thousand requests.
- **One request for all lenses**: cheapest. But finding types then compete for attention, and
  changing one lens means running them all again.
- **A model that explores the conversation step by step with tools**: suits material too large to
  read. A conversation is not.

## Consequences

- The number of requests grows with lenses, not with length.
- A conversation longer than one request allows is divided where topics change. That is rare.
- Whether one pass finds everything is measured, not assumed. If recall falls short, a second pass
  that asks what was missed is a new method version, scored like any other.
