# EL-RELEASE Release keeper

- **Level:** Component
- **Parent:** EL-DELIV
- **Uses:** IF-CHOOSE, IF-WHOSE, IF-FINDQ, IF-RESTS
- **Responsibility:** Take an insight from draft to the people it is for, by way of a person who has read it.

## How it works

It looks at a draft in two ways (DEC-0058). Words that stand in a closed statement are found by the quote lookup. Then each closed statement that the draft rests on, or that stands
near one it rests on, is put to the judge with one question: does this text tell what this statement says, in full, in part, or not at all? The answers go to the custodian with their shares, the likeliest first.

## DR-RELEASE-001 Let nothing out unread

The release keeper shall pass a text on only after a custodian of everything closed that it rests on has seen that very text and said yes.

- **Satisfies:** REQ-18.4.2, REQ-18.4.6
- **Acceptance:** A text changed by one letter after the yes is held again; with three custodians and two yeses, nothing goes out.

## DR-RELEASE-002 Point out what gives it away

The release keeper shall mark in a draft the words that a closed statement holds, and list the closed statements it may tell, each with its share.

- **Satisfies:** REQ-18.4.3
- **Acceptance:** In the board meeting example, the draft that was turned back is marked with s10, s12, and s18, and the released one with none of the closed statements above one half.

## DR-RELEASE-003 Say what it is

The release keeper shall send with each released text that something closed stands behind it, who released it and when, and whom to ask.

- **Satisfies:** REQ-18.4.4
- **Acceptance:** All three come with the text in the app, in an export, and in a reply to an assistant.

## DR-RELEASE-004 Keep the text as read

The release keeper shall show the text that was read, whatever has become of the insight since.

- **Satisfies:** REQ-18.4.5
- **Acceptance:** A correction to the insight leaves the released text as it was.

## DR-RELEASE-005 Look at the way in too

The release keeper shall check a text that someone writes in a project against the statements they may see and the project was not given, and ask them before it is kept.

- **Satisfies:** REQ-18.5.8
- **Rationale:** What a person knows from elsewhere gets into a project by typing, and mostly without intent.
- **Acceptance:** A sentence taken from the closed part brings the question; one that shares only common words does not.

## DR-RELEASE-006 Keep checks out of the text

The release keeper shall show marks and shares to the custodian alone, and pass none of them on.

- **Satisfies:** REQ-18.4.4
- **Acceptance:** A released text and everything sent with it are searched for numbers of closed statements, and none is there.
