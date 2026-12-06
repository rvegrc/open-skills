"""Contract tests for skills/concat-edit.

No executable code ships with this skill — these tests pin its documented
behavior: the guidance routing table, the review-record template contract,
the original-source time convention, the tested MCP operation set, and the
approval/export boundaries.
"""
import json
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent.parent
ROOT = REPO / "skills" / "concat-edit"
SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
REVIEW = (ROOT / "references" / "review.md").read_text(encoding="utf-8")
EDITING = (ROOT / "references" / "editing.md").read_text(encoding="utf-8")
DELIVERY = (ROOT / "references" / "delivery.md").read_text(encoding="utf-8")

REFERENCES = ["review.md", "editing.md", "delivery.md"]
TEMPLATE = json.loads((ROOT / "assets" / "review.example.json").read_text(encoding="utf-8"))


# --- layout and routing ---

@pytest.mark.parametrize("ref", REFERENCES)
def test_routed_reference_exists(ref):
    path = ROOT / "references" / ref
    assert path.is_file(), f"SKILL.md routes to missing {path}"


@pytest.mark.parametrize("ref", REFERENCES)
def test_skill_routes_to_every_reference(ref):
    assert f"references/{ref}" in SKILL, f"SKILL.md does not route to {ref}"


def test_skill_links_the_review_template():
    assert "assets/review.example.json" in SKILL


def test_review_md_points_at_the_template():
    assert "../assets/review.example.json" in REVIEW


# --- time convention ---

@pytest.mark.parametrize("name, text", [("SKILL.md", SKILL), ("review.md", REVIEW)])
def test_time_convention_is_stated(name, text):
    assert "original-source seconds" in text, f"{name}: missing the time base"
    assert "inclusive" in text and "exclusive" in text, \
        f"{name}: missing the inclusive/exclusive convention"


# --- review-record template contract ---

TEMPLATE_KEYS = [
    "editor", "sources", "time_convention", "ranges", "output_profile",
    "range_review", "project", "preview", "preview_approval", "exports",
    "checks", "limitations",
]


def test_template_has_exactly_the_documented_keys():
    assert sorted(TEMPLATE) == sorted(TEMPLATE_KEYS), \
        f"template keys drifted: {sorted(TEMPLATE)}"


def test_template_starts_pending():
    # review.md: fill only observed values; null/empty means pending, never approved
    assert TEMPLATE["sources"] == []
    assert TEMPLATE["ranges"] == []
    for key in ("output_profile", "preview", "preview_approval"):
        assert TEMPLATE[key] is None, f"{key} must default to null (pending)"
    assert TEMPLATE["range_review"]["proposal"] is None
    assert TEMPLATE["range_review"]["approval_message"] is None


def test_review_md_defines_the_null_semantics():
    assert "Fill only observed values" in REVIEW
    assert "never approved" in REVIEW


# --- documented MCP operation set (baseline 0.2.13) ---

MCP_OPERATIONS = [
    "concat_version", "media_probe", "project_create", "project_open",
    "media_import", "clip_add", "clip_trim", "clips_move", "clips_split",
    "timeline_read", "title_add", "track_add", "clip_update",
    "captions_add", "project_save", "project_get", "preview_frame",
    "export_start", "export_status", "export_wait",
]


@pytest.mark.parametrize("op", MCP_OPERATIONS)
def test_documented_operation_is_referenced(op):
    docs = SKILL + REVIEW + EDITING + DELIVERY
    assert f"`{op}`" in docs, f"documented operation {op} not referenced anymore"


def test_editing_states_the_tested_sequence():
    assert "Tested sequence" in EDITING


# --- boundaries ---

def test_final_export_requires_preview_approval():
    assert "Final export needs approval of the current preview" in SKILL


def test_delivery_requires_refreshed_approval_after_changes():
    assert "refresh the preview and obtain approval" in DELIVERY


def test_skill_preserves_originals_and_user_edits():
    assert "Preserve originals" in SKILL or "preserve originals" in REVIEW


def test_skill_states_the_tested_baseline():
    assert "Tested baseline: 0.2.13" in SKILL


def test_skill_disclaims_live_gui_editing():
    assert "Do not promise live GUI editing" in SKILL


def test_description_scopes_the_skill():
    assert "Does not cover" in SKILL
