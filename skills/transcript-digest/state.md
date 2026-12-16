# Metadata enrichment

Status: complete. Final publishing enriches meta.json without changing storage keys.
Existing outputs need publishing again; missing language first needs frontmatter
or script processing. The contract is in docs/meta-format.md.

Checks in this session:
- `uv run --no-sync pytest tests/transcript-digest/ tests/test_skill_security.py`: 49 passed.
- `node --experimental-strip-types skills/transcript-digest/scripts/meta.test.ts`: 8 passed.
- `node --experimental-strip-types --test skills/transcript-digest/local/scripts/transcript.test.ts skills/transcript-digest/local/scripts/security.test.ts skills/transcript-digest/youtube/scripts/transcript.test.ts skills/transcript-digest/youtube/scripts/security.test.ts skills/transcript-digest/scripts/meta.test.ts`: all five files passed.
- `node --experimental-strip-types --check` on publish.ts, chunk-and-label.ts and local/scripts/main.ts: passed.
- Local ingestion smoke check with synthetic SRT and a stub repository: passed.
- Changed-file Markdown links and trailing whitespace: passed.
- `./tests/check-memory.sh`: passed.

`bun test skills/transcript-digest/` could not run: Bun is not installed.
The @inbox/object-store package is also unavailable; real storage uploads and
live model language detection were not exercised. Detection samples at most
6000 characters and adds one call only when language is missing.
