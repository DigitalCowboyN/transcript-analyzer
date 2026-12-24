# DEC-0064 The check on growing scope is shared, and not built here

- **Status:** Accepted
- **Date:** 2026-12-24
- **Decided by:** Owner ("These all look good. Let's take them.", 2026-12-24). That the capability belongs in the context-engine project is the owner's ("I would prefer that we add a capability to the context engine", 2026-12-24)
- **Applies to:** EL-RELEASE; from EL-RELEASE follow owns

## Context

Holding something that grows against what is usual for it is not special to insights. The context-engine project needs the same for changes, decisions, and contexts, and is to have it for any project to configure.

## Decision

**The release keeper hands the readers, the statements, and the gestalt to the released context engine, and takes back which lines held and whether that is a lot.** What it does with the answer stays here: hold, let go,
tell, record.

## Alternatives considered

- **Build it here**: nothing to wait for. But two programs would then do one thing, and drift apart.
- **Have the context engine read the conversations itself**: less to hand over. But it reads software projects, and conversations are nobody's to read but this system's.

## Consequences

- Until a release of it is there, the sure lines of the table are tested here, as DR-RELEASE-007 has it. They are few and simple.
- The question whether a text tells what a closed statement tells stays with the judge here (DEC-0051), since it takes knowing what was meant.
- What is handed over stays on the same machine and is kept by nobody.
