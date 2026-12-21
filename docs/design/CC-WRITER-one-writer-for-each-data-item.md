# CC-WRITER One writer for each data item

- **Applies to:** trace down from EL-SVC; trace down from EL-EVAL
- **Purpose:** When something is wrong with a piece of data, one part is responsible for it.

## DR-WRITER-001 Write only what is yours

Each data item shall be created and changed only by the element that owns it.

- **Derived:** Rules kept by one writer, such as evidence checks and history, fail when another writes around it.
- **Verification:** Inspection
- **Acceptance:** Each table and message is written in the code of one component.
