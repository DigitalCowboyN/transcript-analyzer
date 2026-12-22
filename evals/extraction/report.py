"""Render a `score_all` result as a plain-text scorecard."""

# ce: implements EL-SCORER

from __future__ import annotations

from typing import Dict, List, Optional

from .score import SECTIONS


def _pct(x: Optional[float]) -> str:
    return "  —  " if x is None else f"{x * 100:5.1f}"


def _frac(num: int, den: int) -> str:
    return "—" if not den else f"{num}/{den}"


def scorecard(result: Dict, verbose: bool = False) -> str:
    out: List[str] = []
    systems = ", ".join(result["systems"]) or "(unnamed)"
    n = len(result["transcripts"])
    out.append(f"Extraction quality: {n} transcripts, system: {systems}")
    if result["missing_predictions"]:
        out.append(
            f"  no prediction file for: {', '.join(result['missing_predictions'])} (scored as empty)"
        )
    out.append("")
    summary = result["summary"]

    header = f"  {'':18}{'recall':>7}{'precis':>8}{'F1':>7}{'ground':>8}   items  notes"
    for section, categories in SECTIONS:
        if section not in summary:
            continue
        out.append(section.replace("_", " "))
        out.append(header)
        for cat in categories + ("all",):
            s = summary[section][cat]
            notes = []
            if s["optional_hit"]:
                notes.append(f"+{s['optional_hit']} optional")
            if s["duplicates"]:
                notes.append(f"{s['duplicates']} dup")
            if s["owner_checked"]:
                notes.append(f"owner {_frac(s['owner_correct'], s['owner_checked'])}")
            if s["due_checked"]:
                notes.append(f"due {_frac(s['due_correct'], s['due_checked'])}")
            label = "  all" if cat == "all" else f"  {cat}"
            out.append(
                f"{label:20}{_pct(s['recall']):>7}{_pct(s['precision']):>8}{_pct(s['f1']):>7}"
                f"{_pct(s['grounded']):>8}   {s['required_hit']:>2}/{s['required_total']:<2} "
                f"{s['predicted']:>3}p  {', '.join(notes)}"
            )
        out.append("")

    if "speakers" in summary:
        s = summary["speakers"]
        out.append("speakers")
        out.append(
            f"  all lines named correctly        {_pct(s['named_accuracy'])}   ({s['lines']} lines)"
        )
        out.append(
            f"  shared-mic lines, right person   {_pct(s['relabel_named_accuracy'])}   ({s['relabel_lines']} lines)"
        )
        out.append(
            f"  shared-mic lines, right split    {_pct(s['relabel_cluster_accuracy'])}   (names ignored)"
        )
        out.append("")

    if "entities" in summary:
        s = summary["entities"]
        cf = s["cross_file"]
        out.append("entities")
        out.append(f"  required entities found          {_pct(s['recall'])}")
        out.append(f"  surface forms in the right one   {_pct(s['form_coverage'])}")
        out.append(f"  splits {s['splits']}, merges {s['merges']}")
        out.append(f"  same name in every file          {_frac(cf['consistent'], cf['total'])}")
        for row in cf["entities"]:
            if not row["consistent"]:
                names = ", ".join(f"{k}={v!r}" for k, v in row["names"].items())
                out.append(f"    {row['id']}: {names}")
        out.append("")

    out.append(
        "recall = required gold items found; precision = predictions that match any gold item;"
    )
    out.append("ground = predictions with a quote found verbatim in the transcript.")

    if verbose:
        out.append("")
        out.extend(_details(result))
    return "\n".join(out)


def _details(result: Dict) -> List[str]:
    out: List[str] = []
    for stem, r in result["transcripts"].items():
        out.append(
            f"== {r['transcript']}"
            + (" (no prediction file)" if r["prediction"] == "missing" else "")
        )
        if r["not_attempted"]:
            out.append(f"   not attempted: {', '.join(r['not_attempted'])}")
        for section, categories in SECTIONS:
            if section not in r:
                continue
            for cat in categories:
                s = r[section][cat]
                for m in s["missed"]:
                    out.append(f"   MISSED     {section}.{cat}.{m['id']}: {m['description']}")
                for v in s["verdicts"]:
                    if v["verdict"] in ("unsupported", "ungrounded", "duplicate"):
                        target = f" (= {v['gold']})" if v["verdict"] == "duplicate" else ""
                        out.append(
                            f"   {v['verdict'].upper():10} {section}.{cat}: {v['text'][:90]!r}{target}"
                        )
                bad_quotes = {k: n for k, n in s["quotes"].items() if k != "located"}
                if bad_quotes:
                    out.append(f"   quotes     {section}.{cat}: {bad_quotes}")
        if "speakers" in r:
            for w in r["speakers"]["wrong"][:15]:
                out.append(
                    f"   SPEAKER    line {w['line']} ({w['printed']}): gold {w['gold']!r}, got {w['predicted']!r}"
                )
            extra = len(r["speakers"]["wrong"]) - 15
            if extra > 0:
                out.append(f"   SPEAKER    ... {extra} more")
        if "entities" in r:
            e = r["entities"]
            for ent in e["entities"]:
                if ent["required"] and not ent["found"]:
                    out.append(f"   ENTITY     missing {ent['id']}")
                elif ent["forms_missed"]:
                    out.append(
                        f"   ENTITY     {ent['id']}: forms not attached {ent['forms_missed']}"
                    )
                if ent["split"]:
                    out.append(f"   ENTITY     {ent['id']}: split across clusters")
            for m in e["merges"]:
                out.append(f"   ENTITY     {m['name']!r} merges {m['gold']}")
        out.append("")
    return out
