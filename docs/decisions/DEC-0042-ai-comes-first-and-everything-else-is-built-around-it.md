# DEC-0042 AI comes first, and everything else is built around it

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("we think about AI before we think about the other things ... We're building for it to take center position", 2026-12-22)
- **Applies to:** trace down from CAP-15; from EL-STORE, EL-SVC follow parts

## Context

Most systems keep their data in the shape their screens and reports need, and add AI on top. Whatever the AI is given
then has to be put together first, and is only as good as that step. This system starts with no such past.

## Decision

What the system keeps is always in the form AI products and agents work with best. Services, screens, exports, and
connections are built around that form, and may be separate concerns. In each design choice the
question of what serves the model comes first. Another way is possible where something speaks for it, and the decision then says what.

In practice:

- A model can read what is kept as it is. No step prepares it.
- Each piece carries its own context, so that it can be understood alone.
- An overview comes first, and leads to the detail.
- Whatever a person can do here, an assistant can do for them.
- Which form is best is measured, and measured again when models change.

## Alternatives considered

- **Shape the data for the application, and convert it for the model**: what most systems do. The conversion is one more thing to
  build and keep right, and it decides what the model never sees.
- **Let the model work on the raw transcript every time**: nothing to keep in shape. But it then works out again, in each
  task and never twice the same way, who meant what.

## Consequences

- A program reads the form too, so it has a strict shape (DEC-0044).
- What a screen needs and the form lacks, such as counts by month, is worked out from it and never the other way around.
