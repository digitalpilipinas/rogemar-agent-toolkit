"""Owner updates and feature framing are shared, conditional Forge methods."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins/rogemar-agent-toolkit/skills"


@unittest.skipUnless((SKILLS / "codex-forge").is_dir(), "Requires the Forge source inventory")
class ForgeOwnerMethodsTests(unittest.TestCase):
    def test_owner_update_and_plan_boundaries(self):
        reframe = " ".join((SKILLS / "forge-reframe/SKILL.md").read_text().split())
        self.assertIn("only when plan writes are authorized and the plan is not already approved", reframe)
        self.assertIn("Otherwise keep the pass read-only", reframe)
        ketchup = " ".join((SKILLS / "forge-ketchup/SKILL.md").read_text().split())
        self.assertIn("Leave out hashes, file paths, commands, build numbers and test counts unless", ketchup)
        self.assertIn("Never invent labels", ketchup)
        self.assertIn("Skip work that changed nothing for the owner. Keep decision details out of the summary", ketchup)

    def test_conditional_routes_and_entry_links(self):
        routes = json.loads((SKILLS / "workflow-orchestrator/references/skill-routing.json").read_text())
        workflow = (SKILLS / "integrated-workflow/SKILL.md").read_text()
        steps = workflow.split("## Open the files", 1)[0]
        self.assertIn("12. Verify delivery up to the authorized limit. Return to step 5", steps)
        orchestrator = (SKILLS / "workflow-orchestrator/SKILL.md").read_text()
        self.assertRegex(orchestrator, r"(?m)^1\. .*read-only .*project-readiness")
        self.assertIn("| Devin | `devin-forge` |", orchestrator)
        section = workflow.split("## Open the files the active situations need", 1)[1]
        table = section.split("| Situation | Open |", 1)[1].split("\n\n", 1)[0]
        for name, reference in [
            ("forge-ketchup", "workflow-orchestrator/references/task-handoff-discovery.md"),
            ("forge-reframe", "create-plan/references/task-framing.md"),
        ]:
            with self.subTest(name=name):
                route = routes["skills"][name]
                self.assertEqual(route["activation"], "conditional")
                self.assertEqual(route["source"], f"{name}/SKILL.md")
                self.assertFalse(route["targets"])
                self.assertIn(f"](../{name}/SKILL.md)", table)
                self.assertIn(f"](../{name}/SKILL.md)", steps)
                self.assertIn(f"](../{name}/SKILL.md) if installed", orchestrator)
                self.assertIn(f"](../../{name}/SKILL.md)", (SKILLS / reference).read_text())
                skill = SKILLS / name
                metadata = (skill / "agents/openai.yaml").read_text()
                self.assertIn("allow_implicit_invocation: true", metadata)
                self.assertIn(route["trigger"], (skill / "SKILL.md").read_text())
                self.assertEqual((skill / "LICENSE.txt").read_bytes(), (SKILLS / "codex-forge/LICENSE.txt").read_bytes())
        self.assertNotIn("forge-ketchup-video", routes["skills"])
