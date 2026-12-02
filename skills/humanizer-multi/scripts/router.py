"""Language detection for humanizer-multi routing.

One function, deliberately dumb: counts Cyrillic vs Latin letters. URLs and
ASCII words inside a Russian sentence (Tesla, OpenAI) are noise below the
threshold. Shared by tests and by agents that want a deterministic check
instead of eyeballing the language.

shortcut: Cyrillic/Latin only, other scripts return "unknown" — upgrade when
the skill gains a sub-skill for another script.
"""
import re
import sys

CYRILLIC = re.compile(r"[Ѐ-ӿ]")
LATIN = re.compile(r"[A-Za-z]")
URL = re.compile(r"https?://\S+|\bwww\.\S+")

# Below this share of the total letters a script is treated as noise
# (a name, a term, a URL remnant), not a second language block.
MIXED_THRESHOLD = 0.15


def detect_language(text: str) -> str:
    """Return "ru", "en", "mixed", or "unknown" for the given text."""
    text = URL.sub(" ", text)
    cyr = len(CYRILLIC.findall(text))
    lat = len(LATIN.findall(text))
    total = cyr + lat
    if total == 0:
        return "unknown"
    if cyr and lat and min(cyr, lat) / total >= MIXED_THRESHOLD:
        return "mixed"
    return "ru" if cyr else "en"


if __name__ == "__main__":
    print(detect_language(sys.stdin.read()))
