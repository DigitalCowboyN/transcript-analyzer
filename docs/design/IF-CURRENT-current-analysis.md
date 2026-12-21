# IF-CURRENT Current analysis

- **Kind:** Call
- **Provided by:** EL-COMP
- **Used by:** EL-API, EL-STEPS, EL-REVIEW, EL-SYN, EL-DELIV
- **Carries:** DA-CONV, DA-TRN, DA-SPKR, DA-SEG, DA-FINDING, DA-EVID, DA-WHO, DA-THEMES
- **Responsibility:** Give the analysis as people have corrected it.

## Definition

Takes a conversation or project, a layer, and optionally a time, lenses, types, and states.
Returns turns, speakers, topics, and findings with evidence, status, confidence, provenance,
and version; and for a project, its identities, proposed matches, and themes.

## DR-CURRENT-001 Give one version throughout

One reply of the current analysis shall hold the state at one moment.

- **Satisfies:** DR-CUR-001
- **Rationale:** A reply half before and half after a correction contradicts itself.
- **Verification:** Test
- **Acceptance:** With corrections arriving during a long read, every reply matches a single moment.
