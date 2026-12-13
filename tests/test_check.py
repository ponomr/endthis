"""Exercise the packaged checker against an isolated plugin tree."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class CheckTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        source = Path(__file__).resolve().parents[1]
        for directory in (".agents", ".claude-plugin", ".codex-plugin", ".cursor-plugin", "skills"):
            shutil.copytree(source / directory, self.root / directory)
        self.script = self.root / "scripts/check.py"
        self.script.parent.mkdir()
        shutil.copyfile(source / "scripts/check.py", self.script)
        self.skill = self.root / "skills/endthis/SKILL.md"
        self.plugin = self.root / ".codex-plugin/plugin.json"

    def check(self, status, output):
        result = subprocess.run([sys.executable, self.script], capture_output=True, text=True)
        self.assertEqual((result.returncode, result.stdout, result.stderr), (status, output + "\n", ""))

    def test_packaged_skill(self):
        version = json.loads(self.plugin.read_text())["version"]
        self.check(0, f"ok: endthis {version}, 1 skill(s)")

    def test_marketplace_entry_missing(self):
        (self.root / ".agents/plugins/marketplace.json").write_text("{}")
        self.check(1, ".agents/plugins/marketplace.json: no plugin entry named 'endthis'")

    def test_frontmatter_errors_precede_link_errors(self):
        self.skill.write_text("---\nname: other\n---\n[missing](bad.md)")
        self.check(1, "skills/endthis/SKILL.md: frontmatter name must equal folder name 'endthis'\n"
                      "skills/endthis/SKILL.md: description is missing\n"
                      "skills/endthis/SKILL.md: broken link bad.md")

    def test_relative_links_are_resolved_from_the_skill(self):
        self.skill.write_text("---\nname: endthis\ndescription: Sample\n---\n"
                              "[doc](references/harnesses.md) [web](https://example.org) "
                              "[anchor](#local) [bad](lost.md)")
        self.check(1, "skills/endthis/SKILL.md: broken link lost.md")

    def test_each_plugin_participates_in_version_check(self):
        for path in self.root.glob(".*-plugin/plugin.json"):
            with self.subTest(plugin=path.parent.name):
                original = path.read_text()
                data = json.loads(original)
                version = data.pop("version")
                path.write_text(json.dumps(data))
                self.check(1, f"plugin versions differ: {sorted([version, 'None'])}")
                path.write_text(original)

    def test_name_and_version_errors_keep_their_order(self):
        version = json.loads(self.plugin.read_text())["version"]
        for path in self.root.rglob("marketplace.json"):
            path.write_text('{"plugins":[{"name":"endthis"},{"name":"other"}]}')
        self.plugin.write_text('{"name":"other"}')
        self.check(1, "plugin names differ: ['endthis', 'other']\n"
                      f"plugin versions differ: {sorted([version, 'None'])}")
