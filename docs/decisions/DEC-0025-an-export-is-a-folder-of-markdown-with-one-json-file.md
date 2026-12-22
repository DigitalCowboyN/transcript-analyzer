# DEC-0025 An export is a folder of Markdown with one JSON file

- **Status:** Accepted
- **Date:** 2026-12-21
- **Decided by:** Owner ("The rest of the decision look good", 2026-12-22)
- **Applies to:** from EL-EXPORT follow parts, provides, owns

## Context

An export is read by people without special software and by programs without guessing
(REQ-07.1.2). Two exports of the same analysis are identical (REQ-07.1.3), so that a person can
keep them under version control and see what changed.

## Decision

An export is one compressed folder. Markdown files hold the conversations and findings for
reading. One JSON file holds the same content for programs, and names the version of its
description. A full project export adds originals, context, and corrections.

## Alternatives considered

- **Only Markdown with metadata at the top of each file**: one form. But a program has to parse
  prose layout to recover fields.
- **A document or spreadsheet file**: familiar. But neither gives identical files for identical
  content.

## Consequences

- Both forms are written from the same data in the same run, so they cannot disagree.
