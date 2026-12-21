# IF-HAND Transcript hand-off

- **Kind:** Call
- **Provided by:** EL-API
- **Used by:** EX-AUDIO, EX-TOOL
- **Carries:** DA-HANDDOC
- **Technology:** HTTP, JSON (DEC-0022 and DEC-0023, proposed)
- **Responsibility:** Take a transcript with all its source knows about it.

## Definition

| Operation | Gives | Returns |
| --- | --- | --- |
| Submit a transcript | the hand-off document and a project | the conversation's address, whether it was new, and what was ignored as contradictory |
| Ask about a conversation | its address | its stage and, if stopped, the reason |
Refused, with a reason: no valid credential, not allowed in the project, no text, unreadable
text, unknown format version.

## DR-HAND-001 Need only the text

The hand-off shall accept a document that holds nothing but text and a format version.

- **Satisfies:** REQ-01.1.1, REQ-01.4.4
- **Verification:** Test
- **Acceptance:** A document with only those two is accepted.

## DR-HAND-002 Be safe to repeat

The hand-off shall return the existing conversation when the same document is sent again.

- **Satisfies:** REQ-01.1.3
- **Verification:** Test
- **Acceptance:** Sending one document three times gives one conversation and three equal replies.

## DR-HAND-003 Name its format version

The hand-off shall refuse a document whose format version it does not know, naming those it does.

- **Derived:** Two projects released apart will at some time disagree on the format.
- **Verification:** Test
- **Acceptance:** A document with an unknown version is refused with the list.
