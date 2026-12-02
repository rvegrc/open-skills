# open-skills

Production-grade skills for AI coding agents.

## transcript-digest

Video, podcast, or transcript file → **speaker-labeled transcript** + **per-chapter TLDR summary**.

- YouTube URL or local file (SRT/VTT/txt/md) — one entry point, two standalone sub-skills;
- Agent-driven or script-driven (`chunk-and-label.ts`, any OpenAI-compatible endpoint)
- Model-size-aware chunking, speaker identification, term normalization
- Exports: JSON, SRT, VTT, TSV, DOCX, PDF + object-store upload
- Documented security contract for untrusted input
- Covered by unit tests

See [`skills/transcript-digest/SKILL.md`](skills/transcript-digest/SKILL.md).

## humanizer-multi

Text in any language → de-AI-ed text, routed to the right editor by detected language.

- Detects language per text (and per block of mixed text), not per request
- English → `humanizer`; Russian → bundled `ru/` mix of humanizer-ru + prose-polish-ru
- Deterministic linter for hard AI-pattern bans, copied verbatim from the source
- Parity tests flag drift when a source skill is updated

See [`skills/humanizer-multi/SKILL.md`](skills/humanizer-multi/SKILL.md).

## Tests

Each skill has its own test directory: `tests/<skill-name>/`. Run all from the repo root:

```bash
uv run pytest tests/          # everything
uv run pytest tests/humanizer-multi/   # one skill
```

- `tests/humanizer-multi/` — linter unit tests (hard bans fail the gate, soft markers only warn), e2e routing contract (language detection + SKILL.md routes), parity tests that fail when an installed source skill drifts from the mix.
- `tests/transcript-digest/` — contract tests: two sub-skills (youtube, local), no rutube fetcher, Rutube URLs routed to local, shared docs/scripts intact. The skill's own bun tests live beside its scripts and need bun.
- `tests/check-memory.sh` — project memory format check, runs in `.githooks/pre-commit`.

Third-party skills are pinned in [`skills-lock.json`](skills-lock.json).
