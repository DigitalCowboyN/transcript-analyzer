# IF-LINKED Questions to a project

- **Kind:** Call
- **Provided by:** EL-OPENED
- **Carries:** DA-CONV, DA-TRN, DA-SPKR, DA-SEG, DA-FINDING, DA-EVID, DA-FIX, DA-WHO, DA-THEMES, DA-STMT, DA-CTX, DA-POINT, DA-ART, DA-USED, DA-MAP
- **Technology:** Local socket, JSON (DEC-0041)
- **Responsibility:** Answer about one project from its graph, with the layers of changes asked for.

## Definition

Every question names a project, any other projects it includes conversations from, the layers of changes that count and their order,
and a time if not now.

| Question | Returns |
| --- | --- |
| A conversation | its turns, speakers, topics, statements with their context, findings with evidence, and the changes on each |
| Conversations that hold something | those likely to hold the kinds asked for, likeliest first, with places; how many hold each kind, and which nobody looked for |
| An artifact | its parts, what stands in each, and the changes on each |
| A point | how it went, where it stands now or after a given statement, on what terms, and who said nothing |
| Statements or points that match | what was done, by whom, to whom, to which kind of point, how it stands, date, and words of the meaning, in any mix; in pages |
| Findings that match | type, speaker, conversation, date, theme, and standing, in any mix; in pages |
| What is linked to this | what a statement responds to and what responds to it, everything that rests on it, findings on a passage, a person's or theme's findings, who shares a theme; up to a number of links away |

## DR-LINKED-001 Answer from one moment

One answer shall hold the project as it stood after one entry, and name that entry's number.

- **Satisfies:** DR-CURRENT-001
- **Acceptance:** With corrections arriving during a long answer, every answer matches the project after the entry it names.
