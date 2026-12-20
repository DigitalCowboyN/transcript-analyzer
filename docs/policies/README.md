# Policies

Rules on what each domain's records may contain, one file per policy. Each domain has a scope:

| Domain | Where | Holds | Never holds |
| --- | --- | --- | --- |
| Intent | [`docs/requirements/`](../requirements/README.md) | Capabilities, use cases, and requirements: what the system must let people do and what must be true of it, and why | Any solution: technology, language, product, storage, format, interface, algorithm, or code; any reference to design |
| Design | [`docs/design/`](../design/README.md) | Decisions, and later design-level requirements: what was chosen to meet the intent, why, and what it costs | Needs that no requirement holds; implementation itself |

A policy states one rule about that scope and names the check that finds violations. Its mode
says what a violation does:

- **Warn**: `python -m tools.requirements check` prints the violation as a warning and still
  passes.
- **Block**: the violation is an error, and the check fails.

Every policy here is set to Warn. Changing a mode is changing the policy: edit its record and
say why in the change.

## Format

```markdown
# POL-0001 Intent names no solution

- **Domain:** Intent | Design
- **Applies to:** Which records, in words
- **Mode:** Warn | Block
- **Check:** The name of the check that finds violations
- **Decided by:** Who set the policy
- **Date:** YYYY-MM-DD

## Rule
## Why
## What it flags
## How to resolve
```

## Checks

The rule is prose; finding violations is code in `tools/requirements/policies.py`, so a project
chooses which rules apply and how strictly, not how a rule is found.

| Check | Domain | Finds |
| --- | --- | --- |
| `intent-solution-terms` | Intent | Solution terms (the checker's list, plus `docs/requirements/solution-terms.txt` if the project adds one) and code anywhere in a capability file, Source lines included |
| `intent-no-design-references` | Intent | A decision or design-level requirement named in a capability file |
| `design-needs-cite-requirements` | Design | A sentence in a decision record saying what must or shall be without citing a requirement; a record that satisfies no requirement, only use cases or capabilities |
| `design-holds-no-code` | Design | A block of code in a decision record |

[INDEX.md](INDEX.md) lists the policies in force.

The checker and the policy mechanism come from context-engine, where the choice is recorded as
its decision DEC-0004; this project uses them for its own documents.
