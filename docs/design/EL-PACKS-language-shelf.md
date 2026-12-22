# EL-PACKS Language shelf

- **Level:** Component
- **Parent:** EL-PIPE
- **Uses:** IF-BUILTIN, IF-PLUGIN
- **Responsibility:** Find, check, and hand out the languages installed.

## DR-PACKS-001 Check each pack at start

The language shelf shall check every pack against the published shape at start, load those that pass, and name what is wrong with the rest.

- **Satisfies:** DR-SVC-004
- **Acceptance:** Packs missing each part in turn are refused, with the part named.

## DR-PACKS-002 Make languages look alike

The language shelf shall give the pipeline every language in the same form, built in or added.

- **Satisfies:** REQ-01.5.2
- **Acceptance:** No other component can tell which languages are plugins.
