# VW-T11 From intent to design, CAP-11

- **Viewpoint:** Traceability
- **Applies to:** trace down from CAP-11
- **Concern:** Which design requirements meet each requirement of "Work as teams and individuals".

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-11.1.1:
    title: Personal and team spaces
    satisfied_by:
      DR-TEAMS-001:
        title: Give each person and team one space
        record: EL-TEAMS
  REQ-11.1.2:
    title: Personal work is private
    satisfied_by:
      DR-PERMS-002:
        title: Keep personal spaces private
        record: EL-PERMS
  REQ-11.1.3:
    title: Bring personal work to the team
    satisfied_by:
      DR-TEAMS-004:
        title: Bring personal work to a team
        record: EL-TEAMS
  REQ-11.1.4:
    title: Belong to several teams
    satisfied_by:
      DR-SYN-001:
        title: Stay inside what the asker may see
        record: EL-SYN
      DR-TEAMS-002:
        title: Keep teams apart
        record: EL-TEAMS
  REQ-11.2.1:
    title: Defaults by kind
    satisfied_by:
      DR-LENS-008:
        title: Choose defaults by kind
        record: EL-LENS
  REQ-11.2.2:
    title: Teams choose their defaults
    satisfied_by:
      DR-LENS-008:
        title: Choose defaults by kind
        record: EL-LENS
      DR-WTEAM-002:
        title: Choose defaults
        record: EL-WTEAM
  REQ-11.2.3:
    title: A lens for personal notes
    satisfied_by:
      DR-LENS-007:
        title: Provide personal notes
        record: EL-LENS
  REQ-11.3.1:
    title: Use team material without copying
    satisfied_by:
      DR-TEAMS-005:
        title: Include by reference
        record: EL-TEAMS
      DR-PROJ-001:
        title: Tell home from reference
        record: DA-PROJ
  REQ-11.3.2:
    title: Add a personal layer
    satisfied_by:
      DR-CORR-007:
        title: Keep a personal layer apart
        record: EL-CORR
  REQ-11.3.3:
    title: Offer a personal change to the team
    satisfied_by:
      DR-CORR-008:
        title: Offer a personal change to the team
        record: EL-CORR
      DR-REVIEW-003:
        title: Queue conflicts and offers
        record: EL-REVIEW
  REQ-11.3.4:
    title: Leaving a team removes its material
    satisfied_by:
      DR-TEAMS-006:
        title: Drop references when membership ends
        record: EL-TEAMS
  REQ-11.4.1:
    title: Manage membership
    satisfied_by:
      DR-TEAMS-007:
        title: Let leads manage members
        record: EL-TEAMS
      DR-WTEAM-001:
        title: Manage members and rights
        record: EL-WTEAM
  REQ-11.4.2:
    title: Set what members may do
    satisfied_by:
      DR-PERMS-001:
        title: Know three rights
        record: EL-PERMS
      DR-WTEAM-001:
        title: Manage members and rights
        record: EL-WTEAM
  REQ-11.4.3:
    title: Handle a person leaving
    satisfied_by:
      DR-REMOVE-006:
        title: "Remove a leaver's space"
        record: EL-REMOVE
      DR-TEAMS-008:
        title: "Settle a leaver's space"
        record: EL-TEAMS
standalone: {}
```
<!-- end map -->

## Map

<!-- map: written from the records by `context-records index`; do not edit -->
```yaml
intent:
  REQ-11.1.1:
    title: Personal and team spaces
    satisfied_by:
      DR-TEAMS-001:
        title: Give each person and team one space
        record: EL-TEAMS
  REQ-11.1.2:
    title: Personal work is private
    satisfied_by:
      DR-PERMS-002:
        title: Keep personal spaces private
        record: EL-PERMS
  REQ-11.1.3:
    title: Bring personal work to the team
    satisfied_by:
      DR-TEAMS-004:
        title: Bring personal work to a team
        record: EL-TEAMS
  REQ-11.1.4:
    title: Belong to several teams
    satisfied_by:
      DR-SYN-001:
        title: Stay inside what the asker may see
        record: EL-SYN
      DR-TEAMS-002:
        title: Keep teams apart
        record: EL-TEAMS
  REQ-11.2.1:
    title: Defaults by kind
    satisfied_by:
      DR-LENS-008:
        title: Choose defaults by kind
        record: EL-LENS
  REQ-11.2.2:
    title: Teams choose their defaults
    satisfied_by:
      DR-LENS-008:
        title: Choose defaults by kind
        record: EL-LENS
      DR-WTEAM-002:
        title: Choose defaults
        record: EL-WTEAM
  REQ-11.2.3:
    title: A lens for personal notes
    satisfied_by:
      DR-LENS-007:
        title: Provide personal notes
        record: EL-LENS
  REQ-11.3.1:
    title: Use team material without copying
    satisfied_by:
      DR-TEAMS-005:
        title: Include by reference
        record: EL-TEAMS
      DR-PROJ-001:
        title: Tell home from reference
        record: DA-PROJ
  REQ-11.3.2:
    title: Add a personal layer
    satisfied_by:
      DR-CORR-007:
        title: Keep a personal layer apart
        record: EL-CORR
  REQ-11.3.3:
    title: Offer a personal change to the team
    satisfied_by:
      DR-CORR-008:
        title: Offer a personal change to the team
        record: EL-CORR
      DR-REVIEW-003:
        title: Queue conflicts and offers
        record: EL-REVIEW
  REQ-11.3.4:
    title: Leaving a team removes its material
    satisfied_by:
      DR-TEAMS-006:
        title: Drop references when membership ends
        record: EL-TEAMS
  REQ-11.4.1:
    title: Manage membership
    satisfied_by:
      DR-TEAMS-007:
        title: Let leads manage members
        record: EL-TEAMS
      DR-WTEAM-001:
        title: Manage members and rights
        record: EL-WTEAM
  REQ-11.4.2:
    title: Set what members may do
    satisfied_by:
      DR-PERMS-001:
        title: Know three rights
        record: EL-PERMS
      DR-WTEAM-001:
        title: Manage members and rights
        record: EL-WTEAM
  REQ-11.4.3:
    title: Handle a person leaving
    satisfied_by:
      DR-REMOVE-006:
        title: "Remove a leaver's space"
        record: EL-REMOVE
      DR-TEAMS-008:
        title: "Settle a leaver's space"
        record: EL-TEAMS
standalone: {}
```
<!-- end map -->
