# Testing Rules

- Run applicable checks before completing work. Report the exact commands and results.
- Do not change a check or an approved description merely to make a failure pass.
- Never report historical verification as a check performed in the current session.

## Current checks

- `./tests/check-memory.sh` — project memory format check (frontmatter, index links, no secrets). Runs in `.githooks/pre-commit`; relevant only when `.agents/memory/` exists.
- Skill changes: run the skill's own tests before reporting done (for example `bun test` in `skills/transcript-digest/` for `*.test.ts`, `pytest` for `test_*.py`).
- Documentation-only changes: check links and trailing whitespace.
