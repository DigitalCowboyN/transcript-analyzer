"""Extraction-quality eval CLI: check the gold, score predictions, or write oracle predictions.

python -m evals.extraction check                 # gold quotes really occur in the transcripts
python -m evals.extraction score PRED_DIR        # scorecard for <stem>.json files in PRED_DIR
python -m evals.extraction score PRED_DIR -v --json report.json
python -m evals.extraction oracle OUT_DIR        # perfect predictions: a format example
"""

from __future__ import annotations

import argparse
import json
import os
import sys

from .model import GOLD_DIR, load_gold, load_predictions
from .report import scorecard
from .score import check_gold, oracle, score_all


# ce: entrance of IF-EVALCMD
def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m evals.extraction", description=__doc__.splitlines()[0]
    )
    parser.add_argument(
        "--gold",
        default=GOLD_DIR,
        help="gold directory (default: evals/extraction/gold)",
    )
    parser.add_argument(
        "--root",
        default=".",
        help="repo root that gold transcript paths are relative to",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="verify every gold answer against its transcript")
    sp = sub.add_parser("score", help="score a directory of prediction JSON files")
    sp.add_argument("pred_dir")
    sp.add_argument("-v", "--verbose", action="store_true", help="list misses and bad predictions")
    sp.add_argument("--json", dest="json_out", help="also write the full result as JSON")
    op = sub.add_parser("oracle", help="write predictions built from the gold answers")
    op.add_argument("out_dir")
    args = parser.parse_args(argv)

    gold = load_gold(args.gold)
    if args.cmd == "check":
        problems = check_gold(gold, args.root)
        for p in problems:
            print(f"  - {p}")
        print(
            f"extraction gold: {len(gold)} files, "
            + ("OK" if not problems else f"{len(problems)} problem(s)")
        )
        return 1 if problems else 0

    if args.cmd == "oracle":
        os.makedirs(args.out_dir, exist_ok=True)
        for g in gold:
            with open(os.path.join(args.out_dir, f"{g.stem}.json"), "w", encoding="utf-8") as fh:
                json.dump(oracle(g), fh, indent=2, ensure_ascii=False)
                fh.write("\n")
        print(f"wrote {len(gold)} oracle prediction files to {args.out_dir}")
        return 0

    result = score_all(gold, load_predictions(args.pred_dir, gold), args.root)
    print(scorecard(result, verbose=args.verbose))
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as fh:
            json.dump(result, fh, indent=2, ensure_ascii=False, default=str)
    return 0


if __name__ == "__main__":
    sys.exit(main())
