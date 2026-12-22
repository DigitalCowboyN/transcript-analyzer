# VW-T16 From intent to design, CAP-16

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-16
- **Concern:** Which design requirements meet each requirement of "Discover what people mean".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-16.1.1:
    title: Say in full what was meant
    satisfied_by:
      DR-MEANING-011:
        title: Say in full what was meant
        record: EL-MEANING
      DR-MEANING-015:
        title: Know what kind of talk it is
        record: EL-MEANING
  REQ-16.1.2:
    title: Say what each statement does
    satisfied_by:
      DR-MEANING-001:
        title: Say what each statement does
        record: EL-MEANING
  REQ-16.1.3:
    title: Tie each statement to what it responds to
    satisfied_by:
      DR-MEANING-002:
        title: Name what it responds to
        record: EL-MEANING
  REQ-16.1.4:
    title: Say whom a statement addresses
    satisfied_by:
      DR-MEANING-003:
        title: Name whom it addresses
        record: EL-MEANING
  REQ-16.1.5:
    title: "Say what words such as \"that\" stand for"
    satisfied_by:
      DR-MEANING-004:
        title: Say what its words stand for
        record: EL-MEANING
  REQ-16.1.6:
    title: Never take a listening sound for consent
    satisfied_by:
      DR-EXT-012:
        title: Rest on statements and what they do
        record: EL-EXT
      DR-MEANING-005:
        title: Presume listening
        record: EL-MEANING
      DR-MEANING-015:
        title: Know what kind of talk it is
        record: EL-MEANING
      DR-COURSE-001:
        title: Settle nothing by silence
        record: SM-COURSE
  REQ-16.1.7:
    title: Say when a statement can be read in more than one way
    satisfied_by:
      DR-MEANING-006:
        title: Return the doubt
        record: EL-MEANING
      DR-REVIEW-004:
        title: Queue the doubts that matter
        record: EL-REVIEW
      DR-WREAD-004:
        title: Show how each statement is understood
        record: EL-WREAD
  REQ-16.1.8:
    title: Find what is said indirectly
    satisfied_by:
      DR-MEANING-012:
        title: Mark what is said indirectly
        record: EL-MEANING
  REQ-16.1.9:
    title: Keep what was said apart from what was meant
    satisfied_by:
      DR-CTX-002:
        title: Keep meaning apart from words
        record: DA-CTX
  REQ-16.2.1:
    title: Name each point
    satisfied_by:
      DR-POINT-001:
        title: Name it once
        record: DA-POINT
  REQ-16.2.2:
    title: Say what each statement did to it
    satisfied_by:
      DR-MEANING-013:
        title: Say what each statement did to each point
        record: EL-MEANING
  REQ-16.2.3:
    title: Say where each point stands
    satisfied_by:
      DR-POINTS-001:
        title: Work out where a point stands
        record: EL-POINTS
      DR-POINTS-002:
        title: Follow a correction at once
        record: EL-POINTS
      DR-WREAD-005:
        title: Show what is on the table
        record: EL-WREAD
  REQ-16.3.1:
    title: Show what an understanding rests on
    satisfied_by:
      DR-JUDG-001:
        title: Say what it rests on
        record: DA-JUDG
  REQ-16.3.2:
    title: Check it against how people took it
    satisfied_by:
      DR-MEANING-014:
        title: Look again when something bears on it
        record: EL-MEANING
      DR-POINTS-003:
        title: Compare with what was read back
        record: EL-POINTS
  REQ-16.3.3:
    title: "Say how sure it is, and mean it"
    satisfied_by:
      DR-JUDGE-001:
        title: Answer with how sure
        record: EL-JUDGE
  REQ-16.3.4:
    title: Leave open what the conversation does not show
    satisfied_by:
      DR-JUDGE-002:
        title: Be able to say that it cannot tell
        record: EL-JUDGE
  REQ-16.3.5:
    title: Let people settle it in one step
    satisfied_by:
      DR-WFIX-006:
        title: Settle a doubt in one step
        record: EL-WFIX
  REQ-16.3.6:
    title: Keep apart what people see differently
    satisfied_by:
      DR-CORR-013:
        title: Keep readings side by side
        record: EL-CORR
  REQ-16.3.7:
    title: Give the word of those who were there the most weight
    satisfied_by:
      DR-CORR-013:
        title: Keep readings side by side
        record: EL-CORR
  REQ-16.3.8:
    title: Look harder where it is less sure
    satisfied_by:
      DR-JUDGE-005:
        title: Send each answer where its shares say
        record: EL-JUDGE
  REQ-16.3.9:
    title: Hand on how likely each reading was
    satisfied_by:
      DR-JUDGE-006:
        title: Pass the shares along
        record: EL-JUDGE
  REQ-16.4.1:
    title: Look again when more is known
    satisfied_by:
      DR-MEANING-014:
        title: Look again when something bears on it
        record: EL-MEANING
  REQ-16.4.2:
    title: Go back to the words when a question needs it
    satisfied_by:
      DR-ASK-006:
        title: "Ask what is known first, then the words"
        record: EL-ASK
  REQ-16.5.1:
    title: Put the same questions to every way of judging
    satisfied_by:
      DR-JUDGE-003:
        title: Take any judge
        record: EL-JUDGE
      DR-RUNNER-007:
        title: Put the same questions to every judge
        record: EL-RUNNER
      DR-SCORER-005:
        title: Score judgments beside people
        record: EL-SCORER
  REQ-16.5.2:
    title: Know how far people agree
    satisfied_by:
      DR-SCORER-005:
        title: Score judgments beside people
        record: EL-SCORER
  REQ-16.5.3:
    title: Weigh mistakes by what they do
    satisfied_by:
      DR-SCORER-006:
        title: Weigh what a mistake does
        record: EL-SCORER
  REQ-16.5.4:
    title: Have one judgment checked by another
    satisfied_by:
      DR-JUDGE-004:
        title: Be able to have one check another
        record: EL-JUDGE
  REQ-16.5.5:
    title: Choose what happens at each degree of doubt
    satisfied_by:
      DR-JUDGE-005:
        title: Send each answer where its shares say
        record: EL-JUDGE
standalone: {}
```
<!-- end map -->
