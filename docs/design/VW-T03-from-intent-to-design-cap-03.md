# VW-T03 From intent to design, CAP-03

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-03
- **Concern:** Which design requirements meet each requirement of "Extract findings".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-03.1.1:
    title: Extract decisions
    satisfied_by:
      DR-EXT-004:
        title: Find decisions and who made them
        record: EL-EXT
      DR-LENS-004:
        title: Provide meeting minutes
        record: EL-LENS
  REQ-03.1.2:
    title: Extract action items with owner and due date
    satisfied_by:
      DR-EXT-005:
        title: Find action items with owner and date
        record: EL-EXT
      DR-LENS-004:
        title: Provide meeting minutes
        record: EL-LENS
  REQ-03.1.3:
    title: Resolve relative dates
    satisfied_by:
      DR-DATE-001:
        title: "Resolve against the conversation's date"
        record: EL-DATE
      DR-DATE-002:
        title: Leave the unclear unresolved
        record: EL-DATE
      DR-FINDING-002:
        title: Keep the words said for a date
        record: DA-FINDING
  REQ-03.1.4:
    title: Distinguish committed from tentative objectives
    satisfied_by:
      DR-EXT-006:
        title: Tell committed from tentative
        record: EL-EXT
      DR-LENS-004:
        title: Provide meeting minutes
        record: EL-LENS
  REQ-03.1.5:
    title: Extract open follow-ups
    satisfied_by:
      DR-LENS-004:
        title: Provide meeting minutes
        record: EL-LENS
  REQ-03.2.1:
    title: Extract goals
    satisfied_by:
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.2.2:
    title: Extract pain points
    satisfied_by:
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.2.3:
    title: Extract requests
    satisfied_by:
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.2.4:
    title: Extract notable quotes verbatim
    satisfied_by:
      DR-EXT-008:
        title: Return quotes as spoken
        record: EL-EXT
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.2.5:
    title: Attribute to the person it belongs to
    satisfied_by:
      DR-EXT-007:
        title: Give a finding to the person it belongs to
        record: EL-EXT
  REQ-03.2.6:
    title: Describe lasting traits
    satisfied_by:
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.3.1:
    title: "Identify organizations, products, and people mentioned"
    satisfied_by:
      DR-LENS-006:
        title: Provide mentions and claims
        record: EL-LENS
      DR-NAMES-001:
        title: List what is mentioned
        record: EL-NAMES
  REQ-03.3.2:
    title: Group the forms of one name
    satisfied_by:
      DR-NAMES-002:
        title: Group forms within a conversation
        record: EL-NAMES
  REQ-03.4.1:
    title: Extract claims with their speaker
    satisfied_by:
      DR-EXT-009:
        title: Separate claims of fact from opinion
        record: EL-EXT
      DR-LENS-006:
        title: Provide mentions and claims
        record: EL-LENS
  REQ-03.4.2:
    title: Separate fact from opinion
    satisfied_by:
      DR-EXT-009:
        title: Separate claims of fact from opinion
        record: EL-EXT
  REQ-03.5.1:
    title: Define lenses by description
    satisfied_by:
      DR-LENS-001:
        title: Define lenses as data
        record: EL-LENS
      DR-WLENS-001:
        title: Write a lens without code
        record: EL-WLENS
  REQ-03.5.2:
    title: Define every finding type
    satisfied_by:
      DR-LENS-002:
        title: Refuse vague finding types
        record: EL-LENS
      DR-WLENS-001:
        title: Write a lens without code
        record: EL-WLENS
  REQ-03.5.3:
    title: Apply any lens on demand
    satisfied_by:
      DR-EXT-001:
        title: Read the whole conversation
        record: EL-EXT
      DR-SYS-011:
        title: Analyze on demand
        record: EL-SYS
  REQ-03.5.4:
    title: Keep every version of a lens
    satisfied_by:
      DR-LENS-003:
        title: Keep every version
        record: EL-LENS
      DR-LENSDEF-001:
        title: Fix a version once used
        record: DA-LENSDEF
  REQ-03.6.1:
    title: Miss no more in a long conversation
    satisfied_by:
      DR-JOIN-001:
        title: Account for every turn
        record: EL-JOIN
      DR-JOIN-004:
        title: Lose nothing in joining
        record: EL-JOIN
      DR-METHOD-005:
        title: Know how far each method reads
        record: EL-METHOD
      DR-PLAN-001:
        title: Read whole while that is safe
        record: EL-PLAN
      DR-PLAN-002:
        title: Give each turn to one part
        record: EL-PLAN
      DR-PLAN-004:
        title: Give every reader the same frame
        record: EL-PLAN
      DR-SPEAK-007:
        title: Keep one handle through a long conversation
        record: EL-SPEAK
      DR-TOPIC-003:
        title: Mark a long conversation in stretches
        record: EL-TOPIC
  REQ-03.6.2:
    title: Bring together what was said far apart
    satisfied_by:
      DR-EXT-011:
        title: Point to what lies outside
        record: EL-EXT
      DR-JOIN-002:
        title: Join what rests on the same words
        record: EL-JOIN
      DR-JOIN-003:
        title: Link what was said apart
        record: EL-JOIN
      DR-PLAN-003:
        title: Overlap the parts
        record: EL-PLAN
  REQ-03.6.3:
    title: Say when length puts findings in doubt
    satisfied_by:
      DR-JOIN-005:
        title: Report how well readers agreed
        record: EL-JOIN
standalone: {}
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-03.1.1:
    title: Extract decisions
    satisfied_by:
      DR-EXT-004:
        title: Find decisions and who made them
        record: EL-EXT
      DR-LENS-004:
        title: Provide meeting minutes
        record: EL-LENS
  REQ-03.1.2:
    title: Extract action items with owner and due date
    satisfied_by:
      DR-EXT-005:
        title: Find action items with owner and date
        record: EL-EXT
      DR-LENS-004:
        title: Provide meeting minutes
        record: EL-LENS
  REQ-03.1.3:
    title: Resolve relative dates
    satisfied_by:
      DR-DATE-001:
        title: "Resolve against the conversation's date"
        record: EL-DATE
      DR-DATE-002:
        title: Leave the unclear unresolved
        record: EL-DATE
      DR-FINDING-002:
        title: Keep the words said for a date
        record: DA-FINDING
  REQ-03.1.4:
    title: Distinguish committed from tentative objectives
    satisfied_by:
      DR-EXT-006:
        title: Tell committed from tentative
        record: EL-EXT
      DR-LENS-004:
        title: Provide meeting minutes
        record: EL-LENS
  REQ-03.1.5:
    title: Extract open follow-ups
    satisfied_by:
      DR-LENS-004:
        title: Provide meeting minutes
        record: EL-LENS
  REQ-03.2.1:
    title: Extract goals
    satisfied_by:
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.2.2:
    title: Extract pain points
    satisfied_by:
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.2.3:
    title: Extract requests
    satisfied_by:
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.2.4:
    title: Extract notable quotes verbatim
    satisfied_by:
      DR-EXT-008:
        title: Return quotes as spoken
        record: EL-EXT
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.2.5:
    title: Attribute to the person it belongs to
    satisfied_by:
      DR-EXT-007:
        title: Give a finding to the person it belongs to
        record: EL-EXT
  REQ-03.2.6:
    title: Describe lasting traits
    satisfied_by:
      DR-LENS-005:
        title: Provide the participant profile
        record: EL-LENS
  REQ-03.3.1:
    title: "Identify organizations, products, and people mentioned"
    satisfied_by:
      DR-LENS-006:
        title: Provide mentions and claims
        record: EL-LENS
      DR-NAMES-001:
        title: List what is mentioned
        record: EL-NAMES
  REQ-03.3.2:
    title: Group the forms of one name
    satisfied_by:
      DR-NAMES-002:
        title: Group forms within a conversation
        record: EL-NAMES
  REQ-03.4.1:
    title: Extract claims with their speaker
    satisfied_by:
      DR-EXT-009:
        title: Separate claims of fact from opinion
        record: EL-EXT
      DR-LENS-006:
        title: Provide mentions and claims
        record: EL-LENS
  REQ-03.4.2:
    title: Separate fact from opinion
    satisfied_by:
      DR-EXT-009:
        title: Separate claims of fact from opinion
        record: EL-EXT
  REQ-03.5.1:
    title: Define lenses by description
    satisfied_by:
      DR-LENS-001:
        title: Define lenses as data
        record: EL-LENS
      DR-WLENS-001:
        title: Write a lens without code
        record: EL-WLENS
  REQ-03.5.2:
    title: Define every finding type
    satisfied_by:
      DR-LENS-002:
        title: Refuse vague finding types
        record: EL-LENS
      DR-WLENS-001:
        title: Write a lens without code
        record: EL-WLENS
  REQ-03.5.3:
    title: Apply any lens on demand
    satisfied_by:
      DR-EXT-001:
        title: Read the whole conversation
        record: EL-EXT
      DR-SYS-011:
        title: Analyze on demand
        record: EL-SYS
  REQ-03.5.4:
    title: Keep every version of a lens
    satisfied_by:
      DR-LENS-003:
        title: Keep every version
        record: EL-LENS
      DR-LENSDEF-001:
        title: Fix a version once used
        record: DA-LENSDEF
  REQ-03.6.1:
    title: Miss no more in a long conversation
    satisfied_by:
      DR-JOIN-001:
        title: Account for every turn
        record: EL-JOIN
      DR-JOIN-004:
        title: Lose nothing in joining
        record: EL-JOIN
      DR-METHOD-005:
        title: Know how far each method reads
        record: EL-METHOD
      DR-PLAN-001:
        title: Read whole while that is safe
        record: EL-PLAN
      DR-PLAN-002:
        title: Give each turn to one part
        record: EL-PLAN
      DR-PLAN-004:
        title: Give every reader the same frame
        record: EL-PLAN
      DR-SPEAK-007:
        title: Keep one handle through a long conversation
        record: EL-SPEAK
      DR-TOPIC-003:
        title: Mark a long conversation in stretches
        record: EL-TOPIC
  REQ-03.6.2:
    title: Bring together what was said far apart
    satisfied_by:
      DR-EXT-011:
        title: Point to what lies outside
        record: EL-EXT
      DR-JOIN-002:
        title: Join what rests on the same words
        record: EL-JOIN
      DR-JOIN-003:
        title: Link what was said apart
        record: EL-JOIN
      DR-PLAN-003:
        title: Overlap the parts
        record: EL-PLAN
  REQ-03.6.3:
    title: Say when length puts findings in doubt
    satisfied_by:
      DR-JOIN-005:
        title: Report how well readers agreed
        record: EL-JOIN
standalone: {}
```
<!-- end map -->
