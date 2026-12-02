# Workflow Rules

## Task execution

1. Read the owning doc: the skill's `SKILL.md`, the rule files, or the user request in chat.
2. State the applicable rules and announce the files to change.
3. Keep changes within the authorized scope. Touch only the requested skill or file.
4. Read the target file before changing it. Preserve unrelated user edits.

## Source of truth

- [AGENTS.md](../../AGENTS.md) is the index; each rule file owns its own rules.
- A skill's `SKILL.md` owns the skill's behavior; its `docs/` own its conventions.
- The user's edited version of a file wins over an agent draft.
- Do not change approved content to conceal a formatting defect.
- Resolve genuine ambiguity with the user. Do not invent content.

## Git

- Git is for the user only. Agents do not commit, push, or change Git setup.
- Do not change Git ownership or use `safe.directory` without explicit user instruction.

## Memory

- Project memory lives in `.agents/memory/`. Do not keep project memory in a personal agent memory.
- Read `.agents/memory/MEMORY.md` at the start of a task, when it exists.
- One file per fact. Keep one index line per file in `MEMORY.md`.
- Update an existing file before creating a new one. Delete a memory that is wrong.
- Do not save what the repository already records (MD files, skills, Git history).
- Never save secrets or real personal data.

## Documentation and skills

- Design decisions go to `docs/` MD files, not only to chat.
- Update AGENTS.md only when rule files, links, or blockers change.
- Install skills only when needed and authorized; pin them in `skills-lock.json`.
