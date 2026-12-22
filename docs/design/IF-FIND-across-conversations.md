# IF-FIND Across conversations

- **Kind:** Call
- **Provided by:** EL-SYN
- **Answered by:** EL-SEARCH, EL-IDENT, EL-THEME, EL-ASK
- **Carries:** DA-WHO, DA-THEMES, DA-ANSWER
- **Responsibility:** Search, compare, link, group, and ask across a project.

## Definition

| Operation | Done by |
| --- | --- |
| Search words | EL-SEARCH |
| Find conversations by what they hold | EL-SEARCH |
| Filter and compare findings | EL-SEARCH |
| Bring identities up to date | EL-IDENT |
| Bring themes up to date | EL-THEME |
| Ask a question | EL-ASK |
Each takes the projects the asker may view. The job runner brings identities and themes up to date
after a run. They are read, as corrected, from the composer (IF-CURRENT), and changed through the
correction keeper (IF-CHANGE).
