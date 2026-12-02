"""Unit tests for ru/scripts/lint.py (copied from smixs/humanizer-ru).

The linter is the only executable in the mix; these tests pin the contract the
SKILL.md workflow relies on: exit code 1 on hard bans, 0 on clean text.
"""
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent.parent
SKILL_DIR = REPO / "skills" / "humanizer-multi"

LINT = str(SKILL_DIR / "ru" / "scripts" / "lint.py")


def run_lint(text: str) -> subprocess.CompletedProcess:
    # python3, not sys.executable: inside the sandbox sys.executable points to
    # the uv venv outside the mount, which can't see the skill files.
    return subprocess.run(
        ["python3", LINT],
        input=text,
        capture_output=True,
        text=True,
    )


# --- hard bans (ERROR, gate fails) ---

HARD_BANS = [
    pytest.param("Это не просто инструмент, а прорыв.", id="negative-parallelism"),
    pytest.param("Это не только быстро, но и дёшево.", id="not-only-but-also"),
    pytest.param("Важный результат — он всё меняет.", id="em-dash"),
    pytest.param("Рост выручки > 20% за год.", id="math-signs"),
    pytest.param("Полный разбор тут ppl-ai-file-upload в приложении.", id="chatbot-artifact"),
]

# --- soft markers (WARN at most, gate passes) ---

SOFT_MARKERS = [
    pytest.param("Ключевой фактор успеха.", id="ai-dictionary"),
    pytest.param("В современном мире всё меняется.", id="stop-word"),
]


@pytest.mark.parametrize("text", HARD_BANS)
def test_hard_ban_fails_gate(text):
    r = run_lint(text)
    assert r.returncode == 1, f"expected gate failure for: {text!r}"
    assert "ERROR" in r.stdout
    assert "ГЕЙТ НЕ ПРОЙДЕН" in r.stdout


@pytest.mark.parametrize("text", SOFT_MARKERS)
def test_soft_marker_warns_but_passes(text):
    r = run_lint(text)
    assert r.returncode == 0, f"soft marker must not fail the gate: {text!r}"
    assert "WARN" in r.stdout


def test_clean_text_passes_silently():
    r = run_lint("Мы выросли на 40% за год. Половина команды в восторге. Я пока между.")
    assert r.returncode == 0
    assert "ERROR" not in r.stdout
    assert "гейт пройден" in r.stdout


def test_counts_reported():
    r = run_lint("Это не просто инструмент, а прорыв — в современном мире.")
    assert "2 errors" in r.stdout
    assert "warnings" in r.stdout
