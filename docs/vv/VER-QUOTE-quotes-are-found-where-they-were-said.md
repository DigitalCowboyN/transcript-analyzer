# VER-QUOTE Quotes are found where they were said

- **Verifies:** DR-QUOTE-001, DR-QUOTE-002, DR-QUOTE-003
- **Method:** Test
- **Level:** Unit test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show the lookup that all evidence rests on finding the words said, and nothing else.

## Procedure

Look up every evidence quote in the reference answers. Change one word of each and look again. Correct a word in the text and look up both forms.

## Pass when

Every true quote is found at its place, no changed quote is found unless its words also occur, and both forms of a corrected quote give the same place.
