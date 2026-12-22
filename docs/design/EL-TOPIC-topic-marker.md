# EL-TOPIC Topic marker

- **Level:** Component
- **Parent:** EL-PIPE
- **Uses:** IF-METHODS, IF-OUTSIDE
- **Responsibility:** Divide the turns into consecutive topics, each with a short label.

## DR-TOPIC-001 Cover every turn once

The topic marker shall place every turn in exactly one topic, in order, each topic with a label of a few words.

- **Satisfies:** REQ-02.3.1
- **Acceptance:** On each reference conversation, topics are consecutive, cover all turns, and each has a label.

## DR-TOPIC-002 Place boundaries where topics change

The topic marker shall place boundaries within the target distance of those a person marks.

- **Satisfies:** REQ-02.3.1
- **Acceptance:** On the user interview, boundaries fall within target (OQ-4) of its five marked phases, once the reference answers mark them.

## DR-TOPIC-003 Mark a long conversation in stretches

The topic marker shall read a conversation longer than its reading length in stretches that overlap by a quarter, taking each boundary from the stretch in which it lies farther from an edge.

- **Satisfies:** REQ-03.6.1
- **Rationale:** Parts are cut at topics, so topics have to be found before there are parts. Where a subject changes can be told from the talk around it.
- **Acceptance:** On the long reference conversations, boundaries are as close to a person's as on the short ones, within the tolerance.

## DR-TOPIC-004 Point into the turns

The topic marker shall express a topic as its first and last turn, and never as a copy of their words.

- **Satisfies:** REQ-02.3.2
- **Acceptance:** Removing every topic leaves the original and the turns unchanged.
