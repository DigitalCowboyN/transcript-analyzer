# DEC-0019 The web app is TypeScript and React, delivered as plain files

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** trace down from EL-WEB

## Context

People read long conversations, mark words in them, correct in place, and see one another's changes
within seconds (REQ-07.3.2). Everything shown belongs to a signed-in person, so nothing on a page
can be prepared in advance or shared between people.

## Decision

An application in TypeScript with React that runs wholly in the browser. It is built into plain files,
which the front door hands out. There is no web server of its own. Its data types come from the
published description of the interface.

## Alternatives considered

- **A React framework with its own server**: faster first pages for public sites. But nothing here is
  public, and it adds a process that holds people's data on its way through.
- **Pages rendered by the service**: less code. But marking words, correcting in place, and live
  changes need an application in the browser anyway.
- **A lighter framework than React**: smaller and often simpler. But React has more ready-made parts that
  are tested with a keyboard and a screen reader, which this app depends on (REQ-02.2.3).
- **A desktop application**: works offline. But it has to be installed and updated on every machine.

## Consequences

- The app can say nothing the interface does not, so other tools can do all that it can.
- The first visit loads the whole application. After that, only data moves.
