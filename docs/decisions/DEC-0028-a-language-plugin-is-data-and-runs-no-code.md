# DEC-0028 A language plugin is data and runs no code

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-LANG follow parts, provides, owns; from EL-EN, EL-PACKS, EL-DATE, EL-TURN follow parts

## Context

Languages are added and removed without changing the system (REQ-01.5.2), and English comes built
in (DEC-0001). A language used to need code: rules for where sentences end, how dates are said,
how names bend. Current models know all of that for many languages. What they lack is
this system's idea of a good finding, and proof that they are any good at it.

## Decision

A plugin is a folder of files in a published shape: the language's code and name, a few
conventions of writing, worked examples and cautions for each standard finding type, and
reference conversations with answers. English is the same folder, shipped with the service. The
model reads dates and names in any language and returns them in one fixed form. The service
works out the calendar from there.

## Alternatives considered

- **A plugin with code for each language**: can handle anything. But it runs inside the service with
  all its rights, has to be reviewed as code, and mostly repeats what the model does.
- **No plugins, since the model speaks the language**: nothing to build. But nobody could then say how
  good the system is in that language, which REQ-08.1.6 asks for.

## Consequences

- Someone who knows a language, and no programming, can write a plugin.
- Installing one cannot run anything on the owner's machine.
- A language the model handles badly cannot be rescued by a plugin. Its scores will show that.
