# EL-QUOTE Quote matcher

- **Level:** Unit
- **Parent:** EL-GROUND
- **Responsibility:** Find a quote in an original and return exactly where it stands.

## Rules

- Compare words in order, ignoring case, spacing, and punctuation. How a language divides words
  comes from its plugin; where it writes none apart, compare characters.
- A quote with an ellipsis is looked up piece by piece, in order.
- A quote under three words needs its turn named, since short phrases recur.
- Where wording was corrected, look in the text as corrected too, and return the place in the
  original that the corrected words stand for.
- With several occurrences, prefer the one in the turn the finding names. Without a turn, return
  them all.

## DR-QUOTE-001 Find the same words

The quote matcher shall find a quote whose words stand in the original in the same order, whatever its case, spacing, or punctuation, and return exact start and end positions.

- **Satisfies:** DR-GROUND-001
- **Verification:** Test
- **Acceptance:** Every evidence quote in the reference answers is found, and each returned span holds the quoted words.

## DR-QUOTE-002 Find nothing else

The quote matcher shall report not found for a quote that adds, drops, or replaces a word.

- **Satisfies:** DR-GROUND-002
- **Verification:** Test
- **Acceptance:** Changing one word in each reference quote makes it not found, unless the changed quote also occurs in the text.

## DR-QUOTE-003 Find corrected words at their original place

The quote matcher shall find a quote in a passage's corrected wording, and return the original passage it stands for.

- **Satisfies:** REQ-05.2.3, DR-GROUND-001
- **Rationale:** Methods read the corrected wording, so their quotes hold words the original does not.
- **Verification:** Test
- **Acceptance:** After a word in a reference quote is corrected, both forms of the quote give the same place.
