# Decisions

One record per decision, in its own domain. A decision can shape any domain: the owner's
answers to open questions shaped the [requirements](../requirements/README.md), a choice such as
language plugins shapes the [design](../design/README.md), and the way policies work shapes the
[policies](../policies/README.md). So a decision is neither a requirement nor a
design record. It records one choice, why it was made, what else was weighed, what follows,
and what it applies to. [INDEX.md](INDEX.md) lists them all with their scopes.

## Format

Files are named `DEC-NNNN-<slug>.md`, the slug made from the title.

```markdown
# DEC-0001 Language support as plugins with English built in

- **Status:** Proposed | Accepted | Superseded | Withdrawn
- **Date:** YYYY-MM-DD                (when the status last changed)
- **Decided by:** Who made the choice, or "Not yet decided" while proposed
- **Applies to:** domain Design; trace down from CAP-11; REQ-01.5.1, REQ-01.5.2
- **Supersedes:** DEC-…                (optional)
- **Superseded by:** DEC-…             (optional; goes with status Superseded)

## Context
What need and what facts led here, citing the requirements involved.

## Decision
The choice, stated so someone could act on it.

## Alternatives considered
What else was weighed and why it lost. If the owner chose directly and nothing was weighed,
say so rather than invent a comparison.

## Consequences
What follows, good and bad, including the decisions it now calls for.
```

## Scope: what a decision applies to

`Applies to` takes one or more terms, separated by semicolons. Policies use the same terms
([DEC-0007](DEC-0007-decisions-and-policies-state-their-scope.md)).

| Term | The items it names |
| --- | --- |
| `domain Intent`, `domain Design`, `domain Decisions`, `domain Policies` | Every item of that domain |
| `REQ-01.5.1, REQ-01.5.2` | The items listed, of any kind |
| `trace down from CAP-11` | The item and everything below it: its use cases and requirements, the design requirements that satisfy them, and so on down |
| `trace up from DR-SYS-001` | The item and everything above it: its element and that element's parents, what it satisfies, and their use cases and capabilities |
| `neighborhood of REQ-01.4.2 within 2` | Every item within that many links of it, along links of any kind |

Items are linked upward: use case to capability, requirement to use case, element or deployment
node to its parent, interface to the parties it joins, data item to its owner, state machine to
its element, scenario to the use cases it realizes, and design requirement to its record and to
each requirement it satisfies. Some design items are also linked sideways: an interface to the
data it carries, related data items, a node to the elements it hosts, and a scenario to the
elements its steps pass between. Traces follow the upward links in one direction; a
neighborhood follows every link. What a decision or policy applies to is not one of these links,
so traces never run through decisions or policies. Named shape patterns can join these terms
later.

## Rules

- **One decision per record.** A record that needs "and" in its title is probably two.
- **Until a baseline, edit.** A decision has one record, and it says what is decided now. Note a
  change of choice in a line under `## Revisions`; the project's history keeps the old text. Once
  the owner declares a baseline, a state others rely on, write a new record that supersedes the old
  one, and record the link on both sides. No baseline is declared yet.
- **Proposed is not decided.** A proposed record is a recommendation waiting for its decider,
  and no policy can rest on it.
- **A decision states no need of its own.** Every need a decision serves is also a requirement,
  and a sentence here that says what must or shall be cites it
  ([POL-0003](../policies/POL-0003-needs-are-stated-as-requirements.md)).
- **No implementation.** Code and build plans live in the project and in work plans the record
  links to ([POL-0004](../policies/POL-0004-decisions-hold-no-implementation.md)).
- **Decisions may name technologies.** Choosing among them is often their point; intent never
  does.
- **Record decisions as they are made**, not at the end of a phase.

`python -m tools.requirements check` checks the records: fields, statuses, dates, that each
scope can be read and names only items that exist, the four sections, supersede links on both
sides, file names, and the index. `python -m tools.requirements index` regenerates the index.
