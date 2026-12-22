# VER-APART The evaluation tool and its data stay apart

- **Verifies:** DR-EVAL-001, DR-GOLD-003, DR-EVALRT-001, DR-TESTENV-001
- **Method:** Inspection
- **Level:** Item test
- **Relies on:** REF-ANSWERS, REF-PRIVATE
- **Purpose:** Show that nothing judges itself, and that real conversations stay where they belong.

## Procedure

List what the tool imports, the origin of every public conversation, and every path and credential in the test environment and at the code host.

## Pass when

The tool imports nothing of the service, every public conversation is listed as written for this project, and nothing outside the evaluation run can reach the private part.
