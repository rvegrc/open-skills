# open-skills

Production-grade skills for AI coding agents.

## transcript-digest

Video, podcast, or transcript file → **speaker-labeled transcript** + **per-chapter TLDR summary**.

- YouTube URL or local file (SRT/VTT/txt/md) — one entry point, two standalone sub-skills;
- Agent-driven or script-driven (`chunk-and-label.ts`, any OpenAI-compatible endpoint)
- Model-size-aware chunking, speaker identification, term normalization
- Opt-in privacy mode: private names and contact data → stable pseudonyms, applied to exports and uploads too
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

## p3express

Project management with [P3.express](https://omimo.org/en/modules/p3.express/) → drafts,
agendas, registers, and decision packs for all 33 management activities.

- One entry point (`p3express`) routes to seven sub-skills by activity group: project
  initiation A01–A10, monthly initiation B01–B05, weekly management C01–C04, daily
  management D01–D02, monthly closure E01–E03, project closure F01–F06, post-project G01–G03
- Knowledge base: the official P3.express manual v2 and micro.p3.express (OMIMO, CC BY 4.0)
- Contracts for the four documents (Project Description, Deliverables Map, Follow-Up
  Register, Health Register) and the focused-communication convention
- Micro flavor for 1–7 person teams; go/no-go and approvals always stay with humans

See [`skills/p3express/SKILL.md`](skills/p3express/SKILL.md).

## Tests

Each skill has its own test directory: `tests/<skill-name>/`. Run all from the repo root:

```bash
uv run pytest tests/          # everything
uv run pytest tests/humanizer-multi/   # one skill
```

- `tests/humanizer-multi/` — linter unit tests (hard bans fail the gate, soft markers only warn), e2e routing contract (language detection + SKILL.md routes), parity tests that fail when an installed source skill drifts from the mix.
- `tests/transcript-digest/` — contract tests: two sub-skills (youtube, local), no rutube fetcher, Rutube URLs routed to local, shared docs/scripts intact. The skill's own bun tests live beside its scripts and need bun.
- `tests/p3express/` — contract tests: seven sub-skills (one per activity group), full A01–G03 activity coverage, routing table and shared docs intact, OMIMO attribution present.
- `tests/concat-edit/` — contract tests: guidance routing table, review-record template, time convention, the documented 0.2.13 MCP operation set, and the approval/export boundaries; the eval set is pinned by `test_concat_edit_evals.py`.
- `tests/check-memory.sh` — project memory format check, runs in `.githooks/pre-commit`.
- `tests/test_skill_coverage.py` — fails when a skill ships without its `tests/<name>/` directory.
- `tests/test_skill_security.py` — static security check over every skill: secret-looking literals in tracked files and runtime pipe-to-shell in executable code; complements the manual scanners in `tests/security/`.

Third-party skills are pinned in [`skills-lock.json`](skills-lock.json).
