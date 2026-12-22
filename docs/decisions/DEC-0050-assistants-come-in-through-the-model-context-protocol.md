# DEC-0050 Assistants come in through the Model Context Protocol

- **Status:** Accepted
- **Date:** 2026-12-22
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** IF-MCP; from EL-AGENT follow parts

## Context

An assistant can do for a person whatever that person may do (REQ-15.2.1). People bring their own: a chat application, a coding assistant, an agent of their company. None of them
should need code written for this system.

## Decision

The front door speaks the [Model Context Protocol](https://modelcontextprotocol.io), the common way for assistants to find and use outside tools and material. Conversations,
artifacts, and overviews are offered as material, and a few lines at a time (DEC-0044). What a person can do is offered as a small number of tools: ask by meaning, find, open, follow a link, ask, correct, include, and
run an analysis. The assistant signs in for a person and has that person's rights.

The web interface stays what it was, for the web app and for programs that do not reason (DEC-0022). Both lead to the same parts behind the door.

## Alternatives considered

- **Only the web interface, with its published description**: one door less. Assistants can use such a description, but each has to be set up for it, and its
  requests are cut for screens.
- **Give assistants the files**: the simplest of all, and how a developer may work on a copy. But files know nothing of rights, permitted uses, or evidence.
- **An assistant of our own only**: we would control all of it. But people work where their other work is.

## Consequences

- The protocol changes from time to time, and we follow it. What is specific to it stays in one part (EL-AGENT).
- Rattle has no library for it. It is JSON over the web, which the service speaks already.
