# AGENTS.md

Read this file first. It is the single index of the project. It links to each owner file and does not repeat its content.

open-skills: a collection of production-grade skills for AI coding agents. The centerpiece is `skills/transcript-digest/` — one skill set that turns any video, podcast, or transcript file into a speaker-labeled transcript plus a per-chapter TLDR summary. See [README.md](README.md) for the feature summary.

## Read order

1. This file.
2. [README.md](README.md): what the collection contains and what transcript-digest does.
3. [docs/rules/workflow.md](docs/rules/workflow.md): task steps, source of truth, Git, memory.
4. [docs/rules/content.md](docs/rules/content.md): numbered design rules. Numbering is stable.
5. [docs/rules/safety.md](docs/rules/safety.md): data, AI limits, supply chain.
6. [docs/rules/testing.md](docs/rules/testing.md): checks to run before reporting done.

## Hard limits

The linked file owns each rule.

- Do not commit, push, or change Git setup. Git is for the user. See [workflow](docs/rules/workflow.md#git).
- Do not use sudo. See [safety](docs/rules/safety.md#operations).
- Write output in English. See [content rule 8](docs/rules/content.md).
- Never load a skill live from the internet at runtime. See [safety](docs/rules/safety.md#supply-chain).
- Never save secrets or real personal data. See [safety](docs/rules/safety.md#personal-data).

## Workspace and permissions

- Use relative paths. Work only within the workspace.
- Do not execute Git commands. Git operations are managed by the project owner.
- Do not use sudo. Do not modify filesystem permissions, ownership or ACLs. Do not bypass sandbox restrictions.
