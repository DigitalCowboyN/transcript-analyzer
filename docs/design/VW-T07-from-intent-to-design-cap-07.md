# VW-T07 From intent to design, CAP-07

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-07
- **Concern:** Which design requirements meet each requirement of "Share and hand off findings".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-07.1.1:
    title: Export a conversation or a project
    satisfied_by:
      DR-EXPORT-001:
        title: Export with evidence and origin
        record: EL-EXPORT
  REQ-07.1.2:
    title: Readable by people and by tools
    satisfied_by:
      DR-EXPORT-002:
        title: Write for readers and for programs
        record: EL-EXPORT
  REQ-07.1.3:
    title: Stable exports
    satisfied_by:
      DR-EXPORT-003:
        title: Write the same thing the same way
        record: EL-EXPORT
      DR-BUNDLE-001:
        title: Fix the order
        record: IF-BUNDLE
      DR-REPEAT-001:
        title: Be repeatable around the model
        record: CC-REPEAT
  REQ-07.1.4:
    title: Choose what to include
    satisfied_by:
      DR-EXPORT-004:
        title: Export only what is chosen
        record: EL-EXPORT
      DR-WSHARE-001:
        title: Choose what goes out
        record: EL-WSHARE
  REQ-07.1.5:
    title: Bring back the durable work
    satisfied_by:
      DR-EXPORT-005:
        title: Bring a project back
        record: EL-EXPORT
  REQ-07.2.1:
    title: Give tools direct access
    satisfied_by:
      DR-API-003:
        title: Offer tools the same reads as the app
        record: EL-API
  REQ-07.2.2:
    title: Describe what findings contain
    satisfied_by:
      DR-API-002:
        title: Publish its description
        record: EL-API
      DR-TOOLS-001:
        title: Name the description version
        record: IF-TOOLS
  REQ-07.2.3:
    title: Tell tools when findings change
    satisfied_by:
      DR-NOTICE-002:
        title: Tell connected tools
        record: EL-NOTICE
      DR-NOTICE-005:
        title: Go on where it stopped
        record: EL-NOTICE
  REQ-07.3.1:
    title: Share a project
    satisfied_by:
      DR-PERMS-003:
        title: Honor project sharing
        record: EL-PERMS
  REQ-07.3.2:
    title: "Show colleagues' changes promptly"
    satisfied_by:
      DR-API-004:
        title: Push changes to viewers
        record: EL-API
      DR-WLIVE-001:
        title: "Show others' changes"
        record: EL-WLIVE
  REQ-07.3.3:
    title: Discuss in place
    satisfied_by:
      DR-TALK-001:
        title: Keep notes in place
        record: EL-TALK
  REQ-07.3.4:
    title: "Lose no one's correction"
    satisfied_by:
      DR-CORR-006:
        title: Keep both of two conflicting changes
        record: EL-CORR
      DR-REVIEW-003:
        title: Queue conflicts and offers
        record: EL-REVIEW
      DR-WDESK-003:
        title: Choose between conflicting changes
        record: EL-WDESK
      DR-WFIX-004:
        title: Send what the person saw
        record: EL-WFIX
      DR-APP-003:
        title: Carry the version a change was made on
        record: IF-APP
  REQ-07.4.1:
    title: Share chosen findings for reading
    satisfied_by:
      DR-SHARE-001:
        title: Show only what was chosen
        record: EL-SHARE
      DR-WSHARE-002:
        title: Show a shared reading
        record: EL-WSHARE
      DR-READ-001:
        title: Need more than a guessable link
        record: IF-READ
  REQ-07.4.2:
    title: Date what is shared
    satisfied_by:
      DR-SHARE-002:
        title: Date what is shown
        record: EL-SHARE
      DR-WSHARE-002:
        title: Show a shared reading
        record: EL-WSHARE
standalone: {}
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-07.1.1:
    title: Export a conversation or a project
    satisfied_by:
      DR-EXPORT-001:
        title: Export with evidence and origin
        record: EL-EXPORT
  REQ-07.1.2:
    title: Readable by people and by tools
    satisfied_by:
      DR-EXPORT-002:
        title: Write for readers and for programs
        record: EL-EXPORT
  REQ-07.1.3:
    title: Stable exports
    satisfied_by:
      DR-EXPORT-003:
        title: Write the same thing the same way
        record: EL-EXPORT
      DR-BUNDLE-001:
        title: Fix the order
        record: IF-BUNDLE
      DR-REPEAT-001:
        title: Be repeatable around the model
        record: CC-REPEAT
  REQ-07.1.4:
    title: Choose what to include
    satisfied_by:
      DR-EXPORT-004:
        title: Export only what is chosen
        record: EL-EXPORT
      DR-WSHARE-001:
        title: Choose what goes out
        record: EL-WSHARE
  REQ-07.1.5:
    title: Bring back the durable work
    satisfied_by:
      DR-EXPORT-005:
        title: Bring a project back
        record: EL-EXPORT
  REQ-07.2.1:
    title: Give tools direct access
    satisfied_by:
      DR-API-003:
        title: Offer tools the same reads as the app
        record: EL-API
  REQ-07.2.2:
    title: Describe what findings contain
    satisfied_by:
      DR-API-002:
        title: Publish its description
        record: EL-API
      DR-TOOLS-001:
        title: Name the description version
        record: IF-TOOLS
  REQ-07.2.3:
    title: Tell tools when findings change
    satisfied_by:
      DR-NOTICE-002:
        title: Tell connected tools
        record: EL-NOTICE
      DR-NOTICE-005:
        title: Go on where it stopped
        record: EL-NOTICE
  REQ-07.3.1:
    title: Share a project
    satisfied_by:
      DR-PERMS-003:
        title: Honor project sharing
        record: EL-PERMS
  REQ-07.3.2:
    title: "Show colleagues' changes promptly"
    satisfied_by:
      DR-API-004:
        title: Push changes to viewers
        record: EL-API
      DR-WLIVE-001:
        title: "Show others' changes"
        record: EL-WLIVE
  REQ-07.3.3:
    title: Discuss in place
    satisfied_by:
      DR-TALK-001:
        title: Keep notes in place
        record: EL-TALK
  REQ-07.3.4:
    title: "Lose no one's correction"
    satisfied_by:
      DR-CORR-006:
        title: Keep both of two conflicting changes
        record: EL-CORR
      DR-REVIEW-003:
        title: Queue conflicts and offers
        record: EL-REVIEW
      DR-WDESK-003:
        title: Choose between conflicting changes
        record: EL-WDESK
      DR-WFIX-004:
        title: Send what the person saw
        record: EL-WFIX
      DR-APP-003:
        title: Carry the version a change was made on
        record: IF-APP
  REQ-07.4.1:
    title: Share chosen findings for reading
    satisfied_by:
      DR-SHARE-001:
        title: Show only what was chosen
        record: EL-SHARE
      DR-WSHARE-002:
        title: Show a shared reading
        record: EL-WSHARE
      DR-READ-001:
        title: Need more than a guessable link
        record: IF-READ
  REQ-07.4.2:
    title: Date what is shared
    satisfied_by:
      DR-SHARE-002:
        title: Date what is shown
        record: EL-SHARE
      DR-WSHARE-002:
        title: Show a shared reading
        record: EL-WSHARE
standalone: {}
```
<!-- end map -->
