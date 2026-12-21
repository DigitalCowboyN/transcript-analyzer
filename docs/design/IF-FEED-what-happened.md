# IF-FEED What happened

- **Kind:** Stream
- **Provided by:** EL-OUTBOX
- **Used by:** EL-API, EL-NOTICE
- **Carries:** DA-NEWS
- **Technology:** SQL (DEC-0017, proposed)
- **Responsibility:** Give everything that happened, in order, to those who pass it on.

## Definition

Follow one project or all, from a given number on. New entries arrive as they are made. The front door
follows the projects its viewers have open, and the notifier follows all.
