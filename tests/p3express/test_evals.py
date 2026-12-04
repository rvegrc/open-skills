"""Contract for skills/p3express/evals/evals.json.

Pins the eval set: one eval per activity group plus the micro flavor, valid
schema, and every expected_output naming the sub-skill it should route to.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent / "skills" / "p3express"
EVALS = json.loads((ROOT / "evals" / "evals.json").read_text(encoding="utf-8"))


def test_skill_name_matches():
    assert EVALS["skill_name"] == "p3express"


def test_one_eval_per_group_plus_micro():
    # 7 activity groups; eval 7 doubles as the micro flavor check
    assert len(EVALS["evals"]) == 7
    assert [e["id"] for e in EVALS["evals"]] == list(range(1, 8))


def test_schema_fields():
    for e in EVALS["evals"]:
        assert isinstance(e["prompt"], str) and e["prompt"]
        assert isinstance(e["expected_output"], str) and e["expected_output"]
        assert isinstance(e["files"], list)


def test_every_group_is_exercised():
    expected = {
        "initiation/SKILL.md",
        "monthly-initiation/SKILL.md",
        "weekly-management/SKILL.md",
        "daily-management/SKILL.md",
        "monthly-closure/SKILL.md",
        "project-closure/SKILL.md",
    }
    mentioned = {
        sub
        for e in EVALS["evals"]
        for sub in expected
        if sub in e["expected_output"]
    }
    # post-project (G) is covered indirectly: closure eval mentions the B03->F entry
    # and G is sponsor-side; the six user-facing groups must each appear explicitly.
    assert mentioned == expected


def test_micro_flavor_is_exercised():
    assert any("micro" in e["expected_output"].lower() for e in EVALS["evals"])
