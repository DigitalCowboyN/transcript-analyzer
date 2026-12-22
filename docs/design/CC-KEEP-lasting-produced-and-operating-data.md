# CC-KEEP Lasting, produced, and operating data

- **Applies to:** trace down from EL-STORE; trace down from EL-SVC
- **Purpose:** Whether something can be made again decides how it is stored, backed up, and removed.

## The three classes

| Class | Data items | Backed up | When a method improves |
| --- | --- | --- | --- |
| Lasting | DA-ACCT, DA-SPACE, DA-PROJ, DA-CONV, DA-ORIG, DA-PERMIT, DA-LENSDEF, DA-FIX, DA-CHG, DA-REMARK, DA-SHARED, DA-RUN, DA-HELD, DA-OPENING, DA-PASSED | yes | untouched |
| Produced | DA-TRN, DA-SPKR, DA-SEG, DA-FINDING, DA-EVID, DA-WHO, DA-THEMES | the sets people have seen | made again; seen sets are kept |
| Operating | DA-LOOK, DA-SPEND, DA-SERVICE, DA-METHV, DA-CARD, DA-GONE | yes | added to |

A person's part in produced data, such as a confirmed identity or a theme's name, is a
correction, and so lasting.

## DR-KEEP-001 Put each item in one class

Each stored data item shall belong to exactly one class, and be stored, backed up, and removed as that class is.

- **Satisfies:** DR-SYS-002
- **Acceptance:** Every stored data item is in the table, once, and its files are where the table says.
