# VER-LAYERS Parts keep to their place

- **Verifies:** DR-SVC-001, DR-SVC-005, DR-CUR-001, DR-WRITER-001, DR-KEEP-001, DR-OPREC-001, DR-PACKS-002, DR-PLUGIN-001
- **Method:** Inspection
- **Level:** Component integration test
- **Purpose:** Show the structure being what the design says, so that a change stays where it is made.

## Procedure

On every change, read from the code what each part imports, which part writes each kind of entry, result, and message, and where a language is named, beside the marks that say which part each file is.

## Pass when

Nothing points upward, each kind of entry, result, and message has one writer and one class, only curation reads produced findings, only the service opens the store, no operating field can hold conversation text, and no part knows one language from another.
