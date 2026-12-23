# DEC-0061 Every growth of scope is recorded and told

- **Status:** Accepted
- **Date:** 2026-12-23
- **Decided by:** Owner ("Choices to expand should be recorded and the person should be informed in all cases", 2026-12-23)
- **Applies to:** trace down from REQ-18.4.8; trace down from REQ-18.4.9; EL-NOTICE

## Context

An insight may go further than its source without waiting for anybody (DEC-0058). Then nobody has seen it on its way out, unless the system says so.

## Decision

- **Each choice to widen a scope is an entry in the log** of every conversation it rests on: from whom to whom, what the check found, and who chose it. That can be a person, or the system by its rule.
- **The custodian is told each time**, whether it waited for them or not. The message carries an address and none of the words, like any other (DR-NOTICE-003).
- **A choice not to widen is an entry too**, so that the same text is not put forward again and again.

## Alternatives considered

- **Tell only of what waits**: fewer messages. But the custodian would find out last about what went by itself, and that is where a mistake is least likely to be noticed.
- **One summary a week**: quieter. A week is long when something should be ended. Several can be put together in one message when they come at once.

## Consequences

- Who could know what on any day can be worked out for insights as it can for statements.
- With many insights there are many messages. If custodians stop reading them, the line of DEC-0060 is too loose, or the messages have to be put together better.
