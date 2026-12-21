# EL-TOPIC Topic marker

- **Level:** Component
- **Parent:** EL-STRUCT
- **Responsibility:** Divide the turns into consecutive topics, each with a short label.

## DR-TOPIC-001 Cover every turn once

The topic marker shall place every turn in exactly one topic, in order, each topic with a label of a few words.

- **Satisfies:** REQ-02.3.1
- **Verification:** Test
- **Acceptance:** On each reference conversation, topics are consecutive, cover all turns, and each has a label.

## DR-TOPIC-002 Place boundaries where topics change

The topic marker shall place boundaries within the target distance of those a person marks.

- **Satisfies:** REQ-02.3.1
- **Verification:** Test
- **Acceptance:** On the user interview, boundaries fall within target (OQ-4) of its five marked phases, once the reference answers mark them.
