# DEC-0010 Design breaks down by level and by aspect

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner (2026-12-21: two design kinds are far too few; architectural elements, software components, units, other design elements, and diagrams are all needed); the breakdown follows the practice cited below
- **Applies to:** domain Design
- **Supersedes:** DEC-0009

## Context

DEC-0009 gave the design two record kinds, element and interface specifications, with three
levels of element. The owner found that far too thin. A design has to say more than what the
parts are. It also has to say what lies outside the solution, what the parts keep and pass, how
they behave together and over time, where they run, which rules cut across them, and how to
show any of this. And it has to go below components to units.

Established practice divides design along two axes.

**By level.**
- Systems engineering divides a system into subsystems and those into items that are built,
  delivered, or run on their own (ISO/IEC/IEEE 15288, the SEBoK). Below architecture, detailed
  design goes down to units, the smallest parts designed, built, and verified on their own.
- C4 descends from context to containers (separately run or deployed things), then to
  components and code.
- A V-model pairs each of these levels with a level of test.

**By aspect.**
- A design has static aspects (structure, interfaces, data) and dynamic ones (how parts work
  together, how one part changes over time) at each level.
- arc42 has context, building blocks, runtime, deployment, and crosscutting concepts.
- The SEI's Views and Beyond groups views into module, component-and-connector, and allocation
  viewtypes. Kruchten's 4+1 has logical, process, development, and physical views tied by
  scenarios.
- ISO/IEC/IEEE 42010 adds that a view is a partial expression of the architecture, framed by a
  viewpoint, with correspondence rules between views.

## Decision

Design records live in `docs/design/`, one per file, `<PREFIX>-<CODE>-<slug>.md`. There are nine
kinds:

| Kind | Prefix | Says |
| --- | --- | --- |
| Element | `EL` | One part of the solution at its level, with its parent, responsibility, and technology |
| External | `EX` | A person, system, or organization outside the solution that it deals with |
| Interface | `IF` | What one party provides and others use: its kind, the data it carries, its technology, and its definition |
| Data item | `DA` | A piece of information: whether it is an entity, a value, or a message; the element that owns it; what it relates to |
| Scenario | `SC` | How parts work together, as ordered steps between parties, each naming the interface it crosses, and the use cases it realizes |
| State machine | `SM` | How one element behaves over time, as states and the events that move it between them |
| Deployment node | `ND` | Where software runs: an environment, a node in it, a runtime on a node, and the elements each hosts |
| Crosscutting concept | `CC` | A rule or pattern that applies across a scope of the design, such as how errors are reported |
| View | `VW` | A map of a scope from one viewpoint, answering a stated concern |

Elements sit at five levels:

| Level | Rank | Is |
| --- | --- | --- |
| System | 0 | The whole solution; there is one |
| Subsystem | 1 | A major part, grouping software items; may hold further subsystems |
| Software item | 2 | A separately built, delivered, or run thing: an application, service, library, tool, or data store |
| Component | 3 | A part of a software item with its own responsibility and interfaces; may hold further components |
| Unit | 4 | The smallest part designed, built, and verified on its own |

A child sits at a lower level than its parent, or at the same level for Subsystem and
Component. Levels may be skipped.

Every kind but externals and views holds design requirements in the format DEC-0009 set: one
statement of what is required, `Satisfies` or `Derived`, `Verification`, and `Acceptance`. A design
requirement may satisfy a requirement of intent, or a design requirement of a record that
covers its own. A record covers another when it is about an element the other is about or sits
inside, or when it is a crosscutting concept whose scope includes the other. The index shows,
beside each design requirement, the level of test that pairs with its level: System test,
Item integration test, Item test, Component integration test, or Unit test.

Records link up (element to parent, interface to the parties it joins, data item to owner,
state machine to its element, scenario to the use cases it realizes) and sideways (interface
and the data it carries, related data items, node and the elements it hosts, scenario and the
elements its steps pass between). Traces follow up and down links; a neighborhood follows every
link.

Records that contradict one another are errors. Examples are a step across an interface that
does not join its two parties, a part nested inside a part of a lower level, and a second
System.

## Alternatives considered

- **Keep two kinds and put the other aspects in free sections** of element documents, as
  DEC-0009 allowed: fewest files. But nothing in a free section can be checked, linked, or
  mapped. Data owned by one element and used by three would be described in one place and
  unknown in the others.
- **One record per viewpoint**, a dozen kinds or more: complete. But several viewpoints
  describe the same facts. Composition, logical structure, and dependencies all show elements
  and their interfaces. Recording a fact twice invites the two copies to drift apart.
- **Units as ordinary components**: fewer levels. But the line between architecture and
  detailed design is where verification changes, from integration testing to unit testing,
  and the line would be lost.
- **Levels named as C4 names them** (system, container, component, code): widely known. But
  "container" is easily confused with packaging tools, and C4 stops at code, with no level for
  designed units.

## Consequences

- A drawing made by hand is replaced by records that a view maps (DEC-0013, which superseded
  DEC-0011). Whether every unit gets a record is DEC-0012.
- POL-0005 now uses "covers" to decide whether a design requirement satisfies one it may
  satisfy.
- Each new kind is a change to the checker.
- Behavior is recorded as steps and transitions, not as drawings, so the checker can hold it to
  the structure. Timing, activity flows, and algorithms stay in prose in the record they
  concern, and can become kinds if a project needs them checked.

## Revisions

- 2026-12-21, at the owner's direction: outside standards the project does not follow were
  taken out of the context, and the test levels were given general names. The kinds, levels,
  and aspects are unchanged.
