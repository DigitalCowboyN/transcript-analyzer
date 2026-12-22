# VW-INWEB Inside the web app

- **Viewpoint:** Structure
- **Applies to:** trace down from EL-WEB; EL-API, EX-RES, EX-REV, EX-MEMBER, EX-LEAD, EX-OWNER, EX-STAKE
- **Concern:** Which part of the app serves whom.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-API:
    title: Front door
    level: Component
    technology: "HTTP, JSON (DEC-0022, proposed)"
  EL-WEB:
    title: Web app
    level: Software item
    technology: "TypeScript, React (DEC-0019, proposed)"
    parts:
      EL-WASK:
        title: Ask and search
        level: Component
      EL-WDESK:
        title: Review desk
        level: Component
      EL-WFIND:
        title: Findings board
        level: Component
      EL-WFIX:
        title: Correction editor
        level: Component
      EL-WLENS:
        title: Lens editor
        level: Component
      EL-WLIB:
        title: Library
        level: Component
      EL-WLIVE:
        title: Live updates
        level: Component
      EL-WOWN:
        title: Owner console
        level: Component
      EL-WREAD:
        title: Reader
        level: Component
      EL-WSHARE:
        title: Sharing desk
        level: Component
      EL-WTEAM:
        title: Team console
        level: Component
externals:
  EX-LEAD:
    title: Team lead
    kind: Person
  EX-MEMBER:
    title: Team member
    kind: Person
  EX-OWNER:
    title: Owner
    kind: Person
  EX-RES:
    title: Researcher
    kind: Person
  EX-REV:
    title: Reviewer
    kind: Person
  EX-STAKE:
    title: Stakeholder
    kind: Person
interfaces:
  IF-APP:
    title: Application requests
    kind: Call
    provider: EL-API
    users: [EL-WEB]
  IF-LIVE:
    title: Live changes
    kind: Stream
    provider: EL-API
    users: [EL-WLIVE]
  IF-MARKED:
    title: Correct what is marked
    kind: Call
    provider: EL-WFIX
    users: [EL-WREAD, EL-WFIND, EL-WDESK]
  IF-ONSCREEN:
    title: Changes for what is on screen
    kind: Stream
    provider: EL-WLIVE
    users: [EL-WLIB, EL-WREAD, EL-WFIND, EL-WDESK]
  IF-OPENAT:
    title: Open at a place
    kind: Call
    provider: EL-WREAD
    users: [EL-WFIND, EL-WDESK, EL-WASK, EL-WLIB]
  IF-READ:
    title: Shared reading page
    kind: User
    provider: EL-WEB
    users: [EX-STAKE]
  IF-UI:
    title: Web app
    kind: User
    provider: EL-WEB
    users: [EX-RES, EX-REV, EX-MEMBER, EX-LEAD, EX-OWNER]
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-API:
    title: Front door
    level: Component
    technology: "HTTP, JSON (DEC-0022, proposed)"
  EL-WEB:
    title: Web app
    level: Software item
    technology: "TypeScript, React (DEC-0019, proposed)"
    parts:
      EL-WASK:
        title: Ask and search
        level: Component
      EL-WDESK:
        title: Review desk
        level: Component
      EL-WFIND:
        title: Findings board
        level: Component
      EL-WFIX:
        title: Correction editor
        level: Component
      EL-WLENS:
        title: Lens editor
        level: Component
      EL-WLIB:
        title: Library
        level: Component
      EL-WLIVE:
        title: Live updates
        level: Component
      EL-WOWN:
        title: Owner console
        level: Component
      EL-WREAD:
        title: Reader
        level: Component
      EL-WSHARE:
        title: Sharing desk
        level: Component
      EL-WTEAM:
        title: Team console
        level: Component
externals:
  EX-LEAD:
    title: Team lead
    kind: Person
  EX-MEMBER:
    title: Team member
    kind: Person
  EX-OWNER:
    title: Owner
    kind: Person
  EX-RES:
    title: Researcher
    kind: Person
  EX-REV:
    title: Reviewer
    kind: Person
  EX-STAKE:
    title: Stakeholder
    kind: Person
interfaces:
  IF-APP:
    title: Application requests
    kind: Call
    provider: EL-API
    users: [EL-WEB]
  IF-LIVE:
    title: Live changes
    kind: Stream
    provider: EL-API
    users: [EL-WLIVE]
  IF-MARKED:
    title: Correct what is marked
    kind: Call
    provider: EL-WFIX
    users: [EL-WDESK, EL-WFIND, EL-WREAD]
  IF-ONSCREEN:
    title: Changes for what is on screen
    kind: Stream
    provider: EL-WLIVE
    users: [EL-WDESK, EL-WFIND, EL-WLIB, EL-WREAD]
  IF-OPENAT:
    title: Open at a place
    kind: Call
    provider: EL-WREAD
    users: [EL-WASK, EL-WDESK, EL-WFIND, EL-WLIB]
  IF-READ:
    title: Shared reading page
    kind: User
    provider: EL-WEB
    users: [EX-STAKE]
  IF-UI:
    title: Web app
    kind: User
    provider: EL-WEB
    users: [EX-LEAD, EX-MEMBER, EX-OWNER, EX-RES, EX-REV]
```
<!-- end map -->
