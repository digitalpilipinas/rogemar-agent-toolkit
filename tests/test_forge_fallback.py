"""Every Forge must reach the same helper fallback instructions."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins/rogemar-agent-toolkit/skills"
STATUS = "workflow-orchestrator/references/forge-mode-status.md"


@unittest.skipIf("distribution_selection" in json.loads((ROOT / "catalog/skills.yaml").read_text())["package"],
                 "Cross-harness links are checked in the canonical checkout")
class HelperFallbackTests(unittest.TestCase):
    def test_shared_rule(self):
        section = (SKILLS / STATUS).read_text().partition("## Helper fallback\n")[2].split("\n## ", 1)[0]
        rule = " ".join(section.split())
        for phrase in ("unavailable or refused", "never pass that model again this session",
                       "omit the model override", "reply and receipt", "model X unavailable, used default",
                       "Never claim the requested model ran", "explicit owner limits",
                       "keep ordinary work with the main agent", "unmet independence requirement"):
            self.assertIn(phrase, rule)
        runtime = (SKILLS / "workflow-orchestrator/references/forge-runtime.md").read_text()
        self.assertIn("](forge-mode-status.md#helper-fallback)", runtime)

    def check_fallback(self, *paths):
        for path in paths:
            with self.subTest(path=path):
                prefix = "../" * (len(Path(path).parts) - 1)
                self.assertIn(f"]({prefix}{STATUS}#helper-fallback)", (SKILLS / path).read_text())

    def test_codex(self):
        self.check_fallback("codex-forge/SKILL.md", "plan-model-router/references/dispatch-contract.md")
        contract = (SKILLS / "plan-model-router/references/dispatch-contract.md").read_text()
        rule = contract.partition("\n6. ")[2].split("\n7. ", 1)[0]
        self.assertIn('model: "inherit-parent"', rule)
        self.assertIn("both `model` and `reasoning_effort`", rule)

    def test_cursor(self):
        self.check_fallback("cursor-forge/SKILL.md", "cursor-forge-setup/SKILL.md")

    def test_claude(self):
        self.check_fallback("claude-forge/SKILL.md", "claude-forge-setup/SKILL.md",
                            "claude-forge/references/claude-runtime.md")

    def test_devin(self):
        self.check_fallback("devin-forge/SKILL.md")
        self.assertIn("Omit `devin_mode`", (SKILLS / "devin-forge/SKILL.md").read_text())

    def test_universal(self):
        self.check_fallback("universal-forge/SKILL.md", "universal-plan-model-router/SKILL.md")

    def test_antigravity(self):
        skill = (SKILLS / "agy-forge/SKILL.md").read_text()
        self.assertIn(f"](../{STATUS})", skill)
        self.assertIn("omit `Model`", skill)
