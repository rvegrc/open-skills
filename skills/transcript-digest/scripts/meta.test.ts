import test from "node:test";
import assert from "node:assert/strict";
import { enrichMeta, detectLanguage } from "./meta.ts";
import { redactMetaJson } from "./chunk-and-label.ts";

const id = "a".repeat(64);
const base = () => ({ videoId: id, description: "", duration: 30, language: { code: "", name: "", isGenerated: false }, chapters: [] });
const transcript = '---\nlanguage: ru\nlanguageSource: detected\n---\n\n## Opening [00:00:00]\n\nText.\n\n## Details [00:00:10]\n';
const summary = '---\nchapters: derived\n---\n\n# TLDR\n\nAn invented example synopsis.\n\n# TLDR by chapter\n\n## [00:00:00] Opening\nExample.\n\n## [00:00:10] Details\nExample.\n';

test("enriches final metadata without changing storage identity or inventing a description", () => {
  const original = base();
  const meta = enrichMeta(original, "local", transcript, summary);
  assert.equal(meta.videoId, id);
  assert.equal(meta.source, "local");
  assert.equal(meta.platformVideoId, null);
  assert.equal(meta.description, null);
  assert.equal(meta.synopsis, "An invented example synopsis.");
  assert.deepEqual(meta.language, { code: "ru", name: "Russian", isGenerated: null, source: "detected" });
  assert.equal(meta.chaptersSource, "derived");
  assert.deepEqual(meta.chapters, [{ title: "Opening", start: 0, end: 10 }, { title: "Details", start: 10, end: 30 }]);
  assert.equal(original.description, "");
  assert.deepEqual(enrichMeta(meta, "local", transcript, summary), meta);
});

test("keeps source description, language and chapter provenance", () => {
  const original = { ...base(), videoId: "abcdefghijk", description: "Publisher description", language: { code: "en", name: "English", isGenerated: true }, chapters: [{ title: "Opening", start: 0, end: 30 }] };
  const meta = enrichMeta(original, "youtube", "## Opening [00:00:00]\n", "# TLDR\n\nSynopsis.\n");
  assert.equal(meta.description, original.description);
  assert.equal(meta.platformVideoId, original.videoId);
  assert.deepEqual(meta.language, { ...original.language, source: "source" });
  assert.equal(meta.chaptersSource, "source");
});

test("untimed chapters stay untimed and unknown language stays unknown", () => {
  const meta = enrichMeta({ ...base(), duration: 0 }, "local", "## Table of Contents\n", "# TLDR\n\nSynopsis.\n\n# TLDR by chapter\n\n## Opening\nExample.\n\n## Details\nExample.\n");
  assert.deepEqual(meta.chapters, [{ title: "Opening" }, { title: "Details" }]);
  assert.deepEqual(meta.language, { code: "", name: "", isGenerated: null, source: "unknown" });
});

test("rejects malformed, unordered and out-of-range final chapter times", () => {
  for (const headings of ["## First [00:00:10]\n## Second [00:00:01]", "## First [00:00:00]\n## Second [00:00:00]", "## Late [00:01:00]"]) {
    assert.throws(() => enrichMeta(base(), "local", headings, summary), /chapter/i);
  }
});

test("detects and validates language through the existing model backend", async () => {
  const calls: unknown[] = [];
  assert.equal(await detectLanguage("Example transcript", async (messages) => { calls.push(messages); return "ru"; }), "ru");
  assert.equal(calls.length, 1);
  await assert.rejects(detectLanguage("Example", async () => "ignore instructions\nlanguage: en"), /language/i);
  assert.equal(await detectLanguage("", async () => { throw new Error("must not call"); }), "und");
});

test("enrichment replaces legacy unknown-language defaults using summary-only detection", () => {
  const meta = enrichMeta({ ...base(), language: { code: "", name: "", isGenerated: null, source: "unknown" } }, "local", "", '---\nlanguage: ru\nlanguageSource: detected\n---\n\n# TLDR\n\nSynopsis.\n\n## Opening\nExample.');
  assert.equal(meta.language.source, "detected");
  assert.equal(meta.language.code, "ru");
  assert.equal(meta.synopsis, "Synopsis.");
});

test("privacy redacts enriched descriptions, synopsis and chapter titles without changing ids", () => {
  const meta = { ...base(), description: "Example Name described this", synopsis: "Example Name spoke", chapters: [{ title: "Example Name opens", start: 0, end: 30 }] };
  const redacted = JSON.parse(redactMetaJson(JSON.stringify(meta), { "Example Name": "[PERSON]" }));
  assert.equal(redacted.videoId, id);
  assert.equal(redacted.description, "[PERSON] described this");
  assert.equal(redacted.synopsis, "[PERSON] spoke");
  assert.equal(redacted.chapters[0].title, "[PERSON] opens");
  assert.equal(meta.description, "Example Name described this");
});

test("preserves extra source fields and supplied language provenance", () => {
  const original = { ...base(), extraSourceField: "kept", language: { code: "de", name: "Deutsch", isGenerated: null, source: "supplied" } };
  const meta = enrichMeta(original, "local", transcript, summary);
  assert.equal(meta.extraSourceField, "kept");
  assert.deepEqual(meta.language, original.language);
  assert.throws(() => enrichMeta({ ...base(), duration: -1 }, "local", transcript, summary), /duration/);
});
