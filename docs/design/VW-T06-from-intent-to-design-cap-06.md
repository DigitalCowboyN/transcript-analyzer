# VW-T06 From intent to design, CAP-06

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-06
- **Concern:** Which design requirements meet each requirement of "Synthesize across conversations".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-06.1.1:
    title: "Link a person's appearances"
    satisfied_by:
      DR-IDENT-001:
        title: "Link a person's appearances"
        record: EL-IDENT
  REQ-06.1.2:
    title: Confirm uncertain identity matches
    satisfied_by:
      DR-CORR-009:
        title: Take decisions on identities and themes
        record: EL-CORR
      DR-IDENT-002:
        title: Propose what is uncertain
        record: EL-IDENT
      DR-WDESK-002:
        title: Decide identity matches
        record: EL-WDESK
  REQ-06.1.3:
    title: Never link across projects
    satisfied_by:
      DR-IDENT-003:
        title: Stay within the project
        record: EL-IDENT
  REQ-06.1.4:
    title: "Merge, split, and alias identities"
    satisfied_by:
      DR-CORR-009:
        title: Take decisions on identities and themes
        record: EL-CORR
      DR-IDENT-004:
        title: "Keep to people's decisions"
        record: EL-IDENT
  REQ-06.2.1:
    title: Group name forms across conversations
    satisfied_by:
      DR-IDENT-005:
        title: Give each thing one name
        record: EL-IDENT
  REQ-06.3.1:
    title: Group similar findings into themes
    satisfied_by:
      DR-THEME-001:
        title: Group what says the same
        record: EL-THEME
  REQ-06.3.2:
    title: Show how widespread a theme is
    satisfied_by:
      DR-THEME-002:
        title: Count from members
        record: EL-THEME
  REQ-06.3.3:
    title: Filter and compare findings
    satisfied_by:
      DR-SEARCH-002:
        title: Filter and compare findings
        record: EL-SEARCH
      DR-WFIND-002:
        title: Filter and compare
        record: EL-WFIND
  REQ-06.4.1:
    title: Answer in plain language
    satisfied_by:
      DR-ASK-001:
        title: Answer in one piece
        record: EL-ASK
      DR-ASK-005:
        title: Let the model look for itself
        record: EL-ASK
  REQ-06.4.2:
    title: Cite every claim
    satisfied_by:
      DR-ASK-002:
        title: Drop claims without evidence
        record: EL-ASK
      DR-SYS-003:
        title: Rest everything shown on exact words
        record: EL-SYS
        satisfied_by:
          DR-GROUND-001:
            title: Copy evidence from the original
            record: EL-GROUND
            satisfied_by:
              DR-QUOTE-001:
                title: Find the same words
                record: EL-QUOTE
              DR-QUOTE-003:
                title: Find corrected words at their original place
                record: EL-QUOTE
          DR-SECOND-002:
            title: Hold back what is not supported
            record: EL-SECOND
          DR-PLACE-001:
            title: Be able to prove itself
            record: DA-PLACE
      DR-WASK-001:
        title: Show each claim with its citation
        record: EL-WASK
  REQ-06.4.3:
    title: Say when the conversations do not answer
    satisfied_by:
      DR-ASK-003:
        title: Admit when there is no answer
        record: EL-ASK
  REQ-06.5.1:
    title: Search what was said
    satisfied_by:
      DR-INDEX-001:
        title: Follow the text
        record: EL-INDEX
      DR-SEARCH-001:
        title: Find every passage
        record: EL-SEARCH
      DR-WASK-002:
        title: Search in the same place
        record: EL-WASK
standalone: {}
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-06.1.1:
    title: "Link a person's appearances"
    satisfied_by:
      DR-IDENT-001:
        title: "Link a person's appearances"
        record: EL-IDENT
  REQ-06.1.2:
    title: Confirm uncertain identity matches
    satisfied_by:
      DR-CORR-009:
        title: Take decisions on identities and themes
        record: EL-CORR
      DR-IDENT-002:
        title: Propose what is uncertain
        record: EL-IDENT
      DR-WDESK-002:
        title: Decide identity matches
        record: EL-WDESK
  REQ-06.1.3:
    title: Never link across projects
    satisfied_by:
      DR-IDENT-003:
        title: Stay within the project
        record: EL-IDENT
  REQ-06.1.4:
    title: "Merge, split, and alias identities"
    satisfied_by:
      DR-CORR-009:
        title: Take decisions on identities and themes
        record: EL-CORR
      DR-IDENT-004:
        title: "Keep to people's decisions"
        record: EL-IDENT
  REQ-06.2.1:
    title: Group name forms across conversations
    satisfied_by:
      DR-IDENT-005:
        title: Give each thing one name
        record: EL-IDENT
  REQ-06.3.1:
    title: Group similar findings into themes
    satisfied_by:
      DR-THEME-001:
        title: Group what says the same
        record: EL-THEME
  REQ-06.3.2:
    title: Show how widespread a theme is
    satisfied_by:
      DR-THEME-002:
        title: Count from members
        record: EL-THEME
  REQ-06.3.3:
    title: Filter and compare findings
    satisfied_by:
      DR-SEARCH-002:
        title: Filter and compare findings
        record: EL-SEARCH
      DR-WFIND-002:
        title: Filter and compare
        record: EL-WFIND
  REQ-06.4.1:
    title: Answer in plain language
    satisfied_by:
      DR-ASK-001:
        title: Answer in one piece
        record: EL-ASK
      DR-ASK-005:
        title: Let the model look for itself
        record: EL-ASK
  REQ-06.4.2:
    title: Cite every claim
    satisfied_by:
      DR-ASK-002:
        title: Drop claims without evidence
        record: EL-ASK
      DR-SYS-003:
        title: Rest everything shown on exact words
        record: EL-SYS
        satisfied_by:
          DR-GROUND-001:
            title: Copy evidence from the original
            record: EL-GROUND
            satisfied_by:
              DR-QUOTE-001:
                title: Find the same words
                record: EL-QUOTE
              DR-QUOTE-003:
                title: Find corrected words at their original place
                record: EL-QUOTE
          DR-SECOND-002:
            title: Hold back what is not supported
            record: EL-SECOND
          DR-PLACE-001:
            title: Be able to prove itself
            record: DA-PLACE
      DR-WASK-001:
        title: Show each claim with its citation
        record: EL-WASK
  REQ-06.4.3:
    title: Say when the conversations do not answer
    satisfied_by:
      DR-ASK-003:
        title: Admit when there is no answer
        record: EL-ASK
  REQ-06.5.1:
    title: Search what was said
    satisfied_by:
      DR-INDEX-001:
        title: Follow the text
        record: EL-INDEX
      DR-SEARCH-001:
        title: Find every passage
        record: EL-SEARCH
      DR-WASK-002:
        title: Search in the same place
        record: EL-WASK
standalone: {}
```
<!-- end map -->
