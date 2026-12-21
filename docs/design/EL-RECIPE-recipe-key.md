# EL-RECIPE Recipe key

- **Level:** Unit
- **Parent:** EL-STEPS
- **Responsibility:** Give each result a key made from everything that went into it.

## What goes in

The step, the fingerprint of its input with the corrections that apply to it, the lens version,
the method version, the language pack version, and the settings that change results. Not the
time, the person, or the kind of access used.

## DR-RECIPE-001 Same inputs, same key

The recipe key shall be equal for two steps with equal inputs, and different when any input differs.

- **Satisfies:** DR-STEPS-002, REQ-10.5.2
- **Verification:** Test
- **Acceptance:** Building it twice gives the same key; changing each input in turn changes it; changing the time or person does not.
