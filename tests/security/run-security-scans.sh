#!/usr/bin/env bash
# Security-scan every skill in skills/ with three frameworks:
#   1. NVIDIA SkillSpector  (LLM judge)
#   2. Cisco skill-scanner  (LLM judge)
#   3. Snyk agent-scan      (cloud analysis; needs SNYK_TOKEN)
#
# The LLM judge for the first two is configured through agent-agnostic env
# vars, so the script works the same no matter which agent (pi, Claude Code,
# Codex, Cline, ...) or CI job invokes it:
#
#   SKILL_SCAN_BASE_URL  — OpenAI-compatible endpoint, e.g. https://host/v1   (required for LLM)
#   SKILL_SCAN_API_KEY   — bearer token for that endpoint                     (required for LLM)
#   SKILL_SCAN_MODEL     — model id as the endpoint lists it                  (required for LLM)
#
# Any OpenAI-compatible endpoint works (OpenAI, LiteLLM, Bifrost, Ollama, vLLM,
# corporate gateway). The script maps these three vars onto each scanner's
# native configuration. Keys are exported only to the scanner subprocesses —
# never written to disk or printed.
#
# Env:
#   tests/security/.venv    — created per README (uv venv + uv pip install)
#   SNYK_TOKEN              — optional; snyk leg is skipped with a notice when unset
#   SECURITY_SCAN_NO_LLM=1  — force static-only scans (SkillSpector --no-llm, Cisco without --use-llm)
# Reports: tests/security/reports/<timestamp>/<skill>/<tool>.{json,txt}
set -uo pipefail

REPO="$(cd "$(dirname "$0")/../.." && pwd)"
VENV="$REPO/tests/security/.venv"
STAMP="$(date +%Y%m%d-%H%M%S)"
OUT="$REPO/tests/security/reports/$STAMP"
SKILLS_DIR="$REPO/skills"

fail=0
declare -A STATUS

NO_LLM="${SECURITY_SCAN_NO_LLM:-0}"

if [ "$NO_LLM" != 1 ]; then
    missing=""
    for v in SKILL_SCAN_BASE_URL SKILL_SCAN_API_KEY SKILL_SCAN_MODEL; do
        [ -z "${!v:-}" ] && missing="$missing $v"
    done
    if [ -n "$missing" ]; then
        echo "ERROR: LLM judge requested but missing:$missing"
        echo "       Set all three (see README) or run with SECURITY_SCAN_NO_LLM=1."
        exit 2
    fi
    # Map the neutral config onto each scanner's native variables.
    export SKILLSPECTOR_PROVIDER=openai_compatible
    export SKILLSPECTOR_COMPAT_BASE_URL="$SKILL_SCAN_BASE_URL"
    export SKILLSPECTOR_COMPAT_API_KEY="$SKILL_SCAN_API_KEY"
    export SKILLSPECTOR_MODEL="$SKILL_SCAN_MODEL"

    export SKILL_SCANNER_LLM_PROVIDER=openai-compatible
    export SKILL_SCANNER_LLM_BASE_URL="$SKILL_SCAN_BASE_URL"
    export SKILL_SCANNER_LLM_API_KEY="$SKILL_SCAN_API_KEY"
    export SKILL_SCANNER_LLM_MODEL="openai/$SKILL_SCAN_MODEL"
fi

echo "== security scan of skills/ =="
if [ "$NO_LLM" = 1 ]; then
    echo "   judge: static-only (SECURITY_SCAN_NO_LLM=1)"
else
    echo "   judge: $SKILL_SCAN_MODEL @ $SKILL_SCAN_BASE_URL"
fi
echo "   reports: $OUT"
echo

for skill in "$SKILLS_DIR"/*/; do
    name="$(basename "$skill")"
    [ -f "$skill/SKILL.md" ] || continue
    mkdir -p "$OUT/$name"
    echo "--- $name ---"

    # 1. NVIDIA SkillSpector -------------------------------------------------
    if [ -x "$VENV/bin/skillspector" ]; then
        args=(scan "$skill" --format json --output "$OUT/$name/skillspector.json")
        [ "$NO_LLM" = 1 ] && args+=(--no-llm)
        if "$VENV/bin/skillspector" "${args[@]}" >"$OUT/$name/skillspector.txt" 2>&1; then
            STATUS["$name/skillspector"]=ok
        else
            STATUS["$name/skillspector"]="FAIL(rc=$?)"
            fail=1
        fi
    else
        STATUS["$name/skillspector"]=missing
    fi

    # 2. Cisco skill-scanner -------------------------------------------------
    if [ -x "$VENV/bin/skill-scanner" ]; then
        args=(scan "$skill" --format json --output "$OUT/$name/cisco.json" --lenient)
        [ "$NO_LLM" = 1 ] || args+=(--use-llm)
        if "$VENV/bin/skill-scanner" "${args[@]}" >"$OUT/$name/cisco.txt" 2>&1; then
            STATUS["$name/cisco"]=ok
        else
            STATUS["$name/cisco"]="FAIL(rc=$?)"
            fail=1
        fi
    else
        STATUS["$name/cisco"]=missing
    fi

    # 3. Snyk agent-scan -----------------------------------------------------
    # Cloud-backed; no local LLM-judge mode exists. Runs only with SNYK_TOKEN.
    # --dangerously-run-mcp-servers is NOT set: nothing here starts MCP servers.
    if [ -n "${SNYK_TOKEN:-}" ] && command -v uvx >/dev/null; then
        if uvx snyk-agent-scan@latest --path "$skill" --json >"$OUT/$name/snyk.json" 2>"$OUT/$name/snyk.txt"; then
            STATUS["$name/snyk"]=ok
        else
            STATUS["$name/snyk"]="FAIL(rc=$?)"
            fail=1
        fi
    else
        STATUS["$name/snyk"]="skipped (no SNYK_TOKEN)"
    fi
done

echo
echo "== summary =="
for k in "${!STATUS[@]}"; do printf "  %-40s %s\n" "$k" "${STATUS[$k]}"; done | sort
echo
echo "reports in $OUT"
exit $fail
