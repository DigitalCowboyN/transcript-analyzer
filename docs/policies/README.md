# Policies

One record per rule, in its own domain. A policy applies to a scope of items, stated in the same
terms a decision uses (a whole domain, chosen items, the trace above or below an item, or a
neighborhood around one; see [the decisions README](../decisions/README.md#scope-what-a-decision-applies-to)).
It names the check that finds violations, whether a violation warns or blocks, and the decisions
it rests on. [INDEX.md](INDEX.md) lists them all.

Each domain's scope, which the first policies guard:

| Domain | Holds | Never holds |
| --- | --- | --- |
| [Intent](../requirements/README.md) | Capabilities, use cases, and requirements: what the system must let people do and what must be true of it, and why | Any solution: technology, language, product, storage, format, interface, algorithm, or code; any reference outside intent |
| [Design](../design/README.md) | The chosen solution, by level and by aspect: elements, externals, interfaces, data, behavior, deployment, crosscutting concepts, and views, with design requirements traced up to what they satisfy | Needs stated outside a requirement; design requirements that trace to nothing; pictures drawn by hand |
| [Decisions](../decisions/README.md) | One choice each: context, decision, alternatives, consequences, scope | Needs no requirement holds; implementation |
| Policies | One rule each: scope, check, mode, status, grounds | A rule with no decision behind it |

## Mode and status

- **Warn**: `python -m tools.requirements check` prints the violation as a warning and still
  passes.
- **Block**: the violation is an error, and the check fails.
- **Active** policies run; a **Retired** one does not, and its record stays as history.

Every policy here is set to Warn. Changing a mode, a scope, or a check is changing the policy:
edit its record and say why in the change. To drop a policy, retire it.

## Format

```markdown
# POL-0001 Intent names no solution

- **Applies to:** domain Intent        (a scope, as for decisions)
- **Mode:** Warn | Block
- **Check:** The name of the check that finds violations
- **Status:** Active | Retired
- **Rests on:** DEC-…                  (the decisions it enforces)
- **Date:** YYYY-MM-DD

## Rule
## Why
## What it flags
## How to resolve
```

## Checks

The rule is prose; finding violations is code in `tools/requirements/policies.py`. A check is
named for what it finds and looks at every record; the policy keeps only what falls in its
scope, so the same check can serve several policies with different scopes.

| Check | Finds |
| --- | --- |
| `solution-terms` | Solution terms (the checker's list, plus `docs/requirements/solution-terms.txt` if the project adds one) and code, in any line, Source lines included |
| `refers-only-to-intent` | A reference to any design record, design requirement, decision, or policy |
| `needs-cite-requirements` | A sentence saying what must or shall be that cites no requirement or design requirement, in decision, policy, and design records outside design requirements |
| `no-code-blocks` | A block of code |
| `design-traces-up` | A design requirement that names nothing it satisfies and is not derived, or that satisfies one of a record that does not cover its own |
| `views-from-records` | A picture of the design drawn or pasted by hand (Mermaid, Graphviz, or D2 source, or an image) outside the markers of a view's map written from the records |
| `rests-on-decision` | An active policy that rests on no accepted decision |

The checker and the policy mechanism come from context-engine, where the same decisions are
recorded; this project uses them for its own documents.
