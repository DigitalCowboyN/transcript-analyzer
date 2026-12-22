"""Schemas for the gold answers (YAML) and for a system's predictions (JSON), plus loaders.

Gold files are strict (unknown keys are errors, so a typo cannot silently drop an answer).
Prediction files are lenient (extra keys are ignored), so a system can carry its own fields
such as confidence or provider alongside the ones scored here.
"""

from __future__ import annotations

import datetime
import glob
import json
import os
from typing import Dict, List, Optional

import yaml
from pydantic import BaseModel, ConfigDict, Field

GOLD_DIR = os.path.join(os.path.dirname(__file__), "gold")
PERSONA_CATEGORIES = ("goals", "pain_points", "quotable_lines")
MINUTES_CATEGORIES = ("decisions", "action_items", "objectives")


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class GoldDue(_Strict):
    date: datetime.date
    aliases: List[str] = Field(default_factory=list)


class GoldItem(_Strict):
    id: str
    description: str
    evidence: List[str]
    required: bool = True
    owner: List[str] = Field(default_factory=list)  # accepted names; first is canonical
    due: Optional[GoldDue] = None


class GoldPersona(_Strict):
    subject: Optional[str] = None
    goals: List[GoldItem] = Field(default_factory=list)
    pain_points: List[GoldItem] = Field(default_factory=list)
    quotable_lines: List[GoldItem] = Field(default_factory=list)


class GoldMinutes(_Strict):
    decisions: List[GoldItem] = Field(default_factory=list)
    action_items: List[GoldItem] = Field(default_factory=list)
    objectives: List[GoldItem] = Field(default_factory=list)


class GoldSpeakers(_Strict):
    lines: Dict[int, str]  # 1-based transcript line number -> speaker


class GoldEntity(_Strict):
    id: str  # stable across files; drives the cross-file consistency score
    canonical: str
    type: str
    surface_forms: List[str]  # the forms that actually occur in this transcript
    required: bool = True


# ce: implements DA-ANSREF
class GoldFile(_Strict):
    transcript: str  # repo-relative path
    persona: Optional[GoldPersona] = None
    meeting_minutes: Optional[GoldMinutes] = None
    speakers: Optional[GoldSpeakers] = None
    entities: Optional[List[GoldEntity]] = None

    @property
    def name(self) -> str:
        return os.path.basename(self.transcript)

    @property
    def stem(self) -> str:
        return os.path.splitext(self.name)[0]


class _Lenient(BaseModel):
    model_config = ConfigDict(extra="ignore")


class PredItem(_Lenient):
    text: str = ""
    quotes: List[str] = Field(default_factory=list)  # verbatim spans from the transcript
    owner: Optional[str] = None  # action items
    due: Optional[str] = None  # action items: ISO date preferred, free text accepted
    speaker: Optional[str] = None


class PredPersona(_Lenient):
    goals: List[PredItem] = Field(default_factory=list)
    pain_points: List[PredItem] = Field(default_factory=list)
    quotable_lines: List[PredItem] = Field(default_factory=list)


class PredMinutes(_Lenient):
    decisions: List[PredItem] = Field(default_factory=list)
    action_items: List[PredItem] = Field(default_factory=list)
    objectives: List[PredItem] = Field(default_factory=list)


class PredEntity(_Lenient):
    name: str  # the system's canonical name for the entity
    type: Optional[str] = None
    mentions: List[str] = Field(default_factory=list)  # surface forms seen in the transcript


# ce: implements DA-PREDDOC
class Prediction(_Lenient):
    """One transcript's extractions. A missing section means the task was not attempted."""

    transcript: Optional[str] = None
    system: Optional[str] = None
    persona: Optional[PredPersona] = None
    meeting_minutes: Optional[PredMinutes] = None
    speakers: Optional[Dict[int, str]] = None  # 1-based line number -> speaker
    entities: Optional[List[PredEntity]] = None


# ce: implements EL-GOLD
# ce: entrance of IF-ANSWERS
def load_gold(gold_dir: str = GOLD_DIR) -> List[GoldFile]:
    out = []
    for path in sorted(glob.glob(os.path.join(gold_dir, "*.yaml"))):
        with open(path, encoding="utf-8") as fh:
            out.append(GoldFile.model_validate(yaml.safe_load(fh)))
    return out


# ce: implements EL-SCORER
# ce: receives IF-PREDS
def load_predictions(pred_dir: str, gold: List[GoldFile]) -> Dict[str, Optional[Prediction]]:
    """Map each gold transcript's stem to its prediction (None if no `<stem>.json` exists)."""
    out: Dict[str, Optional[Prediction]] = {}
    for g in gold:
        path = os.path.join(pred_dir, f"{g.stem}.json")
        if not os.path.exists(path):
            out[g.stem] = None
            continue
        with open(path, encoding="utf-8") as fh:
            out[g.stem] = Prediction.model_validate(json.load(fh))
    return out


# ce: implements EL-GOLD
def read_transcript(gold: GoldFile, root: str = ".") -> str:
    with open(os.path.join(root, gold.transcript), encoding="utf-8") as fh:
        return fh.read()
