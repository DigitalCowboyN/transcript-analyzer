# SC-ENTERING Sign in and open a link from a colleague

- **Realizes:** UC-09.1
- **Purpose:** Show what stands between an address and what it leads to.

## Steps

1. EX-MEMBER → EL-WEB: opens the address of a finding (IF-UI)
2. EL-WEB → EL-API: asks for it, with no credential (IF-APP)
3. EL-API → EL-SIGNIN: who is asking? Nobody known (IF-ASKER)
4. EL-SIGNIN → EX-IDP: sends the person to sign in, and learns who they are (IF-LOGIN)
5. EL-WEB → EL-API: asks again, signed in (IF-APP)
6. EL-API → EL-PERMS: may they view this? (IF-MAY)
7. EL-PERMS → EL-TEAMS: which teams and shared projects are theirs? (IF-GROUPS)
8. EL-API → EL-WEB: the finding; or the same reply as for one that does not exist (IF-APP)
