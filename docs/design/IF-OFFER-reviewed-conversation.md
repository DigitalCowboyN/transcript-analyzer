# IF-OFFER Reviewed conversation

- **Kind:** Call
- **Provided by:** EL-SVC
- **Used by:** EL-PROMOTE
- **Carries:** DA-CONV, DA-ORIG, DA-FINDING, DA-PERMIT
- **Responsibility:** Give a reviewed conversation and its corrected findings for use as a reference answer.

## Definition

Takes a conversation. Returns its original, context, speakers, and findings as corrected. Refused
when its permitted uses do not allow it, or when findings are left that nobody reviewed.
