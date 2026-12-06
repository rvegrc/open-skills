# tests/security — security scanners for skills/

Runs three agent-skill security scanners against every skill in `skills/`:

| Tool | Judge | Notes |
|---|---|---|
| NVIDIA SkillSpector | LLM (pi's model) | 71 static patterns + LLM semantic pass |
| Cisco skill-scanner | LLM (pi's model) | YARA/AST/dataflow + LLM judge |
| Snyk agent-scan | Snyk cloud | Needs `SNYK_TOKEN`; skipped otherwise |

The LLM judge for the first two talks to any OpenAI-compatible endpoint,
configured through three agent-agnostic env vars — the script behaves the same
under pi, Claude Code, Codex, Cline, or plain CI:

```bash
export SKILL_SCAN_BASE_URL="https://your-endpoint/v1"   # OpenAI, LiteLLM, Bifrost, Ollama, ...
export SKILL_SCAN_API_KEY="..."
export SKILL_SCAN_MODEL="model-id-as-the-endpoint-lists-it"
```

Keys are exported only to the scanner subprocesses, never written to reports.
A template listing every key lives at the repo root: [`.env.example`](../../.env.example).
Keep the real file outside the repo (e.g. `/etc/openskills.env`, mode 600) and
`source` it before running.

## Setup (uv)

```bash
uv venv tests/security/.venv --python 3.13
uv pip install --python tests/security/.venv/bin/python \
    skillspector cisco-ai-skill-scanner
```

(Python 3.12/3.13 recommended: prebuilt YARA wheels. `uvx snyk-agent-scan`
needs no install, just `uv` on PATH and `SNYK_TOKEN` in the env.)

## Run

```bash
tests/security/run-security-scans.sh                          # all three, LLM judge on
SECURITY_SCAN_NO_LLM=1 tests/security/run-security-scans.sh   # static only, no LLM vars needed
SNYK_TOKEN=... tests/security/run-security-scans.sh           # include snyk
```

Reports land in `tests/security/reports/<timestamp>/<skill>/<tool>.json`
(git-ignored). Exit code is non-zero when any scanner fails.

This is a manual check, not part of `pytest tests/`: the scanners download
packages and call an LLM, which doesn't belong in the default suite per
docs/rules/testing.md.
