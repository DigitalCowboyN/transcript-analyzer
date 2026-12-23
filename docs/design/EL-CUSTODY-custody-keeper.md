# EL-CUSTODY Custody keeper

- **Level:** Component
- **Parent:** EL-ACCESS
- **Uses:** IF-GROUPS, IF-RESTS
- **Responsibility:** Keep whose each conversation is, what was opened to whom and on what terms, and the history of both.

## How it works

Everything it keeps is an entry in the conversation's log: arrived, handed on, opened, ended, released (DEC-0055). How custody stands now, or stood on a day, is read off
from the entries up to there. It opens nothing on its own and knows nothing of what a conversation is about.

## DR-CUSTODY-001 Keep exactly one custodian

The custody keeper shall hold one custodian for each conversation at any time, and one named by the owner once the custodian is gone.

- **Satisfies:** REQ-18.1.1, REQ-18.1.5
- **Acceptance:** No sequence of arrivals, handovers, closed accounts, and ended teams leaves a conversation with none or with two.

## DR-CUSTODY-002 Take orders from the custodian alone

The custody keeper shall refuse an opening, a handover, a removal, or the end of a release that comes from anyone but the custodian, or, for a team, from someone who may manage it.

- **Satisfies:** REQ-18.1.2
- **Acceptance:** Each of the four, asked for by a project lead, a member, and the owner, is refused with the custodian named.

## DR-CUSTODY-003 Hand over with consent

The custody keeper shall change the custodian only once the new one has accepted, and leave every opening in force.

- **Satisfies:** REQ-18.1.4
- **Acceptance:** Before the yes nothing has changed. After it only the custodian has.

## DR-CUSTODY-004 Keep the terms of each opening

The custody keeper shall keep for each opening what it covers, to whom, in which form, as of when, for which purpose, whether they may correct, and until when.

- **Satisfies:** REQ-18.2.2, REQ-18.2.3, REQ-18.2.4, REQ-18.5.2
- **Acceptance:** Two openings that differ in any one of these give their readers just that difference.

## DR-CUSTODY-005 Start closed

The custody keeper shall open a new conversation to nobody but its custodian, unless the custodian set a default for a kind that a person has stated for it.

- **Satisfies:** REQ-18.2.1, REQ-18.3.6
- **Acceptance:** A conversation found to be a meeting with a share of 0.99 stays closed until a person says that it is one.

## DR-CUSTODY-006 Name statements

The custody keeper shall hold what an opening covers as a list of statement numbers, however it was chosen.

- **Satisfies:** REQ-18.3.1, REQ-18.3.7
- **Acceptance:** An opening chosen by topic covers the same statements after the topics are drawn again; both halves of a statement that was split stay in it.

## DR-CUSTODY-007 End at once

The custody keeper shall end an opening on its date or on the custodian's word, from the next request on.

- **Satisfies:** REQ-18.2.5, REQ-18.5.5
- **Acceptance:** The first request after either gets nothing that rested on it.

## DR-CUSTODY-008 Follow it everywhere

The custody keeper shall list for a statement every opening, project, artifact, release, and reader it has reached.

- **Satisfies:** REQ-18.5.6
- **Acceptance:** For ten statements of a generated history, the list equals one worked out by hand.

## DR-CUSTODY-009 Answer for any day

The custody keeper shall say who had custody, what was open to whom, and who could see a given statement, at any time asked about.

- **Satisfies:** REQ-18.6.1, REQ-18.6.2
- **Acceptance:** For ten statements and ten times, each answer equals one worked out by hand from the entries.

## DR-CUSTODY-010 Notice newcomers

The custody keeper shall leave people who join a project outside an opening whose custodian asked to be asked, until they agree.

- **Satisfies:** REQ-18.5.7
- **Acceptance:** Such a newcomer sees the project without that conversation; for an opening without that wish they see it at once.

## DR-CUSTODY-011 Take a request without telling

The custody keeper shall pass a request for access on to the custodian, and give whoever asks the same reply whether or not there is anything to ask for.

- **Satisfies:** REQ-18.2.7
- **Acceptance:** The replies for a closed conversation and for one that does not exist are equal.

## DR-CUSTODY-012 Prove the original

The custody keeper shall say whether a conversation's original still has the fingerprint it arrived with, and otherwise name each removal that changed it, or report that something else did.

- **Satisfies:** REQ-18.6.3
- **Acceptance:** One untouched, one with a removal, and one changed by hand on the disk give the three answers.
