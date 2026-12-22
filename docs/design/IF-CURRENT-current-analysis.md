# IF-CURRENT Current analysis

- **Kind:** Call
- **Provided by:** EL-COMP
- **Carries:** DA-CONV, DA-TRN, DA-SPKR, DA-SEG, DA-FINDING, DA-EVID, DA-WHO, DA-THEMES, DA-STMT, DA-CTX, DA-POINT, DA-ART, DA-OVER, DA-MAP
- **Responsibility:** Give the analysis as people have corrected it.

## Definition

Takes a conversation or project, a layer, and optionally a time, lenses, types, and states.
Returns the map of what a conversation holds, turns, speakers, topics, statements with their meaning and context, points with how they stand, and findings with evidence, status, confidence, provenance,
and version; and for a project, its identities, proposed matches, and themes. Any
conversation, artifact, or overview also comes written out.

## DR-CURRENT-001 Give one version throughout

One reply of the current analysis shall hold the state at one moment.

- **Satisfies:** DR-CUR-001
- **Rationale:** A reply half before and half after a correction contradicts itself.
- **Acceptance:** With corrections arriving during a long read, every reply matches a single moment.
