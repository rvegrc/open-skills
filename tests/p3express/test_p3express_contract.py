"""Contract tests for skills/p3express.

No executable code here — these tests pin the documented behavior: the
sub-skill layout (one folder per P3.express activity group), the activity
coverage A01-G03, the routing table in the parent SKILL.md, the shared docs
every sub-skill links, and the CC BY attribution to the OMIMO manuals.
"""
import re
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent.parent
ROOT = REPO / "skills" / "p3express"

PARENT = (ROOT / "SKILL.md").read_text(encoding="utf-8")

# activity group -> (folder, first activity, last activity)
GROUPS = {
    "initiation": ("A01", "A10"),
    "monthly-initiation": ("B01", "B05"),
    "weekly-management": ("C01", "C04"),
    "daily-management": ("D01", "D02"),
    "monthly-closure": ("E01", "E03"),
    "project-closure": ("F01", "F06"),
    "post-project": ("G01", "G03"),
}

SUB_SKILLS = {folder: (ROOT / folder / "SKILL.md").read_text(encoding="utf-8") for folder in GROUPS}


# --- layout ---

def test_exactly_seven_sub_skills():
    subdirs = sorted(p.name for p in ROOT.iterdir() if p.is_dir() and (p / "SKILL.md").exists())
    assert subdirs == sorted(GROUPS), f"expected {sorted(GROUPS)}, got {subdirs}"


SHARED = [
    "docs/activities.md",
    "docs/documents.md",
    "docs/focused-communication.md",
    "docs/micro-p3express.md",
]


@pytest.mark.parametrize("rel", SHARED)
def test_shared_file_exists(rel):
    assert (ROOT / rel).exists(), f"missing shared file: {rel}"


# --- routing in parent SKILL.md ---

@pytest.mark.parametrize("folder", GROUPS)
def test_parent_routes_to_every_sub_skill(folder):
    assert f"{folder}/SKILL.md" in PARENT, f"parent SKILL.md does not route to {folder}/"


def test_parent_mentions_every_activity_range():
    for first, last in GROUPS.values():
        assert first in PARENT and last in PARENT, f"parent missing range {first}-{last}"


# --- activity coverage ---

def expected_ids():
    spans = {"A": 10, "B": 5, "C": 4, "D": 2, "E": 3, "F": 6, "G": 3}
    return [f"{letter}{n:02d}" for letter, count in spans.items() for n in range(1, count + 1)]


ACTIVITIES_DOC = (ROOT / "docs" / "activities.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("aid", expected_ids())
def test_activities_doc_covers_every_activity(aid):
    assert re.search(rf"\b{aid}\b", ACTIVITIES_DOC), f"docs/activities.md missing {aid}"


@pytest.mark.parametrize("folder,span", GROUPS.items(), ids=GROUPS.keys())
def test_sub_skill_covers_its_activity_span(folder, span):
    first, last = span
    letter = first[0]
    lo, hi = int(first[1:]), int(last[1:])
    for n in range(lo, hi + 1):
        aid = f"{letter}{n:02d}"
        assert re.search(rf"\b{aid}\b", SUB_SKILLS[folder]), f"{folder}/SKILL.md missing activity {aid}"


# --- shared conventions are linked, not copied (DRY) ---

@pytest.mark.parametrize("folder", GROUPS)
def test_sub_skill_links_shared_docs(folder):
    text = SUB_SKILLS[folder]
    assert "../docs/" in text, f"{folder}/SKILL.md must link the shared docs"
    assert "focused-communication.md" in text, \
        f"{folder}/SKILL.md must reference the focused-communication convention"


# --- sources and licensing ---

@pytest.mark.parametrize("doc", ["SKILL.md", *SHARED])
def test_attribution_to_omimo(doc):
    text = (ROOT / doc).read_text(encoding="utf-8")
    assert "omimo.org" in text, f"{doc}: missing source link"
    assert "CC BY 4.0" in text, f"{doc}: missing license note"


def test_micro_flavor_covered():
    micro = (ROOT / "docs" / "micro-p3express.md").read_text(encoding="utf-8")
    for hat in ["Project Manager hat", "Investor hat", "Creator hat", "User hat"]:
        assert hat in micro, f"micro doc missing the {hat}"
    assert "micro.p3.express" in PARENT.lower(), "parent must route micro-projects"


def test_drafts_not_decisions_rule_present():
    assert "Drafts, not decisions" in PARENT or "drafts for" in PARENT, \
        "parent must state that go/no-go and approvals stay with humans"
