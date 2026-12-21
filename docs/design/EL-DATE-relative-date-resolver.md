# EL-DATE Relative date resolver

- **Level:** Unit
- **Parent:** EL-EXT
- **Responsibility:** Turn a date said relative to the conversation into a calendar date.

## Rules

- The extractor hands over what was said in a fixed form that is the same in every language: a
  weekday, this or next or last, a number of days or weeks or months, a day of the month.
- The starting point is the conversation's date, never today's.
- A weekday with "this" is the next such day on or after the conversation. With "next", it is
  that day in the following week.
- A stated day of the month decides between two readings.

## DR-DATE-001 Resolve against the conversation's date

The relative date resolver shall return the calendar date that a relative expression means on the conversation's date.

- **Satisfies:** REQ-03.1.3
- **Verification:** Test
- **Acceptance:** For 2026-03-18, "this Thursday" gives 2026-03-19 and "next Friday, the twenty-seventh" gives 2026-03-27.

## DR-DATE-002 Leave the unclear unresolved

The relative date resolver shall return the original words with no date when the conversation has no date or the expression has two readings.

- **Satisfies:** REQ-03.1.3
- **Rationale:** A wrong due date does more harm than a missing one.
- **Verification:** Test
- **Acceptance:** "Soon", and "Friday" in a conversation with no date, both come back without a date.
