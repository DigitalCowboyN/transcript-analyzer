"""Extraction-quality eval: score a system's transcript extractions against hand-checked answers.

The gold answers live in `evals/extraction/gold/` (one YAML per sample transcript in
`data/samples/`). A system under test writes one JSON file per transcript in the format
documented in `evals/extraction/README.md`; `python -m evals.extraction score <dir>` scores it.
Items are matched by grounding: a predicted item counts when one of its verbatim quotes
overlaps the evidence of a gold item. This package has no dependency on any extractor, so it scores
every system, old or new, the same way.
"""

# ce: implements EL-EVAL
