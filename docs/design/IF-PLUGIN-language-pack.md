# IF-PLUGIN Language pack

- **Kind:** Data
- **Provided by:** EL-LANG
- **Used by:** EL-PACKS, EL-EVAL
- **Carries:** DA-LANGPK
- **Technology:** Text and JSON files (DEC-0028, proposed)
- **Responsibility:** Hold all the pipeline needs to analyze one language, in a published shape.

## Definition

| File | Holds |
| --- | --- |
| Label | language code, name, pack version, version of the shape |
| Conventions | whether words are written apart, quote marks, label marks, titles that go with names |
| Guidance | for each standard finding type: examples, and cautions |
| Reference | conversations with answers, or none |

## DR-PLUGIN-001 Be all that differs

The language pack shall be the only place where one language differs from another.

- **Satisfies:** REQ-01.5.2
- **Verification:** Inspection
- **Acceptance:** No component names a language or treats one specially.

## DR-PLUGIN-002 Refuse what does not fit

The analysis service shall refuse at start a pack that does not have the published shape, or has an unknown version of it, naming what is wrong.

- **Satisfies:** DR-SVC-004
- **Verification:** Test
- **Acceptance:** Packs missing each part in turn are refused with the part named.

## DR-PLUGIN-003 Mark the unmeasured

A pack with no reference conversations shall be loaded as unmeasured.

- **Satisfies:** REQ-08.1.6
- **Verification:** Test
- **Acceptance:** Its findings are marked, as the language router's test shows.
