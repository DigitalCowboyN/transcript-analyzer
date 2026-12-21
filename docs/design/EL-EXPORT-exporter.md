# EL-EXPORT Exporter

- **Level:** Component
- **Parent:** EL-DELIV
- **Technology:** Markdown, JSON (DEC-0025, proposed)
- **Responsibility:** Write a conversation or a project out as files, and read a full export back in.

## DR-EXPORT-001 Export with evidence and origin

The exporter shall export a conversation or a project with each finding's evidence, speaker, and provenance.

- **Satisfies:** REQ-07.1.1
- **Verification:** Test
- **Acceptance:** The export of a reference conversation holds every finding with all three.

## DR-EXPORT-002 Write for readers and for programs

The exporter shall write each export both as pages to read and as one data file in the published description.

- **Satisfies:** REQ-07.1.2
- **Verification:** Test
- **Acceptance:** A person reads the pages in a plain text viewer, and a program recovers every finding and field from the data file.

## DR-EXPORT-003 Write the same thing the same way

The exporter shall write identical files for an identical analysis, with fixed order and nothing that varies from run to run.

- **Satisfies:** REQ-07.1.3
- **Verification:** Test
- **Acceptance:** Two exports of an unchanged analysis are equal byte for byte, and after one correction they differ only there.

## DR-EXPORT-004 Export only what is chosen

The exporter shall limit an export to the lenses, finding types, and review states chosen.

- **Satisfies:** REQ-07.1.4
- **Verification:** Test
- **Acceptance:** An export limited to reviewed decisions holds nothing else.

## DR-EXPORT-005 Bring a project back

The exporter shall write a full export of originals, context, own lenses, and corrections, and rebuild the project from it.

- **Satisfies:** REQ-07.1.5
- **Verification:** Test
- **Acceptance:** A reference project exported in full and imported into an empty space has equal lasting records.
