# VER-COST Cost is known before and after

- **Verifies:** DR-COST-001, DR-COST-002, DR-COST-003
- **Method:** Test
- **Level:** Component integration test
- **Relies on:** REF-ANSWERS
- **Purpose:** Show that spending holds no surprise.

## Procedure

Estimate, then run, the reference set. Set a limit below its cost and run again.

## Pass when

The three levels add up, the estimate is within its target (OQ-4), and the second run stops at the limit and says why.
