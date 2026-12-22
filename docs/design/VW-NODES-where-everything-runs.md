# VW-NODES Where everything runs

- **Viewpoint:** Deployment
- **Applies to:** trace down from ND-PROD; trace down from ND-TESTENV; trace down from ND-DEVENV
- **Concern:** Which machines and processes the system needs, in production, testing, and development.

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
nodes:
  ND-DEVENV:
    title: Development
    kind: Environment
    technology: "Containers (DEC-0027, proposed)"
    nodes:
      ND-DEVNODE:
        title: "Developer's machine"
        kind: Node
        technology: "Containers (DEC-0027, proposed)"
        hosts:
          EL-SVC: Analysis service
          EL-LANG: Language plugin
          EL-STORE: Store
          EL-EVAL: Evaluation tool
          EL-WEB: Web app
  ND-PROD:
    title: Production
    kind: Environment
    technology: "Containers (DEC-0027, proposed)"
    nodes:
      ND-BROWSER:
        title: "Person's browser"
        kind: Node
        technology: Current desktop and mobile browsers
        hosts:
          EL-WEB: Web app
      ND-HOST:
        title: Application host
        kind: Node
        technology: "Linux, containers (DEC-0027, proposed)"
        nodes:
          ND-EVALRT:
            title: Evaluation run
            kind: Runtime
            technology: "Python (DEC-0018, proposed)"
            hosts:
              EL-EVAL: Evaluation tool
          ND-REQRT:
            title: Request process
            kind: Runtime
            technology: "Python (DEC-0018, proposed)"
            hosts:
              EL-SVC: Analysis service
              EL-LANG: Language plugin
          ND-STORERT:
            title: Store process
            kind: Runtime
            technology: "Rust (DEC-0041, proposed)"
            hosts:
              EL-STORE: Store
          ND-WORKRT:
            title: Worker process
            kind: Runtime
            technology: "Python (DEC-0018, proposed)"
            hosts:
              EL-SVC: Analysis service
              EL-LANG: Language plugin
  ND-TESTENV:
    title: Unattended testing
    kind: Environment
    technology: "Containers (DEC-0027, proposed)"
    nodes:
      ND-TESTNODE:
        title: Test runner
        kind: Node
        technology: "Linux, containers (DEC-0027, proposed)"
        hosts:
          EL-SVC: Analysis service
          EL-LANG: Language plugin
          EL-STORE: Store
          EL-EVAL: Evaluation tool
          EL-WEB: Web app
```
<!-- end map -->
