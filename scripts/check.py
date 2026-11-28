#!/usr/bin/env python3
"""Check that the Claude Code, Codex and Cursor manifests agree with each other and with the skills."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGINS = [".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".cursor-plugin/plugin.json"]
MARKETPLACES = [".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json", ".cursor-plugin/marketplace.json"]
errors = []


def load(rel):
    try:
        return json.loads((ROOT / rel).read_text())
    except (OSError, ValueError) as exc:
        errors.append(f"{rel}: {exc}")
        return {}


plugins = {rel: load(rel) for rel in PLUGINS}
names = {p.get("name") for p in plugins.values()}
versions = {p.get("version") for p in plugins.values()}
if len(names) != 1:
    errors.append(f"plugin names differ: {sorted(map(str, names))}")
if len(versions) != 1:
    errors.append(f"plugin versions differ: {sorted(map(str, versions))}")
name = next(iter(names))

for rel in MARKETPLACES:
    entries = [e.get("name") for e in load(rel).get("plugins", [])]
    if name not in entries:
        errors.append(f"{rel}: no plugin entry named {name!r}")

skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
if not skills:
    errors.append("skills/: no SKILL.md found")
for skill in skills:
    match = re.match(r"---\n(.*?)\n---\n", skill.read_text(), re.S)
    front = dict(re.findall(r"^(\w[\w-]*):\s*(.*)$", match.group(1), re.M)) if match else {}
    if front.get("name") != skill.parent.name:
        errors.append(f"{skill.relative_to(ROOT)}: frontmatter name must equal folder name {skill.parent.name!r}")
    if not front.get("description"):
        errors.append(f"{skill.relative_to(ROOT)}: description is missing")
    for link in re.findall(r"\]\(([^)#:]+)\)", skill.read_text()):
        if not (skill.parent / link).exists():
            errors.append(f"{skill.relative_to(ROOT)}: broken link {link}")

print("\n".join(errors) or f"ok: {name} {next(iter(versions))}, {len(skills)} skill(s)")
sys.exit(1 if errors else 0)
