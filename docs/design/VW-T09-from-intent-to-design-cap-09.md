# VW-T09 From intent to design, CAP-09

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-09
- **Concern:** Which design requirements meet each requirement of "Protect participants".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-09.1.1:
    title: Restrict access
    satisfied_by:
      DR-GOLD-003:
        title: Keep real conversations out of the public part
        record: EL-GOLD
      DR-NOTICE-003:
        title: Carry no conversation content
        record: EL-NOTICE
      DR-PERMS-004:
        title: Refuse by default
        record: EL-PERMS
      DR-SYS-005:
        title: Admit only allowed people and programs
        record: EL-SYS
        satisfied_by:
          DR-ACCESS-001:
            title: Answer from current facts
            record: EL-ACCESS
            satisfied_by:
              DR-SIGNIN-001:
                title: Leave passwords to the identity provider
                record: EL-SIGNIN
              DR-SIGNIN-003:
                title: End sessions
                record: EL-SIGNIN
              DR-MAY-001:
                title: Ask on every request
                record: IF-MAY
          DR-API-001:
            title: Refuse the unnamed
            record: EL-API
          DR-SIGNIN-002:
            title: Give each program its own credential
            record: EL-SIGNIN
          DR-STORE-001:
            title: Mark every row with its project
            record: EL-STORE
            satisfied_by:
              DR-INDEX-002:
                title: Keep to the project inside the search
                record: EL-INDEX
              DR-RECS-001:
                title: Name the project
                record: IF-RECS
              DR-RECS-002:
                title: Separate the right to remove
                record: IF-RECS
              DR-DBHOST-001:
                title: Talk only to the application host
                record: ND-DBHOST
          DR-STORE-003:
            title: Encrypt what it holds
            record: EL-STORE
            satisfied_by:
              DR-COPY-001:
                title: Keep the key elsewhere
                record: IF-COPY
          DR-SVC-001:
            title: Be the only way to the store
            record: EL-SVC
          DR-SYN-001:
            title: Stay inside what the asker may see
            record: EL-SYN
          DR-WEB-001:
            title: Decide nothing about access
            record: EL-WEB
          DR-WEB-002:
            title: Keep no conversation content on the device
            record: EL-WEB
          DR-APP-002:
            title: Hide what exists
            record: IF-APP
          DR-LIVE-002:
            title: End with access
            record: IF-LIVE
          DR-READ-001:
            title: Need more than a guessable link
            record: IF-READ
          DR-PRIVACY-002:
            title: Encrypt on the way
            record: CC-PRIVACY
      DR-EVALRT-001:
        title: Keep the private part here
        record: ND-EVALRT
      DR-PROD-001:
        title: One door
        record: ND-PROD
      DR-PRIVACY-001:
        title: Keep content out of side channels
        record: CC-PRIVACY
  REQ-09.1.2:
    title: Record access
    satisfied_by:
      DR-LOOKS-001:
        title: Record views and exports
        record: EL-LOOKS
  REQ-09.2.1:
    title: Use only approved outside services
    satisfied_by:
      DR-GATE-001:
        title: Refuse what is not approved
        record: EL-GATE
      DR-SYS-006:
        title: Send content only to approved services
        record: EL-SYS
        satisfied_by:
          DR-REACH-001:
            title: Be the only way out for content
            record: EL-REACH
          DR-AIP-001:
            title: Keep its credential out of reach
            record: IF-AIP
          DR-UI-002:
            title: Never act on content unasked
            record: IF-UI
          DR-PRIVACY-003:
            title: Keep secrets out of reach
            record: CC-PRIVACY
      DR-WOWN-001:
        title: Show where content goes
        record: EL-WOWN
  REQ-09.2.2:
    title: Disclose where content goes
    satisfied_by:
      DR-GATE-003:
        title: Record what went where
        record: EL-GATE
        satisfied_by:
          DR-OUTSIDE-001:
            title: Name every conversation used
            record: IF-OUTSIDE
      DR-WOWN-001:
        title: Show where content goes
        record: EL-WOWN
  REQ-09.2.3:
    title: Keep content no longer than allowed
    satisfied_by:
      DR-REMOVE-005:
        title: Remove on time
        record: EL-REMOVE
  REQ-09.3.1:
    title: Remove a conversation completely
    satisfied_by:
      DR-REMOVE-001:
        title: Remove a conversation with everything from it
        record: EL-REMOVE
      DR-SYS-012:
        title: Remove completely
        record: EL-SYS
        satisfied_by:
          DR-BACKUP-003:
            title: Let removals reach the copies
            record: EL-BACKUP
          DR-BACKUP-004:
            title: Send removal records ahead
            record: EL-BACKUP
          DR-OPREC-001:
            title: Keep operating facts apart from content
            record: EL-OPREC
          DR-RECS-002:
            title: Separate the right to remove
            record: IF-RECS
          DR-UI-002:
            title: Never act on content unasked
            record: IF-UI
          DR-RUNS-002:
            title: Not run what is being removed
            record: SM-RUNS
      DR-GONE-001:
        title: Hold nothing removed
        record: DA-GONE
  REQ-09.3.2:
    title: Remove a participant
    satisfied_by:
      DR-REMOVE-002:
        title: "Remove a participant's words"
        record: EL-REMOVE
      DR-SYS-012:
        title: Remove completely
        record: EL-SYS
        satisfied_by:
          DR-BACKUP-003:
            title: Let removals reach the copies
            record: EL-BACKUP
          DR-BACKUP-004:
            title: Send removal records ahead
            record: EL-BACKUP
          DR-OPREC-001:
            title: Keep operating facts apart from content
            record: EL-OPREC
          DR-RECS-002:
            title: Separate the right to remove
            record: IF-RECS
          DR-UI-002:
            title: Never act on content unasked
            record: IF-UI
          DR-RUNS-002:
            title: Not run what is being removed
            record: SM-RUNS
      DR-GONE-001:
        title: Hold nothing removed
        record: DA-GONE
  REQ-09.3.3:
    title: Confirm removal
    satisfied_by:
      DR-REMOVE-004:
        title: Confirm what went
        record: EL-REMOVE
      DR-WOWN-004:
        title: Confirm a removal
        record: EL-WOWN
  REQ-09.3.4:
    title: Remove a project completely
    satisfied_by:
      DR-REMOVE-003:
        title: Remove a project
        record: EL-REMOVE
      DR-SYS-012:
        title: Remove completely
        record: EL-SYS
        satisfied_by:
          DR-BACKUP-003:
            title: Let removals reach the copies
            record: EL-BACKUP
          DR-BACKUP-004:
            title: Send removal records ahead
            record: EL-BACKUP
          DR-OPREC-001:
            title: Keep operating facts apart from content
            record: EL-OPREC
          DR-RECS-002:
            title: Separate the right to remove
            record: IF-RECS
          DR-UI-002:
            title: Never act on content unasked
            record: IF-UI
          DR-RUNS-002:
            title: Not run what is being removed
            record: SM-RUNS
  REQ-09.4.1:
    title: Replace identifying details
    satisfied_by:
      DR-MASK-001:
        title: Replace what identifies
        record: EL-MASK
      DR-WSHARE-001:
        title: Choose what goes out
        record: EL-WSHARE
  REQ-09.4.2:
    title: Keep stand-ins consistent
    satisfied_by:
      DR-MASK-002:
        title: Use one stand-in for each person
        record: EL-MASK
  REQ-09.5.1:
    title: Record permitted uses
    satisfied_by:
      DR-USES-001:
        title: Record permitted uses
        record: EL-USES
      DR-WTEAM-003:
        title: Record what participants agreed to
        record: EL-WTEAM
  REQ-09.5.2:
    title: Refuse uses not permitted
    satisfied_by:
      DR-DELIV-001:
        title: Check permitted uses on the way out
        record: EL-DELIV
      DR-GATE-002:
        title: Check permitted uses before sending
        record: EL-GATE
        satisfied_by:
          DR-OUTSIDE-001:
            title: Name every conversation used
            record: IF-OUTSIDE
      DR-GOLD-003:
        title: Keep real conversations out of the public part
        record: EL-GOLD
      DR-PROMOTE-001:
        title: Promote only what is permitted and reviewed
        record: EL-PROMOTE
      DR-USES-002:
        title: Refuse what was not agreed
        record: EL-USES
      DR-AIT-001:
        title: Carry only test content
        record: IF-AIT
      DR-EVALRT-001:
        title: Keep the private part here
        record: ND-EVALRT
      DR-TESTENV-001:
        title: Hold no real conversation
        record: ND-TESTENV
standalone: {}
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-09.1.1:
    title: Restrict access
    satisfied_by:
      DR-GOLD-003:
        title: Keep real conversations out of the public part
        record: EL-GOLD
      DR-NOTICE-003:
        title: Carry no conversation content
        record: EL-NOTICE
      DR-PERMS-004:
        title: Refuse by default
        record: EL-PERMS
      DR-SYS-005:
        title: Admit only allowed people and programs
        record: EL-SYS
        satisfied_by:
          DR-ACCESS-001:
            title: Answer from current facts
            record: EL-ACCESS
            satisfied_by:
              DR-SIGNIN-001:
                title: Leave passwords to the identity provider
                record: EL-SIGNIN
              DR-SIGNIN-003:
                title: End sessions
                record: EL-SIGNIN
              DR-MAY-001:
                title: Ask on every request
                record: IF-MAY
          DR-API-001:
            title: Refuse the unnamed
            record: EL-API
          DR-SIGNIN-002:
            title: Give each program its own credential
            record: EL-SIGNIN
          DR-STORE-001:
            title: Mark every row with its project
            record: EL-STORE
            satisfied_by:
              DR-INDEX-002:
                title: Keep to the project inside the search
                record: EL-INDEX
              DR-RECS-001:
                title: Name the project
                record: IF-RECS
              DR-RECS-002:
                title: Separate the right to remove
                record: IF-RECS
              DR-DBHOST-001:
                title: Talk only to the application host
                record: ND-DBHOST
          DR-STORE-003:
            title: Encrypt what it holds
            record: EL-STORE
            satisfied_by:
              DR-COPY-001:
                title: Keep the key elsewhere
                record: IF-COPY
          DR-SVC-001:
            title: Be the only way to the store
            record: EL-SVC
          DR-SYN-001:
            title: Stay inside what the asker may see
            record: EL-SYN
          DR-WEB-001:
            title: Decide nothing about access
            record: EL-WEB
          DR-WEB-002:
            title: Keep no conversation content on the device
            record: EL-WEB
          DR-APP-002:
            title: Hide what exists
            record: IF-APP
          DR-LIVE-002:
            title: End with access
            record: IF-LIVE
          DR-READ-001:
            title: Need more than a guessable link
            record: IF-READ
          DR-PRIVACY-002:
            title: Encrypt on the way
            record: CC-PRIVACY
      DR-EVALRT-001:
        title: Keep the private part here
        record: ND-EVALRT
      DR-PROD-001:
        title: One door
        record: ND-PROD
      DR-PRIVACY-001:
        title: Keep content out of side channels
        record: CC-PRIVACY
  REQ-09.1.2:
    title: Record access
    satisfied_by:
      DR-LOOKS-001:
        title: Record views and exports
        record: EL-LOOKS
  REQ-09.2.1:
    title: Use only approved outside services
    satisfied_by:
      DR-GATE-001:
        title: Refuse what is not approved
        record: EL-GATE
      DR-SYS-006:
        title: Send content only to approved services
        record: EL-SYS
        satisfied_by:
          DR-REACH-001:
            title: Be the only way out for content
            record: EL-REACH
          DR-AIP-001:
            title: Keep its credential out of reach
            record: IF-AIP
          DR-UI-002:
            title: Never act on content unasked
            record: IF-UI
          DR-PRIVACY-003:
            title: Keep secrets out of reach
            record: CC-PRIVACY
      DR-WOWN-001:
        title: Show where content goes
        record: EL-WOWN
  REQ-09.2.2:
    title: Disclose where content goes
    satisfied_by:
      DR-GATE-003:
        title: Record what went where
        record: EL-GATE
        satisfied_by:
          DR-OUTSIDE-001:
            title: Name every conversation used
            record: IF-OUTSIDE
      DR-WOWN-001:
        title: Show where content goes
        record: EL-WOWN
  REQ-09.2.3:
    title: Keep content no longer than allowed
    satisfied_by:
      DR-REMOVE-005:
        title: Remove on time
        record: EL-REMOVE
  REQ-09.3.1:
    title: Remove a conversation completely
    satisfied_by:
      DR-REMOVE-001:
        title: Remove a conversation with everything from it
        record: EL-REMOVE
      DR-SYS-012:
        title: Remove completely
        record: EL-SYS
        satisfied_by:
          DR-BACKUP-003:
            title: Let removals reach the copies
            record: EL-BACKUP
          DR-BACKUP-004:
            title: Send removal records ahead
            record: EL-BACKUP
          DR-OPREC-001:
            title: Keep operating facts apart from content
            record: EL-OPREC
          DR-RECS-002:
            title: Separate the right to remove
            record: IF-RECS
          DR-UI-002:
            title: Never act on content unasked
            record: IF-UI
          DR-RUNS-002:
            title: Not run what is being removed
            record: SM-RUNS
      DR-GONE-001:
        title: Hold nothing removed
        record: DA-GONE
  REQ-09.3.2:
    title: Remove a participant
    satisfied_by:
      DR-REMOVE-002:
        title: "Remove a participant's words"
        record: EL-REMOVE
      DR-SYS-012:
        title: Remove completely
        record: EL-SYS
        satisfied_by:
          DR-BACKUP-003:
            title: Let removals reach the copies
            record: EL-BACKUP
          DR-BACKUP-004:
            title: Send removal records ahead
            record: EL-BACKUP
          DR-OPREC-001:
            title: Keep operating facts apart from content
            record: EL-OPREC
          DR-RECS-002:
            title: Separate the right to remove
            record: IF-RECS
          DR-UI-002:
            title: Never act on content unasked
            record: IF-UI
          DR-RUNS-002:
            title: Not run what is being removed
            record: SM-RUNS
      DR-GONE-001:
        title: Hold nothing removed
        record: DA-GONE
  REQ-09.3.3:
    title: Confirm removal
    satisfied_by:
      DR-REMOVE-004:
        title: Confirm what went
        record: EL-REMOVE
      DR-WOWN-004:
        title: Confirm a removal
        record: EL-WOWN
  REQ-09.3.4:
    title: Remove a project completely
    satisfied_by:
      DR-REMOVE-003:
        title: Remove a project
        record: EL-REMOVE
      DR-SYS-012:
        title: Remove completely
        record: EL-SYS
        satisfied_by:
          DR-BACKUP-003:
            title: Let removals reach the copies
            record: EL-BACKUP
          DR-BACKUP-004:
            title: Send removal records ahead
            record: EL-BACKUP
          DR-OPREC-001:
            title: Keep operating facts apart from content
            record: EL-OPREC
          DR-RECS-002:
            title: Separate the right to remove
            record: IF-RECS
          DR-UI-002:
            title: Never act on content unasked
            record: IF-UI
          DR-RUNS-002:
            title: Not run what is being removed
            record: SM-RUNS
  REQ-09.4.1:
    title: Replace identifying details
    satisfied_by:
      DR-MASK-001:
        title: Replace what identifies
        record: EL-MASK
      DR-WSHARE-001:
        title: Choose what goes out
        record: EL-WSHARE
  REQ-09.4.2:
    title: Keep stand-ins consistent
    satisfied_by:
      DR-MASK-002:
        title: Use one stand-in for each person
        record: EL-MASK
  REQ-09.5.1:
    title: Record permitted uses
    satisfied_by:
      DR-USES-001:
        title: Record permitted uses
        record: EL-USES
      DR-WTEAM-003:
        title: Record what participants agreed to
        record: EL-WTEAM
  REQ-09.5.2:
    title: Refuse uses not permitted
    satisfied_by:
      DR-DELIV-001:
        title: Check permitted uses on the way out
        record: EL-DELIV
      DR-GATE-002:
        title: Check permitted uses before sending
        record: EL-GATE
        satisfied_by:
          DR-OUTSIDE-001:
            title: Name every conversation used
            record: IF-OUTSIDE
      DR-GOLD-003:
        title: Keep real conversations out of the public part
        record: EL-GOLD
      DR-PROMOTE-001:
        title: Promote only what is permitted and reviewed
        record: EL-PROMOTE
      DR-USES-002:
        title: Refuse what was not agreed
        record: EL-USES
      DR-AIT-001:
        title: Carry only test content
        record: IF-AIT
      DR-EVALRT-001:
        title: Keep the private part here
        record: ND-EVALRT
      DR-TESTENV-001:
        title: Hold no real conversation
        record: ND-TESTENV
standalone: {}
```
<!-- end map -->
