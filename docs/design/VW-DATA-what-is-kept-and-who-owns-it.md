# VW-DATA What is kept and who owns it

- **Viewpoint:** Data
- **Applies to:** trace down from EL-SYS
- **Concern:** Which component is answerable for each data item, and how the items relate.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
owners:
  EL-SIGNIN:
    title: Sign-in keeper
    data:
      DA-ACCT:
        title: Account
        kind: Entity
        relates: [DA-SPACE]
  EL-GOLD:
    title: Reference set
    data:
      DA-ANSREF:
        title: Reference answer
        kind: Entity
        relates: [DA-PLACE]
  EL-ASK:
    title: Question answerer
    data:
      DA-ANSWER:
        title: Answer
        kind: Message
        relates: [DA-EVID]
  EL-SCORER:
    title: Scorer
    data:
      DA-CARD:
        title: Scorecard
        kind: Entity
        relates: [DA-METHV, DA-ANSREF]
  EL-CORR:
    title: Correction keeper
    data:
      DA-CHG:
        title: Change entry
        kind: Entity
        relates: [DA-FIX, DA-ACCT]
      DA-FIX:
        title: Correction
        kind: Entity
        relates: [DA-PLACE, DA-CHG, DA-FINDING]
  EL-INTAKE:
    title: Intake
    data:
      DA-CONV:
        title: Conversation
        kind: Entity
        relates: [DA-PROJ, DA-ORIG, DA-PERMIT, DA-SPKR]
      DA-HANDDOC:
        title: Hand-off document
        kind: Message
        relates: [DA-CONV, DA-ORIG]
      DA-ORIG:
        title: Original
        kind: Entity
        relates: [DA-CONV]
  EL-GROUND:
    title: Evidence checker
    data:
      DA-EVID:
        title: Evidence
        kind: Value
        relates: [DA-PLACE, DA-TRN]
      DA-PLACE:
        title: Place
        kind: Value
        relates: [DA-ORIG]
  EL-EXPORT:
    title: Exporter
    data:
      DA-EXPDOC:
        title: Export document
        kind: Message
        relates: [DA-CONV, DA-FINDING, DA-THEMES]
  EL-EXT:
    title: Extractor
    data:
      DA-FINDING:
        title: Finding
        kind: Entity
        relates: [DA-LENSDEF, DA-EVID, DA-SPKR, DA-RUN]
  EL-REMOVE:
    title: Remover
    data:
      DA-GONE:
        title: Removal record
        kind: Entity
        relates: [DA-ACCT]
  EL-LANG:
    title: Language plugin
    data:
      DA-LANGPK:
        title: Language pack
        kind: Entity
        relates: [DA-ANSREF]
  EL-LENS:
    title: Lens library
    data:
      DA-LENSDEF:
        title: Lens
        kind: Entity
        relates: [DA-SPACE]
  EL-LOOKS:
    title: Access recorder
    data:
      DA-LOOK:
        title: Access entry
        kind: Entity
        relates: [DA-ACCT, DA-PROJ]
  EL-METHOD:
    title: Method register
    data:
      DA-METHV:
        title: Method version
        kind: Entity
        relates: [DA-CARD]
  EL-OUTBOX:
    title: Record of what happened
    data:
      DA-NEWS:
        title: Notice
        kind: Message
        relates: [DA-RUN, DA-FIX]
  EL-USES:
    title: Permitted-use guard
    data:
      DA-PERMIT:
        title: Permitted uses
        kind: Value
        relates: [DA-CONV]
  EL-RUNNER:
    title: Reference runner
    data:
      DA-PREDDOC:
        title: Prediction file
        kind: Message
        relates: [DA-ANSREF]
  EL-TEAMS:
    title: Spaces and teams
    data:
      DA-PROJ:
        title: Project
        kind: Entity
        relates: [DA-SPACE, DA-CONV]
      DA-SPACE:
        title: Space
        kind: Entity
        relates: [DA-ACCT, DA-PROJ, DA-LENSDEF]
  EL-TALK:
    title: Discussion notes
    data:
      DA-REMARK:
        title: Discussion note
        kind: Entity
        relates: [DA-PLACE, DA-ACCT]
  EL-STEPS:
    title: Job runner
    data:
      DA-RUN:
        title: Run
        kind: Entity
        relates: [DA-CONV, DA-LENSDEF, DA-METHV]
  EL-TOPIC:
    title: Topic marker
    data:
      DA-SEG:
        title: Topic
        kind: Entity
        relates: [DA-TRN]
  EL-GATE:
    title: Outside service gateway
    data:
      DA-SERVICE:
        title: Approved service
        kind: Entity
        relates: [DA-SPEND]
  EL-SHARE:
    title: Shared readings
    data:
      DA-SHARED:
        title: Shared reading
        kind: Entity
        relates: [DA-FINDING, DA-ACCT]
  EL-COST:
    title: Cost keeper
    data:
      DA-SPEND:
        title: Use record
        kind: Entity
        relates: [DA-RUN, DA-SERVICE]
  EL-SPEAK:
    title: Speaker resolver
    data:
      DA-SPKR:
        title: Speaker
        kind: Entity
        relates: [DA-CONV]
  EL-THEME:
    title: Theme builder
    data:
      DA-THEMES:
        title: Theme
        kind: Entity
        relates: [DA-FINDING, DA-PROJ]
  EL-TURN:
    title: Turn splitter
    data:
      DA-TRN:
        title: Turn
        kind: Entity
        relates: [DA-PLACE, DA-SPKR]
  EL-IDENT:
    title: Identity linker
    data:
      DA-WHO:
        title: Identity
        kind: Entity
        relates: [DA-SPKR, DA-FINDING, DA-PROJ]
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
owners:
  EL-SIGNIN:
    title: Sign-in keeper
    data:
      DA-ACCT:
        title: Account
        kind: Entity
        relates: [DA-SPACE]
  EL-GOLD:
    title: Reference set
    data:
      DA-ANSREF:
        title: Reference answer
        kind: Entity
        relates: [DA-PLACE]
  EL-ASK:
    title: Question answerer
    data:
      DA-ANSWER:
        title: Answer
        kind: Message
        relates: [DA-EVID]
  EL-SCORER:
    title: Scorer
    data:
      DA-CARD:
        title: Scorecard
        kind: Entity
        relates: [DA-METHV, DA-ANSREF]
  EL-CORR:
    title: Correction keeper
    data:
      DA-CHG:
        title: Change entry
        kind: Entity
        relates: [DA-FIX, DA-ACCT]
      DA-FIX:
        title: Correction
        kind: Entity
        relates: [DA-PLACE, DA-CHG, DA-FINDING]
  EL-INTAKE:
    title: Intake
    data:
      DA-CONV:
        title: Conversation
        kind: Entity
        relates: [DA-PROJ, DA-ORIG, DA-PERMIT, DA-SPKR]
      DA-HANDDOC:
        title: Hand-off document
        kind: Message
        relates: [DA-CONV, DA-ORIG]
      DA-ORIG:
        title: Original
        kind: Entity
        relates: [DA-CONV]
  EL-GROUND:
    title: Evidence checker
    data:
      DA-EVID:
        title: Evidence
        kind: Value
        relates: [DA-PLACE, DA-TRN]
      DA-PLACE:
        title: Place
        kind: Value
        relates: [DA-ORIG]
  EL-EXPORT:
    title: Exporter
    data:
      DA-EXPDOC:
        title: Export document
        kind: Message
        relates: [DA-CONV, DA-FINDING, DA-THEMES]
  EL-EXT:
    title: Extractor
    data:
      DA-FINDING:
        title: Finding
        kind: Entity
        relates: [DA-LENSDEF, DA-EVID, DA-SPKR, DA-RUN]
  EL-REMOVE:
    title: Remover
    data:
      DA-GONE:
        title: Removal record
        kind: Entity
        relates: [DA-ACCT]
  EL-LANG:
    title: Language plugin
    data:
      DA-LANGPK:
        title: Language pack
        kind: Entity
        relates: [DA-ANSREF]
  EL-LENS:
    title: Lens library
    data:
      DA-LENSDEF:
        title: Lens
        kind: Entity
        relates: [DA-SPACE]
  EL-LOOKS:
    title: Access recorder
    data:
      DA-LOOK:
        title: Access entry
        kind: Entity
        relates: [DA-ACCT, DA-PROJ]
  EL-METHOD:
    title: Method register
    data:
      DA-METHV:
        title: Method version
        kind: Entity
        relates: [DA-CARD]
  EL-OUTBOX:
    title: Record of what happened
    data:
      DA-NEWS:
        title: Notice
        kind: Message
        relates: [DA-RUN, DA-FIX]
  EL-USES:
    title: Permitted-use guard
    data:
      DA-PERMIT:
        title: Permitted uses
        kind: Value
        relates: [DA-CONV]
  EL-RUNNER:
    title: Reference runner
    data:
      DA-PREDDOC:
        title: Prediction file
        kind: Message
        relates: [DA-ANSREF]
  EL-TEAMS:
    title: Spaces and teams
    data:
      DA-PROJ:
        title: Project
        kind: Entity
        relates: [DA-SPACE, DA-CONV]
      DA-SPACE:
        title: Space
        kind: Entity
        relates: [DA-ACCT, DA-PROJ, DA-LENSDEF]
  EL-TALK:
    title: Discussion notes
    data:
      DA-REMARK:
        title: Discussion note
        kind: Entity
        relates: [DA-PLACE, DA-ACCT]
  EL-STEPS:
    title: Job runner
    data:
      DA-RUN:
        title: Run
        kind: Entity
        relates: [DA-CONV, DA-LENSDEF, DA-METHV]
  EL-TOPIC:
    title: Topic marker
    data:
      DA-SEG:
        title: Topic
        kind: Entity
        relates: [DA-TRN]
  EL-GATE:
    title: Outside service gateway
    data:
      DA-SERVICE:
        title: Approved service
        kind: Entity
        relates: [DA-SPEND]
  EL-SHARE:
    title: Shared readings
    data:
      DA-SHARED:
        title: Shared reading
        kind: Entity
        relates: [DA-FINDING, DA-ACCT]
  EL-COST:
    title: Cost keeper
    data:
      DA-SPEND:
        title: Use record
        kind: Entity
        relates: [DA-RUN, DA-SERVICE]
  EL-SPEAK:
    title: Speaker resolver
    data:
      DA-SPKR:
        title: Speaker
        kind: Entity
        relates: [DA-CONV]
  EL-THEME:
    title: Theme builder
    data:
      DA-THEMES:
        title: Theme
        kind: Entity
        relates: [DA-FINDING, DA-PROJ]
  EL-TURN:
    title: Turn splitter
    data:
      DA-TRN:
        title: Turn
        kind: Entity
        relates: [DA-PLACE, DA-SPKR]
  EL-IDENT:
    title: Identity linker
    data:
      DA-WHO:
        title: Identity
        kind: Entity
        relates: [DA-SPKR, DA-FINDING, DA-PROJ]
```
<!-- end map -->
