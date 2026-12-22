# VW-CONTEXT The system and what lies around it

- **Viewpoint:** Context
- **Applies to:** EL-SYS
- **Concern:** Who and what the analyzer deals with, and what crosses its boundary.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
inside:
  EL-SYS:
    title: Transcript analyzer
    level: System
outside:
  EX-AI:
    title: Outside analysis service
    kind: System
  EX-RES:
    title: Researcher
    kind: Person
  EX-STAKE:
    title: Stakeholder
    kind: Person
  EX-TOOL:
    title: Connected tool
    kind: System
  EX-VAULT:
    title: Backup storage
    kind: System
  EX-OWNER:
    title: Owner
    kind: Person
  EX-AUDIO:
    title: Audio project
    kind: System
  EX-IDP:
    title: Identity provider
    kind: System
  EX-MAIL:
    title: Mail service
    kind: System
  EX-CODE:
    title: Code host
    kind: System
  EX-REV:
    title: Reviewer
    kind: Person
  EX-MEMBER:
    title: Team member
    kind: Person
  EX-LEAD:
    title: Team lead
    kind: Person
crossings:
  IF-AIP:
    title: "Outside analysis, production"
    kind: Call
    provider: EX-AI
    users: [EL-SYS]
  IF-AIT:
    title: "Outside analysis, testing"
    kind: Call
    provider: EX-AI
    users: [EL-SYS]
  IF-BUNDLE:
    title: Export bundle
    kind: Data
    provider: EL-SYS
    users: [EX-RES, EX-STAKE, EX-TOOL]
  IF-COPY:
    title: Backup copies
    kind: Data
    provider: EX-VAULT
    users: [EL-SYS]
  IF-EVALCMD:
    title: Evaluation commands
    kind: User
    provider: EL-SYS
    users: [EX-OWNER]
  IF-HAND:
    title: Transcript hand-off
    kind: Call
    provider: EL-SYS
    users: [EX-AUDIO, EX-TOOL]
  IF-HOOK:
    title: Change notices to tools
    kind: Message
    provider: EL-SYS
    users: [EX-TOOL]
  IF-INSTALL:
    title: Installation and settings
    kind: User
    provider: EL-SYS
    users: [EX-OWNER]
  IF-LOGIN:
    title: Sign-in
    kind: Call
    provider: EX-IDP
    users: [EL-SYS]
  IF-READ:
    title: Shared reading page
    kind: User
    provider: EL-SYS
    users: [EX-STAKE]
  IF-SEND:
    title: Outgoing messages
    kind: Message
    provider: EX-MAIL
    users: [EL-SYS]
  IF-TOOLS:
    title: Findings for tools
    kind: Call
    provider: EL-SYS
    users: [EX-TOOL]
  IF-TRIG:
    title: Run trigger
    kind: Call
    provider: EL-SYS
    users: [EX-CODE]
  IF-UI:
    title: Web app
    kind: User
    provider: EL-SYS
    users: [EX-RES, EX-REV, EX-MEMBER, EX-LEAD, EX-OWNER]
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
inside:
  EL-SYS:
    title: Transcript analyzer
    level: System
outside:
  EX-AI:
    title: Outside analysis service
    kind: System
  EX-RES:
    title: Researcher
    kind: Person
  EX-STAKE:
    title: Stakeholder
    kind: Person
  EX-TOOL:
    title: Connected tool
    kind: System
  EX-VAULT:
    title: Backup storage
    kind: System
  EX-OWNER:
    title: Owner
    kind: Person
  EX-AUDIO:
    title: Audio project
    kind: System
  EX-IDP:
    title: Identity provider
    kind: System
  EX-MAIL:
    title: Mail service
    kind: System
  EX-CODE:
    title: Code host
    kind: System
  EX-LEAD:
    title: Team lead
    kind: Person
  EX-MEMBER:
    title: Team member
    kind: Person
  EX-REV:
    title: Reviewer
    kind: Person
crossings:
  IF-AIP:
    title: "Outside analysis, production"
    kind: Call
    provider: EX-AI
    users: [EL-SYS]
  IF-AIT:
    title: "Outside analysis, testing"
    kind: Call
    provider: EX-AI
    users: [EL-SYS]
  IF-BUNDLE:
    title: Export bundle
    kind: Data
    provider: EL-SYS
    users: [EX-RES, EX-STAKE, EX-TOOL]
  IF-COPY:
    title: Backup copies
    kind: Data
    provider: EX-VAULT
    users: [EL-SYS]
  IF-EVALCMD:
    title: Evaluation commands
    kind: User
    provider: EL-SYS
    users: [EX-OWNER]
  IF-HAND:
    title: Transcript hand-off
    kind: Call
    provider: EL-SYS
    users: [EX-AUDIO, EX-TOOL]
  IF-HOOK:
    title: Change notices to tools
    kind: Message
    provider: EL-SYS
    users: [EX-TOOL]
  IF-INSTALL:
    title: Installation and settings
    kind: User
    provider: EL-SYS
    users: [EX-OWNER]
  IF-LOGIN:
    title: Sign-in
    kind: Call
    provider: EX-IDP
    users: [EL-SYS]
  IF-READ:
    title: Shared reading page
    kind: User
    provider: EL-SYS
    users: [EX-STAKE]
  IF-SEND:
    title: Outgoing messages
    kind: Message
    provider: EX-MAIL
    users: [EL-SYS]
  IF-TOOLS:
    title: Findings for tools
    kind: Call
    provider: EL-SYS
    users: [EX-TOOL]
  IF-TRIG:
    title: Run trigger
    kind: Call
    provider: EL-SYS
    users: [EX-CODE]
  IF-UI:
    title: Web app
    kind: User
    provider: EL-SYS
    users: [EX-LEAD, EX-MEMBER, EX-OWNER, EX-RES, EX-REV]
```
<!-- end map -->
