"""python -m tools.requirements {check,tree,index} [--dir DIR]

`check` exits 1 on any error. A policy in Warn mode reports warnings and leaves the exit code 0.
`index` regenerates the index of every domain (requirements, design, decisions, and policies)
and writes the map that each design view carries.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import DEFAULT_DIR, check, tree, write_index
from .decisions import decisions_dir, write_decision_index
from .design import design_dir, write_design
from .policies import policies_dir, write_policy_index
from .scope import build_graph


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m tools.requirements",
        description="Check, print, or index the intent, design, decision, and policy records.",
    )
    parser.add_argument("command", choices=("check", "tree", "index"))
    parser.add_argument("--dir", type=Path, default=DEFAULT_DIR, help="requirements directory")
    args = parser.parse_args(argv)
    if not (args.dir / "README.md").is_file():
        print(f"no README.md in {args.dir}", file=sys.stderr)
        return 2
    if args.command == "tree":
        print(tree(args.dir))
        return 0
    if args.command == "index":
        print(f"wrote {write_index(args.dir)}")
        graph = build_graph(args.dir)
        written = write_design(design_dir(args.dir), graph)
        written += [
            write_decision_index(decisions_dir(args.dir), graph),
            write_policy_index(policies_dir(args.dir), graph),
        ]
        for path in written:
            if path:
                print(f"wrote {path}")
        return 0
    issues = sorted(check(args.dir), key=lambda i: (str(i.path), i.line))
    for issue in issues:
        print(issue)
    errors = sum(1 for i in issues if i.severity == "error")
    warnings = len(issues) - errors
    noted = f", {warnings} warning(s)" if warnings else ""
    if errors:
        print(f"{errors} problem(s){noted}", file=sys.stderr)
        return 1
    print(f"requirements OK{noted}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
