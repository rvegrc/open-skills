---
name: skill-frontmatter-yaml
description: SKILL.md frontmatter must parse as strict YAML for external installers
metadata:
  type: project
---

SKILL.md frontmatter is consumed by external tooling (`npx skills add`) with a
strict YAML parser. A colon+space inside a plain-scalar value
(`description: ... delegates: English text ...`) is read as a nested mapping
inside a compact mapping and fails the whole install.

**Why:** One bad frontmatter skipped the entire humanizer-multi skill on
install. The error surfaces in the user's CLI, not in our CI, unless tested.

**How to apply:** Never put `: ` inside an unquoted frontmatter value. Use a
folded block scalar (`description: >`) for long descriptions and avoid colons
inside them. `tests/test_skill_frontmatter.py` parses every shipped SKILL.md
with PyYAML and fails on invalid frontmatter.
