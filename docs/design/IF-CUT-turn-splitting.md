# IF-CUT Turn splitting

- **Kind:** Call
- **Provided by:** EL-TURN
- **Used by:** EL-STRUCT, EL-SPEAK
- **Carries:** DA-TRN
- **Responsibility:** Cut a transcript into turns.

## Definition

| Gives | Returns |
| --- | --- |
| the text; the marks that follow a label; passages from a transcriber, if any; for unlabeled text, the first words of each turn | turns in order, each with start, end, and label |
It always returns. Text with no label and no change of voice is one turn.
