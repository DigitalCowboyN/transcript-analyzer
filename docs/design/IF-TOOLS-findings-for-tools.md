# IF-TOOLS Findings for tools

- **Kind:** Call
- **Provided by:** EL-API
- **Used by:** EX-TOOL
- **Carries:** DA-CONV, DA-FINDING, DA-EVID
- **Technology:** HTTP, JSON (DEC-0022, proposed)
- **Responsibility:** Let another program read conversations and findings.

## Definition

| Operation | Gives | Returns |
| --- | --- | --- |
| List conversations | a project, and optionally a date to start from | conversations in pages |
| Get findings | a conversation or project, with filters | findings with evidence, speaker, provenance, status |
| Get a conversation | its address | turns, speakers, topics |
| Describe | nothing | the published description, by version |

## DR-TOOLS-001 Name the description version

Each reply to a tool shall name the version of the published description it follows.

- **Satisfies:** REQ-07.2.2
- **Verification:** Test
- **Acceptance:** Every reply in the test suite names a version and conforms to it.

## DR-TOOLS-002 Return only what changed

The findings interface shall let a tool ask for what changed since a given time.

- **Derived:** A tool that misses a notice can then catch up without reading everything again.
- **Verification:** Test
- **Acceptance:** After one correction, asking from just before it returns that finding alone.
