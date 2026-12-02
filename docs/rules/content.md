# Content Rules

How code and docs in open-skills are written. Numbering is stable.

## Principles

- **DRY** — Don't Repeat Yourself:
  - One fact, one place. A format, a prompt template, or a convention is defined once and linked.
  - Shared skill logic lives in the parent skill's `scripts/` and `docs/`, not copy-pasted between sub-skills. The second occurrence is the signal to move it up.
  - DRY is about knowledge, not lines: similar but semantically different code in two sub-skills is not a duplicate.
- **KISS:** plain, boring solutions. No frameworks, abstractions, or config layers until a real need appears.
- **YAGNI** — You Aren't Gonna Need It:
  - A feature is built for a real user task, never "for later". No empty placeholder folders for future skills.
  - Do not add sub-skills, export formats, or settings nobody asked for.
  - If it is needed later, build it later: waiting is cheaper than throwing code away.
- **SOLID** — as applied to skills:
  - **S — Single Responsibility:** one script, one reason to change. Fetching, labeling, and publishing live in separate scripts.
  - **O — Open/Closed:** a new source (a new sub-skill) is a new folder with its own `SKILL.md` and `scripts/` — no edits to the other sub-skills.
  - **L — Liskov Substitution:** every sub-skill produces the same output shape (speaker-labeled `transcript.md` plus `chapters-summary.md`), so shared scripts work over any of them.
  - **I — Interface Segregation:** each sub-skill is self-contained and liftable standalone; it depends only on the shared conventions it actually uses.
  - **D — Dependency Inversion:** shared scripts depend on the cached transcript contract, not on a concrete source API.
  - Applicability bound: if a letter needs a wrapper with no logic of its own, the letter lost (see KISS/YAGNI).

## Rules

1. The product: a collection of production-grade skills for AI coding agents. The centerpiece is `skills/transcript-digest/`.
2. Layout: `skills/<name>/` for developed skills, `docs/rules/` for governance, `tests/` for repo-level checks. New top-level dirs need a user request.
3. A skill's entry point is its `SKILL.md`; shared conventions and scripts live beside it, not in a global utils folder.
4. Keep values in the form the platform API gives you. No mapping layers for the sake of mapping layers.
5. Do not invent external API capabilities. If an API limit blocks a feature, record it as a `TODO: verify with API docs` comment.
6. Secrets and tokens live in `.env` (gitignored). Never hardcode them, never commit real user data.
7. File and folder names: lowercase ASCII slugs.
8. All docs, README, and agent reports: English.
9. Quantify performance claims only with numbers from a real benchmark in this repo. Otherwise state the result without a number.
