# SC-FORM Compare two forms of the enriched copy

- **Realizes:** UC-15.3
- **Purpose:** Show the form in which assistants get things being chosen by results.

## Steps

1. EX-OWNER → EL-EVAL: compare these two forms (IF-EVALCMD)
2. EL-RUNNER → EL-GOLD: the tasks and their answers (IF-ANSWERS)
3. EL-RUNNER → EL-API: do each task with each form (IF-REFRUN)
4. EL-RUNNER → EL-SCORER: score both, with what each cost
5. EX-OWNER → EL-STORE: write every copy in the better form (IF-INSTALL)
