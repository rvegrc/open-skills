"""Coverage contract: every shipped skill has its own test directory.

README.md and docs/rules/testing.md say each skill in skills/ gets a
tests/<skill-name>/ directory. This test fails when a skill is added
without tests, so the claim cannot silently rot.
"""
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"


def test_every_skill_has_a_test_directory():
    missing = []
    for skill_md in sorted(SKILLS_DIR.rglob("SKILL.md")):
        if skill_md.parent.parent != SKILLS_DIR:
            continue  # sub-skills are covered by their parent's directory
        name = skill_md.parent.name
        test_dir = REPO / "tests" / name
        has_tests = test_dir.is_dir() and any(test_dir.glob("test_*.py"))
        if not has_tests:
            missing.append(name)
    assert not missing, f"skills without a tests/<name>/ directory: {missing}"
