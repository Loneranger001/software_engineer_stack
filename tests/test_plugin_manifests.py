"""The GitHub Copilot plugin: manifest, marketplace, and reviewer agents."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "plugin.json"                                   # Agent Plugins 1.0
MARKETPLACE = ROOT / ".github" / "plugin" / "marketplace.json"
AGENTS = ROOT / "com.github.copilot" / "agents"
AGENT_PLUGINS_FIELDS = {"$schema", "name", "version", "description", "author", "homepage",
                        "repository", "license", "keywords", "extensions"}
REVIEWERS = {"code-reviewer", "doc-fact-checker", "scope-auditor"}


def load(p):
    return json.loads(p.read_text())


class CopilotPluginTest(unittest.TestCase):
    def test_manifest_is_agent_plugins_1_0(self):
        m = load(MANIFEST)
        self.assertEqual(m["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
        self.assertLessEqual(set(m), AGENT_PLUGINS_FIELDS)
        self.assertRegex(m["name"], r"^[a-z0-9](?:[a-z0-9.-]{0,62}[a-z0-9])?$")
        self.assertNotIn("--", m["name"])
        self.assertLessEqual(len(m["description"]), 1024)
        self.assertRegex(m["version"], r"^\d+\.\d+\.\d+$")

    def test_marketplace_lists_the_repository_root(self):
        mkt = load(MARKETPLACE)
        self.assertEqual({"name", "owner", "plugins"} - set(mkt), set())
        entry = next(p for p in mkt["plugins"] if p["name"] == load(MANIFEST)["name"])
        self.assertEqual(entry["source"], "./")

    def test_reviewers_are_copilot_agents(self):
        files = {p.name[:-len(".agent.md")]: p for p in AGENTS.glob("*.agent.md")}
        self.assertEqual(set(files), REVIEWERS)
        for name, path in files.items():
            self.assertFalse(path.is_symlink(), f"{path} must be a real file")
            text = path.read_text()
            self.assertRegex(text, rf"\A---\nname: {name}\ndescription: .+\n")
            # Copilot's own tool aliases (not Claude-style names): read-only, no edit tool
            tools = re.findall(r"'([^']+)'", re.search(r"^tools: \[(.*)\]$", text, re.M).group(1))
            self.assertEqual(set(tools), {"read", "search", "execute"}, path)
            self.assertLessEqual(len(frontmatter(path)["description"]), 1024, path)

    def test_skills_have_valid_frontmatter(self):
        # Copilot keys a skill by `name` (it must match the folder) and loads it when a
        # request matches `description`, which sits in every session's context.
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertTrue(skills)
        for path in skills:
            fm = frontmatter(path)
            self.assertEqual(fm.get("name"), path.parent.name, path)
            self.assertRegex(fm["name"], r"^[a-z0-9-]{1,64}$")
            self.assertTrue(0 < len(fm.get("description", "")) <= 1024, path)
            for flag in ("disable-model-invocation", "user-invocable"):
                self.assertIn(fm.get(flag, "false"), ("true", "false"), path)

    def test_understand_is_slash_command_only(self):
        # It creates a task workspace; a passing "what does X do" must not load it.
        fm = frontmatter(ROOT / "skills" / "understand" / "SKILL.md")
        self.assertEqual(fm.get("disable-model-invocation"), "true")


def frontmatter(path):
    m = re.match(r"\A---\n(.*?)\n---\n", path.read_text(), re.S)
    assert m, f"{path}: no frontmatter"
    return dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)


if __name__ == "__main__":
    unittest.main()
