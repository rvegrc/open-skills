"""Contract tests for skills/transcript-digest.

The skill's own bun tests cover code behavior; they need bun and are not run
here. These pytest contract tests pin what the rutube removal changed:
two sub-skills (youtube, local), no rutube fetcher, Rutube URLs routed to the
local path, and the shared scripts/docs every sub-skill relies on.
"""
import re
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent.parent
ROOT = REPO / "skills" / "transcript-digest"

SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
LOCAL = (ROOT / "local" / "SKILL.md").read_text(encoding="utf-8")
YOUTUBE = (ROOT / "youtube" / "SKILL.md").read_text(encoding="utf-8")


# --- sub-skill layout ---

def test_exactly_two_sub_skills():
    subdirs = sorted(p.name for p in ROOT.iterdir() if p.is_dir() and (p / "SKILL.md").exists())
    assert subdirs == ["local", "youtube"], f"expected local+youtube, got {subdirs}"


def test_rutube_folder_removed():
    assert not (ROOT / "rutube").exists(), "rutube/ was removed; restore only with working subtitle fetch"


# --- routing in parent SKILL.md ---

def test_parent_routes_youtube():
    assert re.search(r"YouTube URL.*youtube-transcript-digest|youtube-transcript-digest.*YouTube", SKILL)


def test_parent_routes_local_files():
    assert "local-transcript-digest" in SKILL and "SRT/VTT/txt/md" in SKILL


def test_parent_routes_rutube_to_local():
    assert "rutube.ru" in SKILL, "parent must mention Rutube handling"
    assert re.search(r"no fetcher|no usable subtitle|removed", SKILL, re.I), \
        "parent must state there is no Rutube fetcher"
    assert "local-transcript-digest" in SKILL.split("Rutube")[-1] or \
           "local-transcript-digest" in SKILL.split("rutube")[-1], \
        "Rutube URLs must route to local-transcript-digest"


def test_local_skill_accepts_rutube_fallback():
    assert "rutube" in LOCAL.lower(), "local/SKILL.md must tell agents it serves Rutube URLs via user-supplied file"


def test_youtube_skill_no_longer_lists_rutube_sibling():
    assert "rutube" not in YOUTUBE.lower(), "youtube/SKILL.md still references the removed sibling"


# --- shared conventions and scripts ---

SHARED = [
    "docs/chapter-summary-format.md",
    "docs/speaker-identification.md",
    "docs/security-contract.md",
    "prompts/speaker-transcript.md",
    "scripts/chunk-and-label.ts",
    "scripts/profiles.ts",
    "scripts/publish.ts",
    "scripts/formats.ts",
    "scripts/documents.py",
]


@pytest.mark.parametrize("rel", SHARED)
def test_shared_file_exists(rel):
    assert (ROOT / rel).exists(), f"missing shared file: {rel}"


def test_docs_describe_two_sub_skills():
    security = (ROOT / "docs" / "security-contract.md").read_text(encoding="utf-8")
    assert "rutube" not in security.lower(), "security-contract.md still references rutube"
    fmt = (ROOT / "docs" / "chapter-summary-format.md").read_text(encoding="utf-8")
    assert "rutube" not in fmt.lower(), "chapter-summary-format.md still references rutube"


def test_publish_sources_exclude_rutube():
    publish = (ROOT / "scripts" / "publish.ts").read_text(encoding="utf-8")
    m = re.search(r'const SOURCES[^=]*=\s*\[([^\]]*)\]', publish)
    assert m, "SOURCES array not found in publish.ts"
    assert '"rutube"' not in m.group(1), f"publish.ts SOURCES still includes rutube: {m.group(1)}"
    assert '"youtube"' in m.group(1) and '"local"' in m.group(1)


# --- privacy mode (personal-data redaction, opt-in) ---

def test_prompt_defines_public_vs_private_name_rule():
    prompt = (ROOT / "prompts" / "speaker-transcript.md").read_text(encoding="utf-8")
    assert "Personal-data redaction (privacy mode)" in prompt, "prompt must have a privacy-mode section"
    # The user-visible rule: speakers on the recording are public, incidental mentions are private.
    assert "speaking on it" in prompt and "mentioned incidentally" in prompt
    assert re.search(r"cannot decide.*treat the name as private", prompt, re.S), "unsure case must fail closed (redact)"


def test_shared_orchestrator_has_privacy_flag_and_map():
    orchestrator = (ROOT / "scripts" / "chunk-and-label.ts").read_text(encoding="utf-8")
    assert '--privacy' in orchestrator, "chunk-and-label.ts must expose a --privacy flag"
    assert "redaction-map.json" in orchestrator, "privacy mode must persist the replacement map for review"


def test_publish_applies_map_to_raw_exports():
    publish = (ROOT / "scripts" / "publish.ts").read_text(encoding="utf-8")
    # publish.ts rebuilds exports from raw sentences; privacy mode must redact them with the map.
    assert "readRedactions" in publish and "redaction-map.json" in publish
    assert "applyRedactions" in publish, "publish must apply the map to sentence-level exports"


def test_privacy_mode_is_opt_in_not_default():
    parent = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert "Privacy option" in parent and "Off by default" in parent
    # And the sub-skills gate it on an explicit user request.
    for sub in [LOCAL, YOUTUBE]:
        assert "only if the user asked" in sub, "privacy mode must stay opt-in in each sub-skill"


def test_speaker_identification_doc_documents_privacy_mode():
    doc = (ROOT / "docs" / "speaker-identification.md").read_text(encoding="utf-8")
    assert "Privacy mode" in doc and "--privacy" in doc
    assert "redaction-map.json" in doc, "doc must tell the agent where the map lands and that it stays local"
