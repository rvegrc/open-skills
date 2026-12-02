#!/usr/bin/env bash
# Project memory follows docs/rules/workflow.md#memory. Run by .githooks/pre-commit.
set -uo pipefail
cd "$(dirname "$0")/.."

dir=.agents/memory
index=$dir/MEMORY.md
fail=0
err() { echo "memory: $*" >&2; fail=1; }

[ -f "$index" ] || { err "missing $index"; exit 1; }

for f in "$dir"/*.md; do
  base=$(basename "$f")
  [ "$base" = MEMORY.md ] && continue
  head=$(awk 'NR==1 && $0!="---"{exit} NR>1 && $0=="---"{exit} NR>1{print}' "$f")
  [ -n "$head" ] || { err "$base: no frontmatter"; continue; }
  name=$(sed -n 's/^name: *//p' <<<"$head")
  type=$(sed -n 's/^ *type: *//p' <<<"$head")
  [ "$name" = "${base%.md}" ] || err "$base: name '$name' is not the file name"
  grep -q '^description: *[^ ]' <<<"$head" || err "$base: no description"
  case $type in
    project|feedback) grep -q '^\*\*Why:\*\*' "$f" && grep -q '^\*\*How to apply:\*\*' "$f" \
                        || err "$base: $type needs **Why:** and **How to apply:**" ;;
    reference) ;;
    *) err "$base: type '$type' is not project, feedback, or reference" ;;
  esac
  grep -q "($base)" "$index" || err "$base: no line in MEMORY.md"
done

for link in $(grep -o '([^)]*\.md)' "$index" | tr -d '()' | grep -v /); do
  [ -f "$dir/$link" ] || err "MEMORY.md links to missing $link"
done

# ponytail: catches KEY=value and PASSWORD=value only, not every secret format.
grep -nEi '(key|secret|password|token)[A-Z_]*=[^ <`]' "$dir"/*.md && err "possible secret value above"

[ $fail = 0 ] && echo "ok: project memory"
exit $fail
