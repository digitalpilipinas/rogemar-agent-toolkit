"""Check the shipped Antigravity assignments without starting a provider."""
import csv
import hashlib
import json
from pathlib import Path
import re
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins/rogemar-agent-toolkit/skills"
AGY = SKILLS / "agy-forge"
MODES = ["peak", "balanced", "lean", "economy"]
PROFILES = {
    "gemini-4-neon": ("Medium", "High", "XHigh"),
    "gemini-helium": ("Low", "Medium", "High", "XHigh"),
    "gemini-4-hydrogen": ("Low", "Medium", "XHigh"),
    "gemini-4-carbon": ("High",),
}
APPROVED_TSV_SHA256 = "d6a13a91051b842646cfcb44ce2abc8febd84a15a663066e03ad76bbb9024fe5"  # owner-approved 1.5.1 table


@unittest.skipIf(not AGY.exists() and "distribution_selection" in
                 json.loads((ROOT / "catalog/skills.yaml").read_text())["package"],
                 "Antigravity Forge was not selected for this distribution")
class AntigravityForgeTests(unittest.TestCase):
    def test_role_assignments(self):
        table = (AGY / "references/role-table.md").read_text()
        self.assertNotRegex(table, r"(?i)claude|opus|sonnet")
        legend, data = table.split("```tsv\n")
        models = {}
        expected = []
        for prefix, efforts in PROFILES.items():
            family = prefix.split("-")[-1].title()
            for effort in efforts:
                label = f"{family} · {effort}"
                models[label] = f"{prefix}-{effort.lower()}"
                expected.append(f"| {label} | `{models[label]}` | `Gemini {family} ({effort})` |")
        lines = legend[legend.index("| Cell |"):].rstrip().splitlines()
        self.assertEqual(lines[:2], ["| Cell | CLI model ID | `invoke_subagent` `Model` |", "| --- | --- | --- |"])
        self.assertCountEqual(lines[2:], expected)
        tsv, _ = data.split("```", 1)
        self.assertEqual(hashlib.sha256(tsv.encode()).hexdigest(), APPROVED_TSV_SHA256)
        rows = csv.DictReader(tsv.splitlines(), delimiter="\t")
        self.assertEqual(rows.fieldnames, ["role", "group", "default", *MODES])
        inventory = (SKILLS / "universal-forge/references/roles.md").read_text()
        shared = [(role, group) for group, roles in re.findall(r"^\| ([a-z-]+) \| (.+) \|$", inventory, re.M)
                  for role in re.findall(r"`([a-z-]+)`", roles)]
        assignments = []
        carbon = set()
        for row in rows:
            role = row["role"]
            assignments.append((role, row["group"]))
            self.assertNotIn(None, row)
            self.assertEqual(row["default"], "owner's exact choice")
            for mode in MODES:
                cell = row[mode]
                with self.subTest(role=role, mode=mode):
                    if role in {"swarm-workers", "arena-runners"}:
                        self.assertEqual(cell, "Uses its real job's row")
                        continue
                    self.assertIn(cell, models)
                    if models[cell] == "gemini-4-carbon-high":
                        carbon.add((role, mode))
        self.assertCountEqual(assignments, shared)
        self.assertEqual(carbon, set())  # 1.5.1: Carbon is owner-chosen only, for Peak hardest/acceptance

    def test_helper_fallback(self):
        skill = (AGY / "SKILL.md").read_text()
        fallback = skill.partition("## Helper fallback\n")[2].split("\n## ", 1)[0]
        rule = " ".join(fallback.split())
        for phrase in ("never pass that model again this session, even for another role",
                       "session handoff", "](#transcript-check)", "omit `Model`",
                       'same as passing `Model: "inherit"`',
                       "Never use `flash`, `flash_lite` or `pro`",
                       "`model X unavailable, used default`", "both the reply and receipt",
                       "X = the requested model ID or tool label"):
            self.assertIn(phrase, rule)
        families = fallback.partition("Inherit only from ")[2].split(".", 1)[0]
        self.assertCountEqual(re.split(r", | or ", families), ["Helium", "Hydrogen", "Neon"])
        self.assertNotRegex(fallback, r"(?i)claude|opus|sonnet|carbon|orchestrator|gemini-")
        self.assertNotRegex(skill, r"Neon\s*(?:→|->)\s*Helium")

    def test_fallback_status(self):
        skill = (AGY / "SKILL.md").read_text()
        self.assertLess(len(skill.encode()), 24_000)
        self.assertNotIn("used default (inherited)", skill)
        self.assertNotIn("model verified in transcript", skill)
        before, after = skill.split("### Transcript check\n")
        status = "how-explorer · model Gemini Neon (Ultra) unavailable, used default · "
        self.assertIn(status + "Balanced · source: request · effective model unverified`", before)
        self.assertIn("~/.gemini/antigravity-cli/brain/<conversation-id>/.system_generated/logs/transcript.jsonl", after)
        self.assertIn(status + "observed gemini-4-neon-high · Balanced · source: request · model verified`", after)

    def test_claude_reserve(self):
        skill = (AGY / "SKILL.md").read_text()
        reserve = skill.partition("## Reserve\n")[2].split("\n## ", 1)[0]
        reserve = " ".join(reserve.split())
        for rule in ("Opus 5.5", "Sonnet 5.5", "only when the owner names", "main agent only",
                     "`agy --model <id>`", "No mode, override or fallback may select Claude",
                     "name the Claude model on the status line"):
            self.assertIn(rule, reserve)

    def test_antigravity_route(self):
        catalog = json.loads((ROOT / "catalog/skills.yaml").read_text())
        skill = next(item for item in catalog["vendored"] if item["name"] == "agy-forge")
        self.assertEqual(skill["targets"], ["antigravity"])
        orchestrator = SKILLS / "workflow-orchestrator"
        index = json.loads((orchestrator / "references/skill-routing.json").read_text())
        resolve = runpy.run_path(str(orchestrator / "scripts/select_methods.py"))["resolve"]
        result = resolve(index, ["agy-forge"], SKILLS, entry="agy-forge", context={"harness": "antigravity"})
        self.assertEqual(result["methods"][0].get("route"), "source", result)
        self.assertEqual(result["methods"][0]["issues"], [])

    def test_sprint_alias(self):
        skill = (AGY / "SKILL.md").read_text()
        aliases = dict(re.findall(r"Normalize `(\w+)` to `(\w+)`", skill))
        self.assertEqual(aliases["sprint"], "economy")
