# IF-RECS Lasting records access

- **Kind:** Data
- **Provided by:** EL-LASTING
- **Carries:** DA-ACCT, DA-SPACE, DA-PROJ, DA-CONV, DA-ORIG, DA-PERMIT, DA-LENSDEF, DA-FIX, DA-CHG, DA-REMARK, DA-SHARED, DA-RUN, DA-ART, DA-USED, DA-ISSUE, DA-WIDER
- **Technology:** Local socket, JSON (DEC-0041)
- **Responsibility:** Read and write what people gave and changed.

## Definition

| Operation | Gives | Returns |
| --- | --- | --- |
| Keep an original | a text, and the conversation it is for | its fingerprint |
| Add an entry | the log, who, what, and the version it was made on | its numbers, or the entries that came first |
| Read | a log, and from which number | its entries, in order |
| Remove | what to take out, with the remover's credential | what was taken out |

An original counts only once an entry names it.

## DR-RECS-001 Name the conversation or project

Every read and write of lasting records shall name the conversations and projects it is for, and every read the sight it is made with.

- **Satisfies:** DR-STORE-001
- **Acceptance:** One that names none returns or changes nothing.

## DR-RECS-002 Separate the right to remove

Removal from lasting records shall need a credential that only the remover holds.

- **Satisfies:** DR-LASTING-002, DR-SYS-012
- **Acceptance:** The service's everyday credential cannot delete an original or a log entry.
