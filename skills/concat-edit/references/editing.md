# Editable Concat operations


Use the actual schemas and returned IDs. Tested sequence:

1. `project_create` takes `location`, `name`, and `video` (`width`, `height`, `rateNum`, `rateDen`). Use `project_open` for existing work.
2. `media_import` takes the project `path` and source `file`; keep its `createdId` as the media ID.
3. `clip_add` takes `path`, `mediaId`, `trackId` and timeline `start`. The initial clip covers the full source.
4. `clip_trim` at the `start` edge uses `delta = source_start`; at the `end` edge use `delta = source_end - full_source_duration`. Omit zero trims. Then `clips_move` to the intended timeline start because a start trim moves that edge. Use `clips_split` where requested.
5. Inspect `timeline_read`: compare actual source starts, durations, order and total with the approved ranges. Account explicitly for the source/output frame grid; do not silently substitute boundaries.

Keep text, music and captions editable:

- `title_add` supplies timed title text/style. Use a readable installed font; DejaVu Sans was tested on this Linux host.
- Import the user's local music to a separate lane with `track_add`/`clip_add`; use `clip_update` for volume/fades. Preserve source sound unless muting was requested. Do not download music or models implicitly.
- `captions_add` accepts `{start, end, text}` in **timeline seconds**. Map original-source subtitle times through the approved cuts. Native timed captions are tested; SRT interchange and transcription are separate work. Never invent speech text.
- The reviewed 0.2.13 MCP schema has no marker operation. Preserve range labels/timecodes in the review record and disclose the missing native markers. Do not write guessed native project XML/JSON to add them.

Call `project_save` before handoff. Inspect the saved state; record its revision and media identities, including added/relinked media. Hash locally readable `project.concat` and `concat.json`; for remote work retain the full `project_get` snapshot available through MCP. Disclose that unsaved GUI edits are not represented.

