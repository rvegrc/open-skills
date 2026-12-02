# Testing Rules

- Run applicable checks before completing work. Report the exact commands and results.
- Do not change a check or an approved description merely to make a failure pass.
- Never report historical verification as a check performed in the current session.

## Current checks

- `./tests/check-memory.sh` — project memory format check (frontmatter, index links, no secrets). Runs in `.githooks/pre-commit`; relevant only when `.agents/memory/` exists.
- `uv run pytest tests/` — repo-level tests. Each skill in `skills/` gets its own directory `tests/<skill-name>/` with unit tests (executables), contract tests (the skill's documented behavior), and, where the skill derives from installed sources, parity tests that detect source updates. Test TDD-style: red first, then green. Parity tests skip cleanly when `.agents/skills/` is absent (standalone checkout).
- Skill changes: run `uv run pytest tests/<skill-name>/` before reporting done; run the skill's own bundled tests too when it has them (for example `bun test` in `skills/transcript-digest/`).
- Documentation-only changes: check links and trailing whitespace.
