# IF-CHANGE Corrections

- **Kind:** Call
- **Provided by:** EL-CORR
- **Used by:** EL-API, EL-REVIEW, EL-COMP
- **Carries:** DA-FIX, DA-CHG
- **Responsibility:** Make, undo, and list people's changes.

## Definition

| Operation | Gives | Returns |
| --- | --- | --- |
| Correct | the change, its place, the version seen, the layer, a reason if any | the new version, or a conflict holding both |
| Undo | an entry in the history | the new version |
| Settle | a conflict and the side chosen | the new version |
| Offer | a personal correction | an offer in the team's review queue |
| Accept or decline | an offer | the new version, or the declined offer |
| History | a finding or passage | every entry with who, when, what, and why |
| Corrections for | a conversation, a layer, and a run's findings | which correction applies to which finding, and those that fit none |
| Open matters | a project | corrections in conflict, offered, or that do not fit |
