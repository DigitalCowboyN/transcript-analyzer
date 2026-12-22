# IF-UI Web app

- **Kind:** User
- **Provided by:** EL-WEB
- **Answered by:** EL-WLIB, EL-WREAD, EL-WFIX, EL-WFIND, EL-WDESK, EL-WASK, EL-WLENS, EL-WSHARE, EL-WTEAM, EL-WOWN, EL-WART, EL-WWIDE
- **Carries:** DA-CONV, DA-FINDING, DA-FIX, DA-LENSDEF, DA-ANSWER, DA-STMT, DA-CTX, DA-ART, DA-MAP, DA-SWEEP
- **Responsibility:** Everything a signed-in person does with the system.

## Definition

| Place | For | Shown by |
| --- | --- | --- |
| Library | spaces, projects, conversations, what each holds, adding, progress | EL-WLIB |
| Conversation | reading, evidence in place, correcting, notes | EL-WREAD, EL-WFIX |
| Findings | filtering, comparing, themes | EL-WFIND |
| Review | what is uncertain, conflicting, or no longer fits | EL-WDESK |
| Ask | questions and word search | EL-WASK |
| Lenses | writing and trying lenses, looking through past conversations, and seeing where each has looked | EL-WLENS |
| Artifacts | minutes, feedback, decisions, promises, and others that last | EL-WART |
| Company | what all conversations show, for those named | EL-WWIDE |
| Share | exports, shared readings, stand-ins | EL-WSHARE |
| Team | members, rights, defaults, permitted uses | EL-WTEAM |
| Owner | services, cost, methods, retention, removal | EL-WOWN |
Each place, conversation, turn, and finding has an address of its own that can be sent to a
colleague and opens only for those allowed.

## DR-UI-001 Address everything

The web app interface shall give each conversation, turn, and finding a lasting address.

- **Satisfies:** REQ-07.3.6
- **Rationale:** Email notices link to them as well.
- **Acceptance:** An address copied before a new analysis opens the same passage after it.

## DR-UI-002 Never act on content unasked

The web app interface shall state before an action which content it will remove, share, or send outside, and wait for a yes.

- **Satisfies:** DR-SYS-006, DR-SYS-012
- **Acceptance:** Each such action asks first, naming the content.
