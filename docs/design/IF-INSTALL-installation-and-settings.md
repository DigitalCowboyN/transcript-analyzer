# IF-INSTALL Installation and settings

- **Kind:** User
- **Provided by:** EL-SYS
- **Used by:** EX-OWNER
- **Technology:** Settings files, command line
- **Responsibility:** Let the owner install, configure, upgrade, and start the system and its language plugins.

## Definition

| Setting | Decides |
| --- | --- |
| Access to outside services | production or testing, and where each credential is found |
| Identity provider, mail service, backup storage | which ones, and how to reach them |
| Unknown permitted uses | whether analysis goes ahead when participants' agreement is not yet known |
| Review threshold | below which confidence something goes to review |
| Limits | spending, lenses side by side, worker processes |
| Retention | default period for a space, and days a backup is kept |
| Language plugins | which are installed |
Settings hold where a secret is found, never the secret.

## DR-INSTALL-001 Check settings at start

The system shall check its settings at start, and name each one that is missing or wrong instead of starting half ready.

- **Derived:** A wrong setting otherwise shows up later, as a failure somewhere else.
- **Verification:** Test
- **Acceptance:** Each setting made wrong in turn is named at start.
