# Tools built elsewhere

| File | What it is |
| --- | --- |
| `context-records-0.4.0.crate` | `context-records` 0.4.0, which checks and indexes the records in `docs/` and follows the marks in code. It holds the standard policies and the formats |

It is the packed source of one program, which Rust builds in seconds with nothing else to fetch. It is kept
here as a released file because it is not published anywhere yet. It is made in the context-engine project:
ask for changes there, and put a newer release here instead of editing this one. `SHA256SUMS` lists what
each file must be, and the automatic checks compare them before installing.

```bash
(cd vendor && sha256sum -c SHA256SUMS)
tar -xzf vendor/context-records-0.4.0.crate -C /tmp
cargo install --locked --path /tmp/context-records-0.4.0
```
