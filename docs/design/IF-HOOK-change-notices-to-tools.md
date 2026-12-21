# IF-HOOK Change notices to tools

- **Kind:** Message
- **Provided by:** EL-NOTICE
- **Used by:** EX-TOOL
- **Carries:** DA-NEWS
- **Technology:** HTTP, JSON (DEC-0022, proposed)
- **Responsibility:** Tell a connected tool that findings changed.

## Definition

Sent to an address the tool registered: what happened (findings produced, corrected, or
removed), which conversation, when, and where to read it. It is signed, so that the tool can
tell where it came from. Notices can arrive twice or out of order; each carries its own number.

## DR-HOOK-001 Sign each notice

Each change notice shall carry a signature the receiving tool can check.

- **Derived:** Anyone can send a message to an open address.
- **Verification:** Test
- **Acceptance:** The test tool accepts a real notice and rejects an altered one.
