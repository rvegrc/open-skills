# meta.json

`meta.json` keeps its existing filename and storage location. Ingestion writes source
metadata; the final `scripts/publish.ts` step enriches it from the finished
`transcript.md` and `chapters-summary.md` before exporting and uploading. This step
is shared by agent-driven and script-driven workflows.

| Field | Meaning |
|---|---|
| `videoId` | Existing storage identity: platform ID for YouTube, full SHA-256 input hash for local files. Never shorten or replace it. |
| `source` | `youtube` or `local`, describing the ingestion path. |
| `platformVideoId` | YouTube ID for YouTube ingestion; otherwise unknown (`null`) unless already supplied in metadata. Never use it to change storage keys. |
| `description` | Original source description, preserved verbatim; `null` when unavailable. Never fill it with generated text. |
| `synopsis` | Generated overall TLDR from the final summary. |
| `language.code`, `language.name` | BCP 47 code and English display name; empty when unavailable, or `und` for an inconclusive detection. |
| `language.source` | `source`, `supplied`, `detected`, or `unknown`. |
| `language.isGenerated` | Whether captions were automatically generated, independently of language detection. `null` when unknown for local files. |
| `chapters` | Final chapter titles and, for timed sources, numeric `start`/`end` in seconds. Untimed chapters contain only a title; an unknown last end is omitted. |
| `chaptersSource` | `source`, `derived`, or `unknown`. |

Before publishing in the agent-driven workflow, preserve supplied language in the
transcript frontmatter. If it is missing, identify the main transcript language and
add `language: <code>` and `languageSource: detected`; use `und` if uncertain.
Mark inferred chapter lists with `chapters: derived` in summary frontmatter.
Copy timed boundaries from actual transcript cues. Never invent timing for prose.

The script-driven CLI detects missing language through the configured model using
a sample of at most 6000 characters, with no new dependency. Mixed-language sources
may need an explicit `--language` during local ingestion. Existing language is
preserved. Detection adds one model call only when language is missing.

Publishing updates the local `meta.json`, preserving source description and other
source fields. Privacy mode applies the redaction map to uploaded descriptions,
synopsis and chapter titles as well as title/channel; local original source values
and user input files remain intact. Existing storage paths and hashes are unchanged.
Re-run publishing on an existing completed output directory to enrich its metadata;
for missing language, first add the language frontmatter or re-run script processing.
