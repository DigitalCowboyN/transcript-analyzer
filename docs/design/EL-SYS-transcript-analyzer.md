# EL-SYS Transcript analyzer

- **Level:** System
- **Responsibility:** Turn transcripts of conversations into findings people can check, correct, and share.

## Overview

Transcripts come in from people, from the audio project, and from other programs. The system
divides each into turns and topics, works out who spoke, and draws out findings through lenses.
Every finding points to the exact words it rests on. People correct what is wrong, and their
corrections outlast any re-analysis. Five software items make it up (DEC-0014).

## Inside

| Software item | Does |
| --- | --- |
| EL-SVC Analysis service | All the work, and the only way to the data |
| EL-WEB Web app | Where people read, correct, ask, and share |
| EL-STORE Store | Holds lasting records, produced results, and the work queue |
| EL-LANG Language plugin | Adds one language |
| EL-EVAL Evaluation tool | Scores methods against the reference set |

## DR-SYS-001 Keep every original unchanged

The system shall keep the text of each accepted conversation exactly as it was received.

- **Satisfies:** REQ-01.1.2
- **Verification:** Test
- **Acceptance:** After analysis, correction, and re-analysis of every reference conversation, each stored original equals the submitted file byte for byte.

## DR-SYS-002 Keep lasting records apart from produced results

The system shall hold originals, context, lens definitions, and corrections separately from everything it produces from them.

- **Satisfies:** REQ-10.5.1
- **Verification:** Test
- **Acceptance:** Deleting every produced result and running the analysis again leaves each lasting record unchanged and each correction applied.

## DR-SYS-003 Rest everything shown on exact words

The system shall present no finding, theme, or answer without at least one passage of an original that supports it.

- **Satisfies:** REQ-04.1.1, REQ-06.4.2
- **Verification:** Test
- **Acceptance:** Every finding, theme, and answer returned for the reference project resolves to a span of an original.

## DR-SYS-004 Let people's input win

The system shall give a person's correction precedence over any result it produces, now or later.

- **Satisfies:** REQ-05.3.4
- **Verification:** Test
- **Acceptance:** After corrected reference conversations are analyzed again by another method, no corrected value has changed.

## DR-SYS-005 Admit only allowed people and programs

The system shall answer a request only when the asker holds a credential that allows what is asked for.

- **Satisfies:** REQ-09.1.1
- **Verification:** Test
- **Acceptance:** A test makes every request in the published interface with no credential, and with one for another project, and gets nothing back.

## DR-SYS-006 Send content only to approved services

The system shall send conversation content to no outside party except the services on the owner's approved list.

- **Satisfies:** REQ-09.2.1
- **Verification:** Test
- **Acceptance:** With an empty list, a network capture of a full reference analysis shows no conversation text leaving, and the run stops with that reason.

## DR-SYS-007 Use only measured methods

The system shall use no method in real projects that lacks a score on the current reference set.

- **Satisfies:** REQ-08.2.2
- **Verification:** Test
- **Acceptance:** Selecting an unscored method for a real project is refused.

## DR-SYS-008 Finish analysis in the target time

The system shall analyze a conversation of the target length, with its default lenses, within the target time.

- **Satisfies:** REQ-10.1.3
- **Verification:** Test
- **Acceptance:** Each reference conversation finishes within the target (OQ-4), measured from submission to the last finding.

## DR-SYS-009 Stay quick on large projects

The system shall search, filter, and answer within the target times on a project of the target size.

- **Satisfies:** REQ-10.1.4
- **Verification:** Test
- **Acceptance:** On a generated project of the target size (OQ-4), 95 of 100 runs of each finish within target.

## DR-SYS-010 Lose nothing when an outside service fails

The system shall keep every accepted conversation, correction, and completed result when any outside service is unavailable.

- **Satisfies:** REQ-10.3.1
- **Verification:** Test
- **Acceptance:** Each outside service is cut off in turn during a reference run, and nothing accepted or completed is missing afterward.

## DR-SYS-011 Analyze on demand

The system shall apply a lens to a conversation only when a person, a default, or a program asks for it.

- **Satisfies:** REQ-03.5.3
- **Verification:** Test
- **Acceptance:** A conversation added with no default lens has turns, speakers, and topics but no findings until a lens is requested.

## DR-SYS-012 Remove completely

The system shall be able to erase a conversation, a participant, or a project from everything it holds, backups included.

- **Satisfies:** REQ-09.3.1, REQ-09.3.2, REQ-09.3.4
- **Verification:** Test
- **Acceptance:** After each kind of removal and one backup cycle, a search of every store and backup for the removed text finds nothing.

## DR-SYS-013 Add a language without changing the system

The system shall gain or lose support for a language by adding or removing one language plugin.

- **Satisfies:** REQ-01.5.2
- **Verification:** Test
- **Acceptance:** A trial plugin is added and removed with no change to any other software item.

## DR-SYS-014 Restore lasting records after a loss

The system shall be able to restore its lasting records from a copy kept away from where it runs.

- **Satisfies:** REQ-10.5.3
- **Verification:** Test
- **Acceptance:** A reference project is restored on an empty machine, with every lasting record up to the target point (OQ-4).
