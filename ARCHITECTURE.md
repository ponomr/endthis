# endthis

```mermaid
flowchart LR
  CI --> Tests
  CI --> Checker
  Tests -->|subprocess| Checker
  Checker --> Manifests
  Checker --> Marketplaces
  Checker --> Skill
  Marketplaces --> Manifests
  Manifests --> Skill
  Skill --> Harnesses
```

## Ownership

| Path | Role and dependencies |
|---|---|
| .github/workflows/check.yml | Checks the checkout with Python on pushes to main and pull requests |
| tests/test_check.py | Copies package fixtures, runs the checker and compares both streams and exit status using unittest |
| scripts/check.py | Reads JSON, skill frontmatter and local links with json, pathlib and re. Returns status via sys |
| .claude-plugin/marketplace.json | Claude Code listing for .claude-plugin/plugin.json |
| .agents/plugins/marketplace.json | Codex listing for .codex-plugin/plugin.json |
| .cursor-plugin/marketplace.json | Cursor listing for .cursor-plugin/plugin.json |
| Three plugin.json files | Host-specific metadata for the same skills directory |
| skills/endthis/SKILL.md | Session closure procedure using references/harnesses.md |
| skills/endthis/references/harnesses.md | Host-specific instructions |
| README.md and README.ru.md | Installation, invocation and releases for the same three hosts |

## Priorities

Through 9c80c61, `git log --no-merges --format= --name-only` gives three
touches for README.md and one for each other file. The README has no execution
path. Rank the tied checker issues by risk to release validation.

1. CI exercises only the valid checkout. A checker that always succeeds could pass.
2. Name and version checks duplicate sorting, formatting and mismatch logic.
3. A skill is read twice. Links and metadata can come from different revisions.
4. A path-indexed manifest dictionary is only consumed through its values.
5. Three diagnostics recompute the same relative path.

No layer bypass or redundant single-caller interface was found. Both manifest
groups use load. The checker uses only standard library imports. Host metadata
repeats by design because each installer reads its own files.

## Evidence

Run `python3 scripts/check.py` and `python3 -B -m unittest discover -s tests`.
All six cases passed on the original checker. Count the existing manifest check
separately from unittest cases. The maximum covers all tracked text. The skill
remains the largest file. The tests invoke the checker in one direction only.

| Step | Unit tests | Manifest check | Largest text | Cycles |
|---|---:|---|---:|---:|
| 9c80c61 | 0 | Pass | 131 | 0 |
| Exercise checker failures in CI | 6 | Pass | 131 | 0 |
| Resolve the skill diagnostic path once | 6 | Pass | 131 | 0 |
| Validate metadata and links from one read | 6 | Pass | 131 | 0 |
| Keep manifest order without an unused path index | 6 | Pass | 131 | 0 |
| Use the same mismatch formatting for names and versions | 6 | Pass | 131 | 0 |

## Review against 9c80c61

The checker keeps its invocation, status codes, message order and link rules.
No package metadata, installation paths or skill instructions changed. The diff
adds no runtime dependency or wrapper. CI runs both the original package check
and the isolated failure cases.
