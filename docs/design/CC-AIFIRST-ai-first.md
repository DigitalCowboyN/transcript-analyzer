# CC-AIFIRST AI first

- **Applies to:** trace down from CAP-15; from EL-SVC, EL-STORE follow parts
- **Purpose:** What serves the model best decides, and everything else is built around it (DEC-0042).

## What it means for a part

- What it stores says what is meant, and not only what was said.
- What it gives back is the answer, not a text in which it can be found, and can be understood without another request.
- It offers assistants everything it offers people.
- Where it does otherwise, its decision says why.

## DR-AIFIRST-001 Interpret nothing on the way

No part shall give a model material about a conversation except what the enriched copies hold, written out by their rule, and the instructions of the request.

- **Satisfies:** REQ-15.1.2
- **Met by:** every part
- **Acceptance:** The material in every recorded request to a model is what the rule writes from an enriched copy, or stands in the request's own instructions.

## DR-AIFIRST-002 Offer assistants what people get

Each request the web app can make shall be offered to assistants, or be listed with the reason why not.

- **Satisfies:** REQ-15.2.1
- **Acceptance:** A test compares the two lists on every change.
