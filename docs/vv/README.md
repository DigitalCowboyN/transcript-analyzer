# Verification and validation

How this project will know it is right. The kinds of case, the methods and levels, and the format come
from the `context-records` tool: `context-records formats vv`. [INDEX.md](INDEX.md) lists every case,
its latest result, and what no case covers.

Cases are grouped by what is set up together, not one for each requirement: a reference run, a cut
power supply, a network capture. Each requirement's `Acceptance` keeps the exact measure. Targets
marked OQ-4 are [open](../requirements/README.md#open-questions) until a first measured baseline.

Two reference sets exist: the [conversations and their answers](REF-ANSWERS-reference-conversations-and-their-answers.md),
which grow only for the reasons listed there, and part of the [planted faults](REF-FAULTS-inputs-with-planted-faults.md),
inside the tests. The rest are to be made with the code they test.
