# DEC-0024 An identity provider signs people in

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-SIGNIN follow parts; from EX-IDP follow provides

## Context

Only people allowed into a project may see it (REQ-09.1.1), so the system has to know who is
asking. Teams usually have accounts somewhere already.

## Decision

An outside identity provider signs people in, through OpenID Connect. The system keeps a
person's identifier, name, and address, and no password. What they may do is decided here, not
by the provider.

## Alternatives considered

- **Accounts and passwords of our own**: no dependency. But storing passwords safely is work
  and risk with nothing gained.

## Consequences

- Which provider is a setting. With the provider down, people already signed in carry on until
  their session ends, and nobody new gets in.
