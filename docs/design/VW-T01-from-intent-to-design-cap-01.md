# VW-T01 From intent to design, CAP-01

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-01
- **Concern:** Which design requirements meet each requirement of "Capture conversations".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-01.1.1:
    title: Accept transcripts in any labeling state
    satisfied_by:
      DR-INTAKE-001:
        title: Accept any labeling state
        record: EL-INTAKE
      DR-HAND-001:
        title: Need only the text
        record: IF-HAND
  REQ-01.1.2:
    title: Preserve the original verbatim
    satisfied_by:
      DR-INTAKE-002:
        title: Keep the text before reading it
        record: EL-INTAKE
      DR-LASTING-003:
        title: Refuse a changed original
        record: EL-LASTING
      DR-SYS-001:
        title: Keep every original unchanged
        record: EL-SYS
  REQ-01.1.3:
    title: Recognize a repeat submission
    satisfied_by:
      DR-INTAKE-003:
        title: Recognize a repeat
        record: EL-INTAKE
      DR-HAND-002:
        title: Be safe to repeat
        record: IF-HAND
  REQ-01.1.4:
    title: Explain a refusal
    satisfied_by:
      DR-INTAKE-004:
        title: Refuse with a reason
        record: EL-INTAKE
      DR-WEB-003:
        title: Say what went wrong
        record: EL-WEB
        satisfied_by:
          DR-APP-001:
            title: Refuse in one form
            record: IF-APP
      DR-WLIB-002:
        title: Explain a refusal in place
        record: EL-WLIB
      DR-APP-001:
        title: Refuse in one form
        record: IF-APP
      DR-FAILURE-001:
        title: Report all three
        record: CC-FAILURE
  REQ-01.1.5:
    title: Accept personal notes
    satisfied_by:
      DR-INTAKE-007:
        title: "Take one person's notes"
        record: EL-INTAKE
  REQ-01.1.6:
    title: Accept partly unreadable transcripts
    satisfied_by:
      DR-EXT-010:
        title: Leave out excluded passages
        record: EL-EXT
      DR-INTAKE-008:
        title: Mark unreadable passages
        record: EL-INTAKE
      DR-WREAD-002:
        title: Show what was inferred
        record: EL-WREAD
  REQ-01.2.1:
    title: Capture conversation context
    satisfied_by:
      DR-INTAKE-005:
        title: Read the heading
        record: EL-INTAKE
      DR-WLIB-001:
        title: Add a conversation in one place
        record: EL-WLIB
  REQ-01.2.2:
    title: Use known participants
    satisfied_by:
      DR-SPEAK-005:
        title: Use known participants
        record: EL-SPEAK
  REQ-01.2.3:
    title: "Record the conversation's kind"
    satisfied_by:
      DR-INTAKE-006:
        title: Record the kind
        record: EL-INTAKE
      DR-WLIB-001:
        title: Add a conversation in one place
        record: EL-WLIB
  REQ-01.3.1:
    title: Group conversations into projects
    satisfied_by:
      DR-TEAMS-003:
        title: Give each conversation one home
        record: EL-TEAMS
      DR-PROJ-001:
        title: Tell home from reference
        record: DA-PROJ
  REQ-01.3.2:
    title: Keep trial runs apart from real work
    satisfied_by:
      DR-TEAMS-009:
        title: Set trial projects apart
        record: EL-TEAMS
  REQ-01.4.2:
    title: Keep the link to the recording
    satisfied_by:
      DR-INTAKE-009:
        title: Keep what the transcriber knew
        record: EL-INTAKE
      DR-HANDDOC-001:
        title: Point into the text
        record: DA-HANDDOC
  REQ-01.4.3:
    title: Keep what the transcriber knew
    satisfied_by:
      DR-INTAKE-009:
        title: Keep what the transcriber knew
        record: EL-INTAKE
      DR-SPEAK-006:
        title: Keep given labels
        record: EL-SPEAK
  REQ-01.4.4:
    title: Accept transcripts from another program
    satisfied_by:
      DR-INTAKE-012:
        title: Treat programs and people alike
        record: EL-INTAKE
      DR-SIGNIN-002:
        title: Give each program its own credential
        record: EL-SIGNIN
      DR-HAND-001:
        title: Need only the text
        record: IF-HAND
  REQ-01.4.5:
    title: Record the source recording
    satisfied_by:
      DR-INTAKE-010:
        title: "Keep the recording's identity"
        record: EL-INTAKE
      DR-CONV-001:
        title: Keep context as a lasting record
        record: DA-CONV
  REQ-01.4.6:
    title: Report inconsistent timing and turns
    satisfied_by:
      DR-INTAKE-011:
        title: Report contradictions
        record: EL-INTAKE
  REQ-01.5.1:
    title: Support English as standard
    satisfied_by:
      DR-EN-001:
        title: Come with the service
        record: EL-EN
  REQ-01.5.2:
    title: Add languages without changing the system
    satisfied_by:
      DR-EN-002:
        title: Have the same shape as a plugin
        record: EL-EN
      DR-PACKS-002:
        title: Make languages look alike
        record: EL-PACKS
      DR-SYS-013:
        title: Add a language without changing the system
        record: EL-SYS
        satisfied_by:
          DR-LANG-001:
            title: Stand alone
            record: EL-LANG
          DR-SVC-004:
            title: Find plugins when it starts
            record: EL-SVC
            satisfied_by:
              DR-PACKS-001:
                title: Check each pack at start
                record: EL-PACKS
              DR-PLUGIN-002:
                title: Refuse what does not fit
                record: IF-PLUGIN
      DR-PLUGIN-001:
        title: Be all that differs
        record: IF-PLUGIN
        satisfied_by:
          DR-LCONV-001:
            title: Say how words are divided
            record: EL-LCONV
          DR-LGUIDE-001:
            title: Give examples for the standard lenses
            record: EL-LGUIDE
  REQ-01.5.3:
    title: Flag unsupported languages
    satisfied_by:
      DR-ROUTE-001:
        title: Identify the language of each passage
        record: EL-ROUTE
      DR-ROUTE-002:
        title: Flag what is not supported
        record: EL-ROUTE
      DR-WREAD-002:
        title: Show what was inferred
        record: EL-WREAD
  REQ-01.5.4:
    title: Quote in the original language
    satisfied_by:
      DR-LANGQ-001:
        title: Quote as spoken
        record: CC-LANGQ
  REQ-01.5.5:
    title: Handle conversations that mix languages
    satisfied_by:
      DR-ROUTE-001:
        title: Identify the language of each passage
        record: EL-ROUTE
      DR-ROUTE-002:
        title: Flag what is not supported
        record: EL-ROUTE
standalone: {}
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-01.1.1:
    title: Accept transcripts in any labeling state
    satisfied_by:
      DR-INTAKE-001:
        title: Accept any labeling state
        record: EL-INTAKE
      DR-HAND-001:
        title: Need only the text
        record: IF-HAND
  REQ-01.1.2:
    title: Preserve the original verbatim
    satisfied_by:
      DR-INTAKE-002:
        title: Keep the text before reading it
        record: EL-INTAKE
      DR-LASTING-003:
        title: Refuse a changed original
        record: EL-LASTING
      DR-SYS-001:
        title: Keep every original unchanged
        record: EL-SYS
  REQ-01.1.3:
    title: Recognize a repeat submission
    satisfied_by:
      DR-INTAKE-003:
        title: Recognize a repeat
        record: EL-INTAKE
      DR-HAND-002:
        title: Be safe to repeat
        record: IF-HAND
  REQ-01.1.4:
    title: Explain a refusal
    satisfied_by:
      DR-INTAKE-004:
        title: Refuse with a reason
        record: EL-INTAKE
      DR-WEB-003:
        title: Say what went wrong
        record: EL-WEB
        satisfied_by:
          DR-APP-001:
            title: Refuse in one form
            record: IF-APP
      DR-WLIB-002:
        title: Explain a refusal in place
        record: EL-WLIB
      DR-APP-001:
        title: Refuse in one form
        record: IF-APP
      DR-FAILURE-001:
        title: Report all three
        record: CC-FAILURE
  REQ-01.1.5:
    title: Accept personal notes
    satisfied_by:
      DR-INTAKE-007:
        title: "Take one person's notes"
        record: EL-INTAKE
  REQ-01.1.6:
    title: Accept partly unreadable transcripts
    satisfied_by:
      DR-EXT-010:
        title: Leave out excluded passages
        record: EL-EXT
      DR-INTAKE-008:
        title: Mark unreadable passages
        record: EL-INTAKE
      DR-WREAD-002:
        title: Show what was inferred
        record: EL-WREAD
  REQ-01.2.1:
    title: Capture conversation context
    satisfied_by:
      DR-INTAKE-005:
        title: Read the heading
        record: EL-INTAKE
      DR-WLIB-001:
        title: Add a conversation in one place
        record: EL-WLIB
  REQ-01.2.2:
    title: Use known participants
    satisfied_by:
      DR-SPEAK-005:
        title: Use known participants
        record: EL-SPEAK
  REQ-01.2.3:
    title: "Record the conversation's kind"
    satisfied_by:
      DR-INTAKE-006:
        title: Record the kind
        record: EL-INTAKE
      DR-WLIB-001:
        title: Add a conversation in one place
        record: EL-WLIB
  REQ-01.3.1:
    title: Group conversations into projects
    satisfied_by:
      DR-TEAMS-003:
        title: Give each conversation one home
        record: EL-TEAMS
      DR-PROJ-001:
        title: Tell home from reference
        record: DA-PROJ
  REQ-01.3.2:
    title: Keep trial runs apart from real work
    satisfied_by:
      DR-TEAMS-009:
        title: Set trial projects apart
        record: EL-TEAMS
  REQ-01.4.2:
    title: Keep the link to the recording
    satisfied_by:
      DR-INTAKE-009:
        title: Keep what the transcriber knew
        record: EL-INTAKE
      DR-HANDDOC-001:
        title: Point into the text
        record: DA-HANDDOC
  REQ-01.4.3:
    title: Keep what the transcriber knew
    satisfied_by:
      DR-INTAKE-009:
        title: Keep what the transcriber knew
        record: EL-INTAKE
      DR-SPEAK-006:
        title: Keep given labels
        record: EL-SPEAK
  REQ-01.4.4:
    title: Accept transcripts from another program
    satisfied_by:
      DR-INTAKE-012:
        title: Treat programs and people alike
        record: EL-INTAKE
      DR-SIGNIN-002:
        title: Give each program its own credential
        record: EL-SIGNIN
      DR-HAND-001:
        title: Need only the text
        record: IF-HAND
  REQ-01.4.5:
    title: Record the source recording
    satisfied_by:
      DR-INTAKE-010:
        title: "Keep the recording's identity"
        record: EL-INTAKE
      DR-CONV-001:
        title: Keep context as a lasting record
        record: DA-CONV
  REQ-01.4.6:
    title: Report inconsistent timing and turns
    satisfied_by:
      DR-INTAKE-011:
        title: Report contradictions
        record: EL-INTAKE
  REQ-01.5.1:
    title: Support English as standard
    satisfied_by:
      DR-EN-001:
        title: Come with the service
        record: EL-EN
  REQ-01.5.2:
    title: Add languages without changing the system
    satisfied_by:
      DR-EN-002:
        title: Have the same shape as a plugin
        record: EL-EN
      DR-PACKS-002:
        title: Make languages look alike
        record: EL-PACKS
      DR-SYS-013:
        title: Add a language without changing the system
        record: EL-SYS
        satisfied_by:
          DR-LANG-001:
            title: Stand alone
            record: EL-LANG
          DR-SVC-004:
            title: Find plugins when it starts
            record: EL-SVC
            satisfied_by:
              DR-PACKS-001:
                title: Check each pack at start
                record: EL-PACKS
              DR-PLUGIN-002:
                title: Refuse what does not fit
                record: IF-PLUGIN
      DR-PLUGIN-001:
        title: Be all that differs
        record: IF-PLUGIN
        satisfied_by:
          DR-LCONV-001:
            title: Say how words are divided
            record: EL-LCONV
          DR-LGUIDE-001:
            title: Give examples for the standard lenses
            record: EL-LGUIDE
  REQ-01.5.3:
    title: Flag unsupported languages
    satisfied_by:
      DR-ROUTE-001:
        title: Identify the language of each passage
        record: EL-ROUTE
      DR-ROUTE-002:
        title: Flag what is not supported
        record: EL-ROUTE
      DR-WREAD-002:
        title: Show what was inferred
        record: EL-WREAD
  REQ-01.5.4:
    title: Quote in the original language
    satisfied_by:
      DR-LANGQ-001:
        title: Quote as spoken
        record: CC-LANGQ
  REQ-01.5.5:
    title: Handle conversations that mix languages
    satisfied_by:
      DR-ROUTE-001:
        title: Identify the language of each passage
        record: EL-ROUTE
      DR-ROUTE-002:
        title: Flag what is not supported
        record: EL-ROUTE
standalone: {}
```
<!-- end map -->
