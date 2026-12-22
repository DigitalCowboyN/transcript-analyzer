# Tools built elsewhere

| File | What it is |
| --- | --- |
| `context_records-0.3.0-py3-none-any.whl` | `context-records` 0.3.0, which checks and indexes the records in `docs/` and follows the marks in code. It holds the standard policies and the formats |

It is kept here as a released file because it is not on a package index yet. It is built in the
context-engine project: ask for changes there, and put a newer release here instead of editing this one.
`SHA256SUMS` lists what each file must be, and the automatic checks compare them before installing.

```bash
(cd vendor && sha256sum -c SHA256SUMS)
pip install vendor/context_records-*.whl
```
