# open-skills

Production-grade skills for AI coding agents.

## transcript-digest

Video, podcast, or transcript file → **speaker-labeled transcript** + **per-chapter TLDR summary**.

- YouTube, rutube.ru, or local file (SRT/VTT/txt/md) — one entry point, three standalone sub-skills
- Agent-driven or script-driven (`chunk-and-label.ts`, any OpenAI-compatible endpoint)
- Model-size-aware chunking, speaker identification, term normalization
- Exports: JSON, SRT, VTT, TSV, DOCX, PDF + object-store upload
- Documented security contract for untrusted input
- Covered by unit tests

See [`skills/transcript-digest/SKILL.md`](skills/transcript-digest/SKILL.md). Third-party skills are pinned in [`skills-lock.json`](skills-lock.json).
