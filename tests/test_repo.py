# SPDX-License-Identifier: MIT
"""Checks the text of the plugin: manifests, front matter, links and prices."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
DOCS = [ROOT / "README.md", *sorted((ROOT / "skills").rglob("*.md"))]


def rows(text):
    """Table rows that carry a dollar figure, as {label: figure}."""
    return dict(re.findall(r"^\| ([^|]+?) \| ((?:from )?\$[^|]+?) \|$", text, re.M))


class Repo(unittest.TestCase):
    def test_versions_and_names_agree(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text("utf-8"))
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text("utf-8"))
        self.assertEqual(market["plugins"][0]["name"], plugin["name"])
        self.assertIn(f"version: {plugin['version']}\n", (ROOT / "CITATION.cff").read_text("utf-8"))
        self.assertIn(f"## {plugin['version']} ", (ROOT / "CHANGELOG.md").read_text("utf-8"))
        self.assertIn(f"{plugin['name']}@{market['name']}", (ROOT / "README.md").read_text("utf-8"))

    def test_front_matter(self):
        self.assertEqual(len(SKILLS), 7)
        for f in SKILLS:
            head = re.match(r"---\nname: ([a-z-]+)\ndescription: (.+)\n(?:allowed-tools: .+\n)?---\n", f.read_text("utf-8"))
            self.assertTrue(head, f)
            self.assertEqual(head[1], f.parent.name)
            self.assertLessEqual(len(head[2]), 1024, f)
            self.assertNotIn(": ", head[2], f"{f}: a colon breaks unquoted YAML")

    def test_local_links_exist(self):
        for f in DOCS:
            for link in re.findall(r"\]\((?!https?://|#)([^)#]+)", f.read_text("utf-8")):
                self.assertTrue((f.parent / link).exists(), f"{f}: {link}")

    def test_every_skill_is_in_the_readme(self):
        text = (ROOT / "README.md").read_text("utf-8")
        for f in SKILLS:
            self.assertIn(f"`{f.parent.name}`", text)

    def test_readme_prices_match_the_table(self):
        table = rows((ROOT / "skills/door-quote/references/la-labor-ranges.md").read_text("utf-8"))
        names = {"Sliding door rollers, one panel": "Rollers, one panel",
                 "Interior pre-hung door": "Interior pre-hung unit"}
        text = (ROOT / "README.md").read_text("utf-8")
        found = rows(text)
        self.assertEqual(len(found), 6)
        for label, price in found.items():
            self.assertEqual(price, table[names.get(label, label)], label)
        self.assertIn(f"has {len(table)} rows", text)


if __name__ == "__main__":
    unittest.main()
