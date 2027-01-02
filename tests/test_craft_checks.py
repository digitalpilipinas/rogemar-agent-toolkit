"""Matching craft checks are routed, read in full and recorded; plans show the start prompt."""
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins/rogemar-agent-toolkit/skills"
sys.path[:0] = [str(ROOT / "scripts"), str(SKILLS / "workflow-orchestrator/scripts")]
CHECKS = {
    "visual-qa": ("stress-data", "layout-stability"),
    "interaction-polish": ("mobile-web",),
    "motion-animation-engineer": ("gestures", "choreography"),
}


def read(name):
    owner = name.split("/", 1)[0]
    package = json.loads((ROOT / "catalog/skills.yaml").read_text())["package"]
    if package.get("distribution_selection") and not (SKILLS / owner).is_dir():
        raise unittest.SkipTest(owner + " was not selected for this distribution")
    return (SKILLS / name).read_text()  # a missing file in an installed skill must fail


class CraftCheckTests(unittest.TestCase):
    def test_workflow_requires_each_check(self):
        text = read("integrated-workflow/references/ui-ux-implementation.md")
        section = text.split("### Required craft checks", 1)[1].split("\n## ", 1)[0]
        for clause in ("reads the file in full", "without waiting for the owner", "worker's brief",
                       "unfinished work, not a pass"):
            self.assertIn(clause, " ".join(section.split()))
        for owner, names in CHECKS.items():
            for name in names:
                self.assertRegex(section, rf"\| {owner} \| `{owner}/references/{name}\.md` \|")
        self.assertIn("#required-craft-checks", read("integrated-workflow/SKILL.md"))

    def test_owner_links_and_index_routes_resolve(self):
        import select_methods
        routing = json.loads(read("workflow-orchestrator/references/skill-routing.json"))
        index = routing["skills"]
        for owner, names in CHECKS.items():
            skill = read(owner + "/SKILL.md")
            for name in names:
                with self.subTest(check=name):
                    self.assertIn(f"](references/{name}.md)", skill)
                    self.assertIn("in full", skill)
                    self.assertEqual(index[f"{owner}/{name}"]["activation"], "conditional")
                    result = select_methods.resolve(routing, [f"{owner}/{name}"], SKILLS)
                    self.assertEqual([m["issues"] for m in result["methods"]], [[]])
                    body = read(f"{owner}/references/{name}.md")
                    self.assertIn("to the end", " ".join(body.split()))
                    self.assertIn("Emil Kowalski", body)
                    self.assertEqual(index[f"{owner}/{name}"]["source"], f"{owner}/references/{name}.md")
            self.assertTrue((SKILLS / owner / "references/LICENSE.emilkowalski.txt").is_file())

    def test_start_prompt_is_shown_before_approval(self):
        section = read("create-plan/SKILL.md").split("## End with the start prompt", 1)[1].split("\n## ", 1)[0]
        flat = " ".join(section.split())
        self.assertIn("before you ask for approval", flat)
        self.assertIn("file's last section", flat)
        self.assertNotIn("Once the owner approves a plan, give", flat)
        for name in ("concise", "programme"):
            template = read(f"create-plan/references/{name}-plan-template.md")
            block = template.split("```markdown\n", 1)[1].split("\n```", 1)[0]
            self.assertIn("Start prompt", "\n".join(block.rstrip().splitlines()[-3:]))
        self.assertIn("[LOCAL ONLY | DIRECT COMMIT AUTHORIZED | BRANCH + PR, STOP BEFORE MERGE "
                      "| BRANCH + PR + MERGE AUTHORIZED]", section)
        row = re.search(r"\| New idea or no approved plan \|.*", read("integrated-workflow/SKILL.md")).group()
        self.assertLess(row.index("start prompt"), row.index("Do you approve this plan?"))

    def test_upstream_is_watched_for_new_and_changed_skills(self):
        import upstream_compare
        source = upstream_compare.sources(ROOT)["emilkowalski/skills"]
        self.assertEqual(source["paths"], ["skills"])


if __name__ == "__main__":
    unittest.main()
