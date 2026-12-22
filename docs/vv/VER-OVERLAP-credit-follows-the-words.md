# VER-OVERLAP Credit follows the words

- **Verifies:** DR-OVERLAP-001, DR-OVERLAP-002
- **Method:** Test
- **Level:** Unit test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show the scorer's matching rewarding evidence and nothing else.

## Procedure

Score the perfect predictions, then the same with every finding reworded, with quotes removed, and with quotes as long as the conversation.

## Pass when

Rewording changes nothing, and a missing or overlong quote earns nothing.
