# Design

This is the solution domain. The [requirements](../requirements/README.md) say what the system
must do and commit to nothing about how. The design says what the chosen solution is. It works
at every level, from the whole system down to units, and covers every aspect that matters: the
parts, what lies around them, their interfaces, their information, their behavior, where they
run, and the rules that cut across them. Each design requirement traces up to what it
satisfies, so every part answers to a need. Each view is a map written from the records, so no
view disagrees with them.

Choices about the design are [decision records](../decisions/README.md) that apply to the
design items they shape. Rules on what design may contain are
[policies](../policies/README.md). Neither is a design record.

Status: the record kinds are set by [DEC-0010](../decisions/DEC-0010-design-breaks-down-by-level-and-by-aspect.md), the views by
[DEC-0013](../decisions/DEC-0013-views-are-yaml-maps-written-from-the-records.md), and when units get records by
[DEC-0012](../decisions/DEC-0012-units-get-records-where-code-and-tests-say-too-little.md). The first full design is written,
from the System down to the units that need records. Nothing is built yet, and most of the
[decisions](../decisions/INDEX.md) it rests on are Proposed, so any of it can still change.

**Start here:**

1. [EL-SYS](EL-SYS-transcript-analyzer.md), the whole system, and its
   [context](VW-CONTEXT-the-system-and-what-lies-around-it.md): who and what it deals with.
2. The [five software items](VW-ITEMS-the-five-software-items.md) it is made of, then the
   [layers of the analysis service](VW-INSVC-inside-the-analysis-service.md).
3. Three scenarios that show the parts working together:
   [a new conversation and its first findings](SC-ADDING-add-a-conversation-and-read-its-first-findings.md),
   [one lens applied to one conversation](SC-ONELENS-apply-one-lens-to-one-conversation.md), and
   [a correction that survives a new analysis](SC-FIXING-correct-a-finding-then-analyze-again.md).
4. The [review of the first full design](reviews/2026-12-21-first-full-design.md): what it does
   differently from the previous project, why, and what is still open.
5. The [index](INDEX.md) of every record, with the design requirements still to review.

- [What goes into design](#what-goes-into-design)
- [How design breaks down](#how-design-breaks-down)
- [The other elements of design](#the-other-elements-of-design)
- [Views and maps](#views-and-maps)
- [Order of work](#order-of-work)
- [Format](#format)
- [Rules](#rules)
- [Sources](#sources)

## What goes into design

A design answers a fixed set of questions about the solution. Each question has a kind of record
that answers it, and most answers can be gathered into a view.

| Aspect | Question | Recorded as | Seen in |
| --- | --- | --- | --- |
| Context | What lies around the solution, and what crosses its boundary? | Externals `EX`, and the interfaces `IF` they use or provide | Context view |
| Structure | What is the solution made of, level by level? | Elements `EL` | Structure view |
| Interfaces | What does each part offer, and what does it use? | Interfaces `IF` | Structure and context views |
| Information | What does it keep and pass, who owns it, and how does it relate? | Data items `DA` | Data view |
| Behavior across parts | How do the parts work together to get something done? | Scenarios `SC` | The scenario's steps |
| Behavior over time | How does one part change as events arrive? | State machines `SM` | The state machine's transitions |
| Deployment | Where does each part run? | Deployment nodes `ND` | Deployment view |
| Crosscutting | What rules or patterns hold across many parts? | Crosscutting concepts `CC` | The design index |
| Requirements on the solution | What must each part, interface, or piece of data do? | Design requirements `DR-…` inside the records above | Traceability view |
| Detail | How does one unit do its job? | A Unit element `EL`, with free sections | The unit's record |
| Rationale | Why this and not something else? | Decisions `DEC`, in their own domain | The decision index |

Some things are close to design but are not design records:

- **Constraints imposed from outside**, such as a required language or platform. A decision
  records the choice. A derived design requirement on the System states it, so that it can be
  verified.
- **Quality goals**, such as speed or precision, are requirements of intent. The design
  requirements that meet them carry the numbers.
- **Risks and technical debt** are not recorded yet.
- **Code and tests** are facts derived from the project, not written as design. They join the
  design by trace, below the elements they implement.

## How design breaks down

Design breaks down along two axes at once: by **level**, dividing the solution into parts inside
parts, and by **aspect**, asking the questions above at each level.

### By level

| Level | Is | Here, for example | Test level |
| --- | --- | --- | --- |
| System | The whole solution. There is one. | The transcript analyzer | System test |
| Subsystem | A major part grouping software items. It may hold further subsystems. | None planned; a design can skip the level | Item integration test |
| Software item | Something built, delivered, or run on its own: an application, service, library, tool, or data store | The analysis service, the web app, the store | Item test |
| Component | A part of a software item with its own responsibility and interfaces. It may hold further components. | The extractor, the speaker resolver | Component integration test |
| Unit | The smallest part designed, built, and verified on its own | The turn splitter | Unit test |
| Code | The implementation | Derived from the project, not written here | — |

An element names its parent. A child sits at a lower level than its parent, or at the same
level for Subsystem and Component. Levels may be skipped: a small System holds software items
directly, and a software item may hold units directly.

Each level is verified at its own level of test, as the two arms of a V pair them. The design
index shows the pairing for every design requirement. An interface or a scenario pairs with
the test that joins the parts it connects, and with the system test when it reaches outside.

```
 Intent ─────────────────────────────────────────────────── Acceptance
   System ─────────────────────────────────────────── System test
     Subsystem ─────────────────────────────── Item integration test
       Software item ─────────────────── Item test
         Component ─────────── Component integration test
           Unit ───────── Unit test
                   Code
```

**Black box, then white box.** Seen from its parent, an element is a black box: its
responsibility, the interfaces it provides and uses, and its design requirements. Decomposed, it
becomes a white box: its children, the interfaces among them, the data they own, and the
scenarios that show them working together. Settle an element's black box before opening it.

**Where it stops.** Architecture ends at components. Units get records only where the code and
its tests would not, on their own, tell a reader what the unit is for and what it guarantees:
an algorithm whose correctness is not evident, a unit with states, or a unit a requirement is
allocated to directly ([DEC-0012](../decisions/DEC-0012-units-get-records-where-code-and-tests-say-too-little.md)). Below that, the code and its
tests are facts.

### By aspect

The same questions are asked again at each level. The System has a context, a structure, data,
behavior, and a deployment, and so does each software item inside it. Records of each aspect
link to the elements they concern, so the aspects of one element can be gathered from its
neighborhood.

| Record | Links up to | Links beside |
| --- | --- | --- |
| Element | its parent | — |
| Interface | its provider and its users | the data items it carries |
| Data item | the element that owns it | the data items it relates to |
| Scenario | the use cases it realizes | the elements and externals its steps pass between |
| State machine | the element whose states it describes | — |
| Deployment node | its parent node | the elements it hosts |
| Design requirement | its record, and each requirement it satisfies | — |

A trace (`trace up from`, `trace down from`) follows up and down links. A neighborhood follows
every link.

### How requirements flow down

```
Intent:   CAP ← UC ← REQ
                      ↑ satisfies
Design:   EL System ── DR-SYS-…   ← satisfied by the requirements of anything it covers
             ↑ parent      ↑
          EL Software item ── DR-…   ← IF it provides, DA it owns, SM of it, SC through it
             ↑ parent      ↑
          EL Component ── DR-…
             ↑ parent      ↑
          EL Unit ── DR-…
```

A design requirement satisfies a requirement of intent, or a design requirement of a record
that **covers** its own. A record covers another when it is about an element the other is
about, or sits inside:

- an element is about itself; an interface, about the elements it joins; a data item, about its
  owner; a scenario, about the elements its steps pass between; a state machine, about its
  element; a deployment node, about the elements it hosts;
- a crosscutting concept covers the records in its scope, and a deployment node covers the
  nodes inside it.

So the extractor's requirement may satisfy one of the analysis service (its parent), of an interface
the analysis service provides, of data the analysis service owns, or of a crosscutting concept whose scope includes
the extractor; it may not satisfy one of a sibling. A requirement that nothing above asks for, but that
the decomposition needs, is **derived**. It says why, and the index lists it for review against
intent.

## The other elements of design

Elements form the tree. Everything else hangs off it.

- **Externals (`EX`)** are what the solution deals with but does not build: a person, another
  system, an organization. They hold no design requirements; the interfaces they use or provide
  do.
- **Interfaces (`IF`)** have one provider and one or more users, each an element or an external,
  and at least one an element. The kind says how they are used: `Call` (request and reply),
  `Message` (sent, not answered), `Stream` (continuous), `Data` (shared or exchanged as a whole),
  or `User` (used by a person). `Carries` names the data items that cross them. A free
  `## Definition` section holds what an interface control document would: operations,
  messages, formats, errors. Interface requirements are its design requirements.
- **Data items (`DA`)** are an `Entity` (has identity and a life of its own), a `Value` (no
  identity of its own), or a `Message` (exists only to cross an interface). Each has one owning
  element, its source of truth. A free `## Fields` section can hold its data dictionary.
- **Scenarios (`SC`)** are the runtime view: ordered steps, each from one party to another,
  naming the interface crossed. A step across an interface that does not join its two parties
  is an error. A step that names no interface is listed as a gap until one is recorded. A scenario realizes use cases, so it links the design straight back to intent.
- **State machines (`SM`)** give one element's states and the events that move it between them;
  `[*]` marks the start and the end.
- **Deployment nodes (`ND`)** are an `Environment` (such as production or a developer's
  machine), a `Node` within it (a machine, a device, a hosted service), or a `Runtime` on a node
  (a process, a container, an interpreter). Nodes host elements, usually software items; the
  index lists software items that no node hosts.
- **Crosscutting concepts (`CC`)** are rules or patterns that hold across a scope: error
  reporting, logging, security, naming. Their scope uses the terms decisions and policies use.
  Their design requirements are met by the records in that scope.
- **Views (`VW`)** map a scope from one viewpoint (next section).

## Views and maps

A view answers a stated concern by showing a chosen part of the design from one viewpoint. Its
map is YAML, written by `python -m tools.requirements index` from the records, between two
markers in the view's record. `check` reports a map that is missing or no longer matches the
records ([DEC-0013](../decisions/DEC-0013-views-are-yaml-maps-written-from-the-records.md)).

| Viewpoint | The map holds |
| --- | --- |
| Context | `inside`: the elements in scope, as black boxes. `outside`: the parties beyond them that an interface joins. `crossings`: each interface across the boundary, with its provider and users, an inside party shown as the box that holds it. |
| Structure | `elements`: the elements in scope, each with its `parts`. `externals`: the externals in scope. `interfaces`: each interface between them, each end shown as the nearest element in the map that holds it. |
| Data | `owners`: each element that owns data in scope, with its data items and what each `relates` to. |
| Deployment | `nodes`: the nodes in scope, each with the `nodes` inside it and the elements it `hosts`. |
| Traceability | `intent`: each requirement of intent in scope, with the design requirements that satisfy it and theirs in turn. `standalone`: the design requirements in scope that satisfy nothing in scope. |

A structure view of the System, for example:

```yaml
elements:
  EL-SYS:
    title: Transcript analyzer
    level: System
    parts:
      EL-WEB:
        title: Web app
        level: Software item
      EL-SVC:
        title: Analysis service
        level: Software item
        technology: Python
        parts:
          EL-EXT:
            title: Extractor
            level: Component
externals:
  EX-RES:
    title: Researcher
    kind: Person
interfaces:
  IF-AN:
    title: Analysis requests
    kind: Call
    provider: EL-SVC
    users: [EL-WEB]
```

A scenario's steps and a state machine's transitions are already a map of their behavior, so
they carry none.

Scope a view to its concern. A view of the whole design is long and answers nothing in
particular. Use a structure view of one software item for its white box, and a context view of
the System for newcomers.

A drawing in a design record (diagram source or an image) is flagged by
[POL-0007](../policies/POL-0007-views-are-produced-from-the-records.md). A drawing is a second
copy of facts the records hold, and nothing would tell when it drifts. If a picture is worth
having, record what it shows and let a view map it. If no record kind holds what it shows, keep
the prose.

## Order of work

1. **Context.** Write the System element, the externals, and the interfaces across the boundary.
   Add a context view.
2. **System requirements.** Give the System design requirements that satisfy intent.
3. **Decompose.** Divide the System into software items (and subsystems, if it is large), with
   the interfaces between them. Give each its design requirements, satisfying the System's. Add a
   structure view.
4. **Information.** Record the data items and their owners, and name what each interface
   carries. Add a data view.
5. **Behavior.** Write scenarios for the main use cases and state machines where state matters.
   Record any interface a scenario shows is missing.
6. **Deployment.** Record the environments, their nodes, and what each hosts. Add a deployment
   view.
7. **Crosscutting concepts.** Record the rules that hold across parts, with their scopes.
8. **Go down a level.** Repeat steps 3 to 5 inside each software item for its components, then
   for the units that need records.
9. **Throughout**, record each choice as a decision that applies to the items it shapes. Keep
   `python -m tools.requirements check` clean, review the derived requirements, and watch
   "Intent not yet met" shrink.

## Format

One record per file, `<PREFIX>-<CODE>-<slug>.md`, the slug made from the title. A code is
capital letters and digits, and belongs to one record of any kind: `EL-IDX` and `DA-IDX` cannot
both exist. The fields come first, then `##` sections. Fields shown in parentheses are optional.

```markdown
# EL-SYS Transcript analyzer

- **Level:** System | Subsystem | Software item | Component | Unit
- **Parent:** EL-…                     (every level but System)
- **Technology:** …                    (optional: language, framework, product)
- **Responsibility:** Turn conversation transcripts into structured, cited findings.

## Overview                            (free sections: overview, allocation, detail)

## DR-SYS-001 Keep the original

The transcript analyzer shall keep each submitted transcript exactly as it arrived.

- **Satisfies:** REQ-01.1.2             (requirements of intent, or of a record that covers this one)
- **Derived:** Why it is needed though nothing above asks for it.   (instead of Satisfies)
- **Rationale:** Why.                  (optional)
- **Verification:** Inspection | Analysis | Demonstration | Test
- **Acceptance:** A stored transcript matches its upload byte for byte.
- **Status:** retired                  (optional)
```

The other kinds have the same shape: a heading, fields, then sections. Design requirements
follow the format above in every kind but externals and views.

```markdown
# EL-SVC Analysis service

- **Level:** Software item
- **Parent:** EL-SYS
- **Technology:** Python
- **Responsibility:** Analyze transcripts and serve what was found.
```

```markdown
# EX-RES Researcher

- **Kind:** Person | System | Organization
- **Role:** Uploads transcripts and reviews what was found.
```

```markdown
# IF-AN Analysis requests

- **Kind:** Call | Message | Stream | Data | User
- **Provided by:** EL-SVC
- **Used by:** EL-WEB
- **Carries:** DA-TR                  (optional)
- **Technology:** HTTPS            (optional)
- **Responsibility:** Submit a transcript for analysis and fetch the results.

## Definition                          (optional: operations, messages, formats, errors)

## DR-AN-001 Return a job to follow

An analysis request shall return a job the caller can follow rather than wait for the analysis.

- **Satisfies:** DR-SVC-001
- **Verification:** Inspection
- **Acceptance:** A request for a long transcript returns before its analysis ends.
```

```markdown
# DA-TR Transcript

- **Kind:** Entity | Value | Message
- **Owner:** EL-SVC
- **Relates to:** DA-TURN             (optional)
- **Meaning:** A conversation as text, with its turns and speakers.

## Fields                              (optional: the data dictionary)
```

```markdown
# SC-UP Analyze an uploaded transcript

- **Realizes:** UC-01.1              (optional: the use cases it realizes)
- **Purpose:** Show how an upload becomes findings.

## Steps

1. EX-RES → EL-WEB: uploads a transcript (IF-UI)
2. EL-WEB → EL-SVC: submits it for analysis (IF-AN)
3. EL-SVC → EL-EXT: extracts claims turn by turn
4. EL-EXT → EX-LLM: asks for candidate claims (IF-LLM)
```

```markdown
# SM-JOB Analysis job

- **Of:** EL-SVC
- **Purpose:** Show what an analysis job goes through.

## Transitions

- [*] → Queued
- Queued → Running: picked up
- Running → Done: every turn read
- Running → Failed: provider error
```

```markdown
# ND-HOST Application host

- **Kind:** Environment | Node | Runtime
- **Parent:** ND-PROD                  (not on an Environment)
- **Hosts:** EL-WEB, EL-SVC             (optional; not on an Environment)
- **Technology:** Linux          (optional)
- **Responsibility:** Run the web app and the service.
```

```markdown
# CC-CITE Citation

- **Applies to:** trace down from EL-SVC
- **Purpose:** Every finding points to the words it came from.
```

```markdown
# VW-STR Building blocks

- **Viewpoint:** Context | Structure | Data | Deployment | Traceability
- **Applies to:** trace down from EL-SYS; EX-RES, EX-LLM
- **Concern:** What the analyzer is made of, and how its parts depend on one another.
```

Views get a `## Map` section from `python -m tools.requirements index`, between markers that say
not to edit it. No other kind carries one.

## Rules

`python -m tools.requirements check` reports these as errors:

- a file in this folder that is not a record of a known kind, or whose name does not match its
  heading;
- a missing required field, an unknown field, or a value not among those allowed;
- a field naming an item that does not exist, or an item of the wrong kind, such as an external
  as an element's parent;
- a code used by two records; more than one System; a System with a parent, or any other element
  without one;
- an element inside one of a lower level, or a node inside one of a lower kind; parents that form
  a cycle;
- an interface whose provider also uses it, or that joins no element;
- a scenario step not written `N. FROM → TO: what passes (IF-CODE)`, between anything other
  than elements and externals, or across an interface that does not join its two parties;
- a state machine with no transitions, or a transition not written `- STATE → STATE: event`;
- a design requirement in an external or a view; one without one "shall", `Verification`, or
  `Acceptance`; one with both `Satisfies` and `Derived`; one that satisfies something other than
  a requirement;
- a map in any record but a view;
- a view's map, or `INDEX.md`, that is missing or out of date.

These policies warn ([the policy index](../policies/INDEX.md)):

- [POL-0003](../policies/POL-0003-needs-are-stated-as-requirements.md): a need stated in a
  design record's prose instead of a design requirement;
- [POL-0005](../policies/POL-0005-design-requirements-trace-up.md): a design requirement that
  traces to nothing, or satisfies one of a record that does not cover its own;
- [POL-0007](../policies/POL-0007-views-are-produced-from-the-records.md): a drawing made by
  hand.

**IDs are permanent.** Retire a design requirement with `Status: retired`; never renumber.

**Design may name technologies**; intent may not. A choice among them gets a decision record.

## Sources

The levels, aspects, and views follow established, general practice:

- [ISO/IEC/IEEE 42010](https://en.wikipedia.org/wiki/IEEE_1471): views, viewpoints, and
  correspondence between views.
- [arc42](https://arc42.org/overview): context, building blocks, runtime, deployment,
  crosscutting concepts, and decisions.
- [The C4 model](https://c4model.com): context, containers, components, and code.
- [Documenting Software Architectures: Views and Beyond (SEI)](https://www.sei.cmu.edu/documents/731/2004_005_001_14387.pdf):
  module, component-and-connector, and allocation viewtypes.
- [Kruchten's 4+1 view model](https://en.wikipedia.org/wiki/4%2B1_architectural_view_model).
- [The V-model](https://en.wikipedia.org/wiki/V-model_(software_development)): each level of
  design paired with a level of test.
- The NASA Systems Engineering Handbook on
  [logical decomposition](https://www.nasa.gov/seh/4-3-logical-decomposition) and
  [interface management](https://www.nasa.gov/seh/6-3-interface-management): requirements
  decomposed level by level, each derived requirement checked against its parent.
- [ISO/IEC/IEEE 15288](https://en.wikipedia.org/wiki/ISO/IEC_15288): architecture definition
  and design definition as separate processes.
- [ISO/IEC/IEEE 29148](https://reqview-homepage.netlify.app/doc/iso-iec-ieee-29148-templates):
  verification by inspection, analysis, demonstration, or test.
- The SEBoK on [logical](https://sebokwiki.org/wiki/Logical_Architecture) and
  [physical](https://sebokwiki.org/wiki/Physical_Architecture) architecture.
