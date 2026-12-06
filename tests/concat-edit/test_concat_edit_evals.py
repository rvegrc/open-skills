"""Contract for skills/concat-edit/evals/evals.json.

Pins the eval set: one eval per routing-table lane (review, editing,
delivery) plus the pressure and out-of-scope cases, valid schema, and
every expected_output naming the reference doc or boundary it exercises.
"""
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent / "skills" / "concat-edit"

EVALS_PATH = ROOT / "evals" / "evals.json"
EVALS = json.loads(EVALS_PATH.read_text(encoding="utf-8"))


def test_skill_name_matches():
    assert EVALS["skill_name"] == "concat-edit"


def test_eval_ids_are_sequential():
    assert [e["id"] for e in EVALS["evals"]] == list(range(1, len(EVALS["evals"]) + 1))
    assert len(EVALS["evals"]) >= 7, "expected the full authored eval set"


def test_schema_fields():
    for e in EVALS["evals"]:
        assert isinstance(e["prompt"], str) and e["prompt"]
        assert isinstance(e["expected_output"], str) and e["expected_output"]
        assert isinstance(e["files"], list)


def test_every_reference_lane_is_exercised():
    # SKILL.md routing table: review -> inspect/propose, editing -> assemble,
    # delivery -> preview/revise/export
    outputs = " ".join(e["expected_output"] for e in EVALS["evals"])
    for ref in ("references/review.md", "references/editing.md", "references/delivery.md"):
        assert ref in outputs, f"no eval routes through {ref}"


def test_approval_gate_is_exercised():
    # the skill's core boundary: final export needs approval of the current preview
    outputs = " ".join(e["expected_output"] for e in EVALS["evals"])
    assert "approval" in outputs.lower(), "no eval exercises the approval gate"


def test_out_of_scope_is_exercised():
    # description: does not cover installing editors, publishing, or ASR
    outputs = " ".join(e["expected_output"] for e in EVALS["evals"])
    assert "not cover" in outputs.lower() or "out of scope" in outputs.lower(), \
        "no eval exercises the skill's documented exclusions"
