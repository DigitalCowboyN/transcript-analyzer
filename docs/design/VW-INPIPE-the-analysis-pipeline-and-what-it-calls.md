# VW-INPIPE The analysis pipeline and what it calls

- **Viewpoint:** Structure
- **Applies to:** trace down from EL-PIPE; trace down from EL-REACH; EL-STEPS; EL-CORR, EL-ASK, EL-LANG, EL-STORE, EX-AI
- **Concern:** What stands between a transcript and its findings.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
elements:
  EL-ASK:
    title: Question answerer
    level: Component
  EL-CORR:
    title: Correction keeper
    level: Component
  EL-LANG:
    title: Language plugin
    level: Software item
    technology: A folder of text and JSON files (DEC-0028)
  EL-PIPE:
    title: Analysis pipeline
    level: Component
    parts:
      EL-CONF:
        title: Confidence scorer
        level: Component
      EL-EN:
        title: English
        level: Component
        technology: A folder of text and JSON files (DEC-0028)
      EL-EXT:
        title: Extractor
        level: Component
        parts:
          EL-DATE:
            title: Relative date resolver
            level: Unit
      EL-GROUND:
        title: Evidence checker
        level: Component
        parts:
          EL-QUOTE:
            title: Quote matcher
            level: Unit
      EL-INTAKE:
        title: Intake
        level: Component
      EL-JOIN:
        title: Joiner
        level: Component
      EL-JUDGE:
        title: Judge
        level: Component
      EL-LENS:
        title: Analysis library
        level: Component
      EL-MEANING:
        title: Meaning reader
        level: Component
      EL-NAMES:
        title: Name grouper
        level: Component
      EL-PACKS:
        title: Language shelf
        level: Component
      EL-PLAN:
        title: Reading planner
        level: Component
      EL-ROUTE:
        title: Language router
        level: Component
      EL-SECOND:
        title: Second reader
        level: Component
      EL-SPEAK:
        title: Speaker resolver
        level: Component
      EL-STRUCT:
        title: Structurer
        level: Component
        parts:
          EL-SPLIT:
            title: Statement splitter
            level: Unit
          EL-TURN:
            title: Turn splitter
            level: Unit
      EL-SURVEY:
        title: Surveyor
        level: Component
      EL-TOPIC:
        title: Topic marker
        level: Component
  EL-REACH:
    title: Outside work
    level: Component
    parts:
      EL-COST:
        title: Cost keeper
        level: Component
      EL-GATE:
        title: Outside service gateway
        level: Component
      EL-METHOD:
        title: Method register
        level: Component
  EL-STEPS:
    title: Job runner
    level: Component
  EL-STORE:
    title: Store
    level: Software item
    technology: "Rattle (DEC-0018), files (DEC-0017)"
externals:
  EX-AI:
    title: Outside analysis service
    kind: System
interfaces:
  IF-AIP:
    title: "Outside analysis, production"
    kind: Call
    provider: EX-AI
    users: [EL-GATE]
  IF-AIT:
    title: "Outside analysis, testing"
    kind: Call
    provider: EX-AI
    users: [EL-GATE]
  IF-BUDGET:
    title: Cost questions
    kind: Call
    provider: EL-COST
    users: [EL-GATE, EL-STEPS]
  IF-BUILTIN:
    title: English pack
    kind: Data
    provider: EL-EN
    users: [EL-PACKS]
  IF-CHOOSE:
    title: Questions of judgment
    kind: Call
    provider: EL-JUDGE
    users: [EL-MEANING, EL-SURVEY]
  IF-CUT:
    title: Turn splitting
    kind: Call
    provider: EL-TURN
    users: [EL-SPEAK]
  IF-FORMS:
    title: Name grouping
    kind: Call
    provider: EL-NAMES
    users: [EL-EXT]
  IF-JOBQ:
    title: Work hand-out
    kind: Call
    provider: EL-STORE
    users: [EL-INTAKE, EL-STEPS]
  IF-LANGS:
    title: Languages at hand
    kind: Call
    provider: EL-PACKS
    users: [EL-EXT, EL-GROUND, EL-MEANING, EL-ROUTE, EL-SPEAK, EL-STRUCT]
  IF-LENSES:
    title: Analysis catalog
    kind: Call
    provider: EL-LENS
    users: [EL-EXT, EL-STEPS, EL-SURVEY]
  IF-METHODS:
    title: Method questions
    kind: Call
    provider: EL-METHOD
    users: [EL-CONF, EL-GATE, EL-JUDGE, EL-MEANING, EL-PLAN, EL-SPEAK, EL-STEPS, EL-SURVEY, EL-TOPIC]
  IF-OUTSIDE:
    title: Outside work
    kind: Call
    provider: EL-GATE
    users: [EL-EXT, EL-JOIN, EL-JUDGE, EL-LENS, EL-MEANING, EL-SECOND, EL-SPEAK, EL-SURVEY, EL-TOPIC]
  IF-PLUGIN:
    title: Language pack
    kind: Data
    provider: EL-LANG
    users: [EL-PACKS]
  IF-PROOF:
    title: Evidence check
    kind: Call
    provider: EL-GROUND
    users: [EL-ASK, EL-CORR]
  IF-STEP:
    title: Pipeline step
    kind: Call
    provider: EL-PIPE
    users: [EL-STEPS]
```
<!-- end map -->
