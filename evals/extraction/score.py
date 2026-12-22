"""Score predictions against gold, check the gold itself, and build oracle predictions.

Item tasks (persona goals / pain points / quotable lines, meeting decisions / action items /
objectives) are scored by grounding. Each predicted item is assigned to the gold item whose
evidence its quotes overlap most (see `text.hits`); one prediction credits at most one gold
item. Then, per category:

- recall: share of *required* gold items hit by at least one prediction;
- precision: share of predictions that hit any gold item, required or not (a second
  prediction for an already-hit gold item is a "duplicate": supported, but reported);
- grounded: share of predictions with at least one quote found in the transcript.

Speakers are scored per transcript line; entities by whether each gold entity is found with
all of its surface forms in one cluster, plus whether its canonical name is the same in
every file it appears in.
"""

# ce: implements EL-SCORER

from __future__ import annotations

import datetime
import os
import re
from collections import Counter
from itertools import combinations
from typing import Dict, List, Optional, Tuple

from .model import (
    MINUTES_CATEGORIES,
    PERSONA_CATEGORIES,
    GoldDue,
    GoldEntity,
    GoldFile,
    GoldItem,
    GoldSpeakers,
    PredEntity,
    PredItem,
    Prediction,
    read_transcript,
)
from .text import LOCATED, NormalizedText, Span, hits, locate, normalize, overlap

_LABEL = re.compile(r"^([^:\n]{1,40}):\s")
_POSSESSIVE = re.compile(r"['\u2019]s\b", re.IGNORECASE)
_ISO_DATE = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")
_ORDINAL = re.compile(r"\b(\d+)(st|nd|rd|th)\b")

SECTIONS: Tuple[Tuple[str, Tuple[str, ...]], ...] = (
    ("persona", PERSONA_CATEGORIES),
    ("meeting_minutes", MINUTES_CATEGORIES),
)


# ---------------------------------------------------------------- name / date matching


def same_person(pred: Optional[str], gold: str) -> bool:
    """Names match exactly (case/punctuation-insensitive), or one is a bare first name of the
    other ("Ravi" ~ "Ravi Okafor"). Labels with digits ("Speaker 1") must match exactly.
    """
    if not pred:
        return False
    p, g = normalize(pred), normalize(gold)
    if p == g:
        return True
    if any(ch.isdigit() for ch in p + g):
        return False
    pt, gt = p.split(), g.split()
    return bool(pt and gt) and pt[0] == gt[0] and (len(pt) == 1 or len(gt) == 1)


def due_matches(pred: Optional[str], gold: GoldDue) -> bool:
    """An ISO date in the prediction must equal the gold date; otherwise any gold alias must
    appear in it as whole words ("Friday, March 27th" matches alias "march 27")."""
    if not pred:
        return False
    iso = _ISO_DATE.search(pred)
    if iso:
        try:
            return datetime.date(*map(int, iso.groups())) == gold.date
        except ValueError:
            return False
    text = " " + normalize(_ORDINAL.sub(r"\1", pred.lower())) + " "
    return any(f" {normalize(alias)} " in text for alias in gold.aliases)


# ---------------------------------------------------------------- item tasks


def _evidence_spans(nt: NormalizedText, item: GoldItem) -> List[Span]:
    return [span for ev in item.evidence for span in locate(nt, ev).spans]


def score_items(
    nt: NormalizedText,
    gold_items: List[GoldItem],
    pred_items: List[PredItem],
    quote_is_text: bool = False,
) -> Dict:
    """Score one category. With `quote_is_text`, an item without quotes is grounded by its own
    text (used for quotable lines, where the text *is* the quote)."""
    gold_spans = {g.id: _evidence_spans(nt, g) for g in gold_items}
    quote_status: Counter = Counter()
    first_hit: Dict[str, PredItem] = {}
    verdicts: List[Dict] = []

    for item in pred_items:
        quotes = list(item.quotes) or ([item.text] if quote_is_text and item.text else [])
        locations = [locate(nt, q) for q in quotes]
        quote_status.update(loc.status for loc in locations)
        qspans = [s for loc in locations if loc.status == LOCATED for s in loc.spans]

        best: Optional[GoldItem] = None
        best_overlap = 0
        for g in gold_items:
            ov = max((hits(q, e) for q in qspans for e in gold_spans[g.id]), default=0)
            better = ov > best_overlap or (
                ov == best_overlap
                and ov > 0
                and best is not None
                and g.required
                and not best.required
            )
            if better:
                best, best_overlap = g, ov

        if not qspans:
            verdict = "ungrounded"
        elif best is None:
            verdict = "unsupported"
        elif best.id in first_hit:
            verdict = "duplicate"
        else:
            verdict = "match"
            first_hit[best.id] = item
        verdicts.append({"text": item.text, "verdict": verdict, "gold": best.id if best else None})

    required = [g for g in gold_items if g.required]
    out = {
        "required_total": len(required),
        "required_hit": sum(1 for g in required if g.id in first_hit),
        "optional_hit": sum(1 for g in gold_items if not g.required and g.id in first_hit),
        "predicted": len(pred_items),
        "supported": sum(1 for v in verdicts if v["verdict"] in ("match", "duplicate")),
        "duplicates": sum(1 for v in verdicts if v["verdict"] == "duplicate"),
        "unsupported": sum(1 for v in verdicts if v["verdict"] == "unsupported"),
        "ungrounded": sum(1 for v in verdicts if v["verdict"] == "ungrounded"),
        "quotes": dict(quote_status),
        "missed": [
            {"id": g.id, "description": g.description} for g in required if g.id not in first_hit
        ],
        "verdicts": verdicts,
        "owner_checked": 0,
        "owner_correct": 0,
        "due_checked": 0,
        "due_correct": 0,
    }
    for g in gold_items:
        item = first_hit.get(g.id)
        if item is None:
            continue
        if g.owner:
            out["owner_checked"] += 1
            out["owner_correct"] += any(same_person(item.owner, alias) for alias in g.owner)
        if g.due:
            out["due_checked"] += 1
            out["due_correct"] += due_matches(item.due, g.due)
    out.update(_rates(out))
    return out


def _rates(s: Dict) -> Dict:
    recall = s["required_hit"] / s["required_total"] if s["required_total"] else None
    precision = s["supported"] / s["predicted"] if s["predicted"] else None
    if recall is None:
        f1 = None
    elif not precision or not recall:
        f1 = 0.0
    else:
        f1 = 2 * precision * recall / (precision + recall)
    grounded = (s["predicted"] - s["ungrounded"]) / s["predicted"] if s["predicted"] else None
    return {"recall": recall, "precision": precision, "f1": f1, "grounded": grounded}


_SUMMED = (
    "required_total",
    "required_hit",
    "optional_hit",
    "predicted",
    "supported",
    "duplicates",
    "unsupported",
    "ungrounded",
    "owner_checked",
    "owner_correct",
    "due_checked",
    "due_correct",
)


def micro(scores: List[Dict]) -> Dict:
    """Pool counts across transcripts and/or categories, then recompute the rates."""
    total = {k: sum(s[k] for s in scores) for k in _SUMMED}
    quotes: Counter = Counter()
    for s in scores:
        quotes.update(s["quotes"])
    total["quotes"] = dict(quotes)
    total.update(_rates(total))
    return total


# ---------------------------------------------------------------- speakers


def _body_start(lines: List[str]) -> int:
    """Index of the first line after a leading `---` front-matter block (0 if none)."""
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return i + 1
    return 0


def _printed_label(line: str) -> str:
    m = _LABEL.match(line)
    return m.group(1).strip() if m else ""


def _greedy_cluster_accuracy(pairs: List[Tuple[Optional[str], str]]) -> Optional[float]:
    """Accuracy under the best one-to-one map from predicted labels to gold speakers (greedy
    on co-occurrence counts), so a system that splits a shared mic correctly but names the
    voices "A/B/C" still gets credit for the split. Unattributed lines count as wrong.
    """
    if not pairs:
        return None
    counts = Counter((normalize(p), g) for p, g in pairs if p)
    used_pred, used_gold, correct = set(), set(), 0
    for (p, g), n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        if p not in used_pred and g not in used_gold:
            used_pred.add(p)
            used_gold.add(g)
            correct += n
    return correct / len(pairs)


def score_speakers(raw: str, gold: GoldSpeakers, pred: Dict[int, str]) -> Dict:
    lines = raw.splitlines()
    rows = []
    for n, speaker in sorted(gold.lines.items()):
        printed = _printed_label(lines[n - 1]) if 0 < n <= len(lines) else ""
        rows.append((n, printed, speaker, pred.get(n)))
    relabel = [r for r in rows if not same_person(r[1], r[2])]
    named = sum(1 for _, _, g, p in rows if same_person(p, g))
    relabel_named = sum(1 for _, _, g, p in relabel if same_person(p, g))
    return {
        "lines": len(rows),
        "named_correct": named,
        "named_accuracy": named / len(rows) if rows else None,
        "relabel_lines": len(relabel),
        "relabel_named_correct": relabel_named,
        "relabel_named_accuracy": relabel_named / len(relabel) if relabel else None,
        "relabel_cluster_accuracy": _greedy_cluster_accuracy([(p, g) for _, _, g, p in relabel]),
        "wrong": [
            {"line": n, "printed": printed, "gold": g, "predicted": p}
            for n, printed, g, p in rows
            if not same_person(p, g)
        ],
    }


# ---------------------------------------------------------------- entities


def entity_form(s: str) -> str:
    """Surface-form key: possessive dropped, case and punctuation ignored ("Acme's" -> "acme")."""
    return normalize(_POSSESSIVE.sub("", s))


def display_key(name: str) -> str:
    """Canonical-name key for cross-file consistency: punctuation and spacing ignored, but case
    kept, since a dataset should show one display name ("acme corp" != "Acme Corp")."""
    return " ".join(re.sub(r"[^\w\s]", " ", name).split())


def score_entities(gold: List[GoldEntity], pred: List[PredEntity]) -> Dict:
    clusters = [(p, {entity_form(p.name)} | {entity_form(m) for m in p.mentions}) for p in pred]
    gold_forms = {g.id: {entity_form(f) for f in g.surface_forms + [g.canonical]} for g in gold}

    merges, extras = [], []
    for p, forms in clusters:
        touched = [g.id for g in gold if forms & gold_forms[g.id]]
        if len(touched) > 1:
            merges.append({"name": p.name, "gold": touched})
        if not touched:
            extras.append(p.name)

    entities = []
    for g in gold:
        matched = [(p, forms) for p, forms in clusters if forms & gold_forms[g.id]]
        present = sorted({entity_form(f) for f in g.surface_forms})
        covered = [f for f in present if any(f in forms for _, forms in matched)]
        best = max(matched, key=lambda pf: len(pf[1] & gold_forms[g.id]), default=None)
        entities.append(
            {
                "id": g.id,
                "required": g.required,
                "found": bool(matched),
                "forms_total": len(present),
                "forms_covered": len(covered),
                "forms_missed": [f for f in present if f not in covered],
                "split": len(matched) > 1,
                "name": best[0].name if best else None,
            }
        )

    req = [e for e in entities if e["required"]]
    found = sum(e["found"] for e in req)
    forms_total = sum(e["forms_total"] for e in req)
    forms_covered = sum(e["forms_covered"] for e in req)
    return {
        "required_total": len(req),
        "required_found": found,
        "recall": found / len(req) if req else None,
        "forms_total": forms_total,
        "forms_covered": forms_covered,
        "form_coverage": forms_covered / forms_total if forms_total else None,
        "splits": sum(e["split"] for e in entities),
        "merges": merges,
        "extras": extras,
        "entities": entities,
    }


def cross_file_consistency(gold: List[GoldFile], per_file: Dict[str, Dict]) -> Dict:
    """For each required entity that appears in 2+ files: found everywhere, under one name?"""
    files_by_entity: Dict[str, List[str]] = {}
    for g in gold:
        for e in g.entities or []:
            if e.required:
                files_by_entity.setdefault(e.id, []).append(g.stem)
    rows = []
    for eid, stems in sorted(files_by_entity.items()):
        if len(stems) < 2:
            continue
        names: Dict[str, Optional[str]] = {}
        for stem in stems:
            scored = per_file.get(stem, {}).get("entities", {}).get("entities", [])
            match = next((e for e in scored if e["id"] == eid), None)
            names[stem] = match["name"] if match else None
        keys = {display_key(n) for n in names.values() if n}
        consistent = all(names.values()) and len(keys) == 1
        rows.append({"id": eid, "consistent": consistent, "names": names})
    ok = sum(r["consistent"] for r in rows)
    return {
        "entities": rows,
        "consistent": ok,
        "total": len(rows),
        "rate": ok / len(rows) if rows else None,
    }


# ---------------------------------------------------------------- whole run


def score_transcript(gold: GoldFile, pred: Optional[Prediction], root: str = ".") -> Dict:
    raw = read_transcript(gold, root)
    nt = NormalizedText(raw)
    pred = pred or Prediction()
    out: Dict = {"transcript": gold.name, "not_attempted": []}

    for section, categories in SECTIONS:
        gsec = getattr(gold, section)
        if gsec is None:
            continue
        psec = getattr(pred, section)
        if psec is None:
            out["not_attempted"].append(section)
        out[section] = {
            cat: score_items(
                nt,
                getattr(gsec, cat),
                getattr(psec, cat) if psec is not None else [],
                quote_is_text=(cat == "quotable_lines"),
            )
            for cat in categories
        }

    if gold.speakers is not None:
        if pred.speakers is None:
            out["not_attempted"].append("speakers")
        out["speakers"] = score_speakers(raw, gold.speakers, pred.speakers or {})

    if gold.entities is not None:
        if pred.entities is None:
            out["not_attempted"].append("entities")
        out["entities"] = score_entities(gold.entities, pred.entities or [])
    return out


# ce: entrance of IF-CARDS
def score_all(
    gold: List[GoldFile], preds: Dict[str, Optional[Prediction]], root: str = "."
) -> Dict:
    per_file = {}
    for g in gold:
        pred = preds.get(g.stem)
        result = score_transcript(g, pred, root)
        result["prediction"] = "missing" if pred is None else "present"
        per_file[g.stem] = result

    summary: Dict = {}
    for section, categories in SECTIONS:
        scored = [r[section] for r in per_file.values() if section in r]
        if not scored:
            continue
        summary[section] = {cat: micro([s[cat] for s in scored]) for cat in categories}
        summary[section]["all"] = micro([s[cat] for s in scored for cat in categories])

    speaker_rows = [r["speakers"] for r in per_file.values() if "speakers" in r]
    if speaker_rows:
        lines = sum(s["lines"] for s in speaker_rows)
        relabel = sum(s["relabel_lines"] for s in speaker_rows)
        cluster_correct = sum(
            s["relabel_cluster_accuracy"] * s["relabel_lines"]
            for s in speaker_rows
            if s["relabel_lines"]
        )
        summary["speakers"] = {
            "named_accuracy": (
                sum(s["named_correct"] for s in speaker_rows) / lines if lines else None
            ),
            "relabel_named_accuracy": (
                sum(s["relabel_named_correct"] for s in speaker_rows) / relabel if relabel else None
            ),
            "relabel_cluster_accuracy": cluster_correct / relabel if relabel else None,
            "lines": lines,
            "relabel_lines": relabel,
        }

    entity_rows = [r["entities"] for r in per_file.values() if "entities" in r]
    if entity_rows:
        req = sum(e["required_total"] for e in entity_rows)
        forms = sum(e["forms_total"] for e in entity_rows)
        summary["entities"] = {
            "recall": (sum(e["required_found"] for e in entity_rows) / req if req else None),
            "form_coverage": (
                sum(e["forms_covered"] for e in entity_rows) / forms if forms else None
            ),
            "splits": sum(e["splits"] for e in entity_rows),
            "merges": sum(len(e["merges"]) for e in entity_rows),
            "cross_file": cross_file_consistency(gold, per_file),
        }

    systems = sorted({p.system for p in preds.values() if p is not None and p.system})
    return {
        "systems": systems,
        "missing_predictions": [
            stem for stem, r in per_file.items() if r["prediction"] == "missing"
        ],
        "summary": summary,
        "transcripts": per_file,
    }


# ---------------------------------------------------------------- gold integrity + oracle


# ce: implements EL-GCHECK
# ce: entrance of IF-SOUND
def check_gold(gold: List[GoldFile], root: str = ".") -> List[str]:
    """Problems that would make the gold untrustworthy; an empty list means it is sound."""
    problems: List[str] = []
    canonical_by_entity: Dict[str, Tuple[str, str]] = {}
    for g in gold:
        path = os.path.join(root, g.transcript)
        if not os.path.exists(path):
            problems.append(f"{g.name}: transcript {g.transcript} not found")
            continue
        raw = read_transcript(g, root)
        nt = NormalizedText(raw)

        for section, categories in SECTIONS:
            gsec = getattr(g, section)
            if gsec is None:
                continue
            for cat in categories:
                items = getattr(gsec, cat)
                where = f"{g.name} {section}.{cat}"
                ids = [i.id for i in items]
                for dup in sorted({i for i in ids if ids.count(i) > 1}):
                    problems.append(f"{where}: duplicate id {dup!r}")
                spans: Dict[str, List[Span]] = {}
                for item in items:
                    if not item.evidence:
                        problems.append(f"{where}.{item.id}: no evidence")
                    for ev in item.evidence:
                        loc = locate(nt, ev)
                        if loc.status != LOCATED:
                            problems.append(
                                f"{where}.{item.id}: evidence {loc.status}: {ev[:70]!r}"
                            )
                    spans[item.id] = _evidence_spans(nt, item)
                for a, b in combinations(items, 2):
                    if any(overlap(x, y) for x in spans[a.id] for y in spans[b.id]):
                        problems.append(
                            f"{where}: evidence of {a.id!r} and {b.id!r} overlaps (ambiguous match)"
                        )

        if g.speakers is not None:
            lines = raw.splitlines()
            start = _body_start(lines)
            for n in sorted(g.speakers.lines):
                if not start < n <= len(lines):
                    problems.append(f"{g.name} speakers: line {n} is outside the transcript body")
                elif not _printed_label(lines[n - 1]):
                    problems.append(f"{g.name} speakers: line {n} has no speaker label")
            for n in range(start + 1, len(lines) + 1):
                if _printed_label(lines[n - 1]) and n not in g.speakers.lines:
                    problems.append(f"{g.name} speakers: labeled line {n} has no gold speaker")

        if g.entities is not None:
            ids = [e.id for e in g.entities]
            for dup in sorted({i for i in ids if ids.count(i) > 1}):
                problems.append(f"{g.name} entities: duplicate id {dup!r}")
            for e in g.entities:
                for form in e.surface_forms:
                    if not re.search(rf"(?<!\w){re.escape(form)}(?!\w)", raw):
                        problems.append(
                            f"{g.name} entities.{e.id}: surface form {form!r} not in transcript (case-sensitive)"
                        )
                seen = canonical_by_entity.setdefault(e.id, (e.canonical, g.name))
                if seen[0] != e.canonical:
                    problems.append(
                        f"{g.name} entities.{e.id}: canonical {e.canonical!r} differs from {seen[0]!r} in {seen[1]}"
                    )
    return problems


def _oracle_item(item: GoldItem) -> Dict:
    out: Dict = {"text": item.description, "quotes": list(item.evidence)}
    if item.owner:
        out["owner"] = item.owner[0]
    if item.due:
        out["due"] = item.due.date.isoformat()
    return out


def oracle(gold: GoldFile) -> Dict:
    """A perfect prediction built from the gold: a worked example of the format, and a
    self-test (it must score 1.0 everywhere)."""
    out: Dict = {"transcript": gold.name, "system": "oracle (the gold answers)"}
    for section, categories in SECTIONS:
        gsec = getattr(gold, section)
        if gsec is not None:
            out[section] = {
                cat: [_oracle_item(i) for i in getattr(gsec, cat)] for cat in categories
            }
    if gold.speakers is not None:
        out["speakers"] = {str(n): s for n, s in sorted(gold.speakers.lines.items())}
    if gold.entities is not None:
        out["entities"] = [
            {"name": e.canonical, "type": e.type, "mentions": list(e.surface_forms)}
            for e in gold.entities
        ]
    return out
