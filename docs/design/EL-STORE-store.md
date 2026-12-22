# EL-STORE Store

- **Level:** Software item
- **Parent:** EL-SYS
- **Technology:** Rattle (DEC-0018), files (DEC-0017)
- **Responsibility:** Hold everything the system knows, durably, keep projects apart, and answer questions about each.

## Overview

One small program. Files hold everything, and the store alone opens them. When a project is asked about, the store reads its files and
links what they hold in memory. What people did is a log that is only added to. What the system produced is
kept beside it and can be discarded. So can the enriched copies, which hold what every statement means (DEC-0043, DEC-0044).

## Where things are

| Folder | Holds |
| --- | --- |
| the installation | accounts, outside services, methods and their scores, rights to look across the company, and the company's list of themes and names, in a log |
| a space | its members, defaults, and lenses, in a log; its conversations and projects |
| a conversation, inside its custodian's space | the original; a log of custody, what is known about it, corrections, changes to statements' context, notes, and runs; its results, each named by its recipe key; its enriched copy, and one for each opened part |
| a project | which conversations it was given and under which openings, its lenses, notes, corrections of its own, and decisions on people and themes, in a log; findings, identities, and themes, as results; its overviews |
| an artifact, inside its project | a log of what went in and out and what people wrote; the copies given out; its enriched copy |
| operating, inside each space | who looked at what, what went out, and what it cost, in a log without content |

## DR-STORE-001 Keep each conversation and each project in a folder of its own

The store shall keep a conversation in its own folder, and what a project made of it in that project's folder, and open only what the sight of the request covers.

- **Satisfies:** DR-SYS-005
- **Rationale:** What is never mixed cannot be mixed up. A mistake in the service then exposes one conversation or project at most.
- **Acceptance:** A request without a sight returns no content, no file in a project's folder holds a conversation's words but those quoted in its own work, and no file of one project holds anything of another.

## DR-STORE-002 Make a change by one entry

The store shall make every change by adding one entry to one log, so that the change, its history, and its news are the same thing.

- **Satisfies:** REQ-05.4.1
- **Acceptance:** Stopping the store at every point of a write leaves the whole entry or none of it.

## DR-STORE-003 Encrypt what it holds

The store shall keep its files and their copies encrypted where they rest.

- **Satisfies:** DR-SYS-005
- **Met by:** the whole: the disk under the files is encrypted, and so is each copy before it leaves (DR-COPY-001)
- **Acceptance:** Disk and backup files are unreadable without the key.

## DR-STORE-004 Stay readable without this program

The store shall keep originals as text, and enriched copies, logs, and results as JSON in a published shape, one record on a line.

- **Satisfies:** REQ-10.5.4
- **Rationale:** A model can also read the files as they are.
- **Met by:** every part
- **Acceptance:** Someone with a text editor and the published shapes finds a given correction and what it replaced.
