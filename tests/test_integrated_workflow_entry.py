"""The Integrated Workflow entry points an agent at one file, and Claude uses Forge mode."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins/rogemar-agent-toolkit/skills"


class IntegratedWorkflowEntryTests(unittest.TestCase):
    def entry_intro(self):
        path = SKILLS / "integrated-workflow/SKILL.md"
        if not path.is_file():
            self.skipTest("Integrated Workflow was not selected for this distribution")
        return path.read_text().split("\n## ", 1)[0]

    def entry_steps(self):
        return re.split(r"(?m)^\d+\. ", self.entry_intro())

    def routing_rows(self):
        rows = {}
        for line in self.entry_intro().splitlines():
            if line.startswith("| ") and not line.startswith("| Case |") and not line.startswith("| --- |"):
                parts = [cell.strip() for cell in line.strip("|").split("|")]
                if len(parts) == 2:
                    rows[parts[0]] = parts[1]
        return rows

    def test_no_plan_requires_approval_before_slice_selection(self):
        intro = self.entry_intro()
        steps = self.entry_steps()
        rows = self.routing_rows()
        before_slice, marker, _ = steps[5].partition("first incomplete slice")
        self.assertTrue(marker)
        self.assertIn("no approved plan, use `create-plan` and wait for approval", before_slice)
        # Steps 1-3 run once before the routing table, with both separate quoted readiness commands in step 1.
        self.assertLess(intro.index("\n3. "), intro.index("| Case |"))
        self.assertIn('"<skills-dir>/project-readiness/scripts/readiness.py" plan --root .', steps[1])
        self.assertIn('"<skills-dir>/project-readiness/scripts/readiness.py" map --root .', steps[1])
        # Question stop applies only to information-only requests (Case B), not feature requests (Case A).
        question_row = rows["Information-only question, research or review-only"]
        self.assertIn("information-only question, research or review-only request", question_row)
        self.assertIn("not a new feature or change request", question_row)
        self.assertIn("do steps 1-3, 6 and 7", question_row)
        # Planning row covers everyday words and unfamiliar domains (Case A and technical unfamiliar-domain requests).
        plan_row = rows["New idea or no approved plan"]
        self.assertIn("everyday words or an unfamiliar domain", plan_row)
        self.assertIn("../forge-reframe/SKILL.md", plan_row)
        self.assertIn("../create-plan/SKILL.md", plan_row)
        # Row 1 routes independent authorized tasks through their own row (Case D vs Case F).
        status_row = rows["Owner returns, asks status, or a decision blocks work"]
        self.assertIn("Route any independent authorized task through its own row", status_row)

    def test_local_only_review_precedes_slice_acceptance(self):
        steps = self.entry_steps()
        rows = self.routing_rows()
        self.assertIn("Until the slice's checks pass", steps[8])
        self.assertNotIn("slice is accepted", "".join(steps[1:11]))
        # Step 11 (existing local-before-branch check + four-case wording and read-only reviewer split).
        local, branch, _ = steps[11].partition("For branch delivery")
        self.assertTrue(branch)
        self.assertTrue(local.startswith("Before accepting a substantive slice"))
        self.assertIn("independent full review and fix valid findings", local)
        self.assertIn("reviewers stay read-only; the implementation owner applies fixes", local)
        # Assert method link, pending sentence, and four-case distinction independently in approved row, step 11, and step 12.
        pending = "Not accepted yet: independent review pending."
        approved_row = rows["Approved plan"]
        for name, block in (("approved_row", approved_row), ("step_11", local), ("step_12", steps[12])):
            with self.subTest(location=name):
                self.assertIn("../code-review-and-quality/SKILL.md", block)
                # Case 1 (no reviewer / incomplete review): pending sentence only when required review has not completed.
                self.assertIn(pending, block)
                self.assertIn("required independent review has not completed", block)
                # Case 2 (clean review): do not conflate review completion with fixing findings inside the pending trigger.
                self.assertNotIn("ran and fixed valid findings", block)
                # Case 3 (open fixes / rechecks): reported without accepting; row & step 12 point to step 11 for fix ownership.
                self.assertIn("open fixes or rechecks", block)
                self.assertRegex(block, r"without accepting|do not accept")
                if name != "step_11":
                    self.assertIn("step 11", block)
                # Case 4 (explicit owner waiver): preserved as a waiver.
                self.assertIn("explicit owner waiver as a waiver", block)

    def test_ketchup_continues_unblocked_work(self):
        intro = self.entry_intro()
        steps = self.entry_steps()
        self.assertRegex(steps[9], r"forge-ketchup.*Then continue unless a decision blocks all remaining work")
        self.assertIn("skip steps 4, 5, 8, 9, 11 and 12", intro)

    def test_stage_routing_default_entry(self):
        routing = (SKILLS / "workflow-orchestrator/references/stage-routing.md").read_text()
        self.assertIn("`integrated-workflow` is the default entry", routing)
        self.assertIn("| Small direct implementation | `integrated-workflow`", routing)

    def test_task_framing_requires_authority_and_an_unapproved_plan(self):
        framing = (SKILLS / "create-plan/references/task-framing.md").read_text()
        rule = " ".join(framing.split("forge-reframe", 1)[1].split("| Context", 1)[0].split())
        self.assertIn("Include the result in the proposed plan or reply", rule)
        self.assertIn("Edit a plan file only when writes are authorized and the plan is not approved", rule)
        self.assertNotIn("Put the result in the plan", rule)

    def test_core_entry_safeguards(self):
        for name, clauses in {
            "integrated-workflow": (
                "Do not silently start a competing plan.",
                "Do not replan or rewrite approved dependencies.",
                "The owner must explicitly invoke this workflow for execution or separately authorize delivery.",
                "do not open every file linked from this skill at the start",
                "Only when the selected capability cannot be used",
                "Define each gate once in the existing receipt using the [gate and evidence contract]",
            ),
            "workflow-orchestrator": (
                "Do not load or activate the whole catalog.",
                "Preserve decisive evidence and freshness",
                "Missing optional capabilities do not block adequate in-scope work.",
                "Do not assume a stack or tool.",
                "A name does not prove live capabilities.",
            ),
        }.items():
            path = SKILLS / name / "SKILL.md"
            if not path.is_file():
                continue  # Selected distributions may omit an entry.
            text = " ".join(path.read_text().split())
            for clause in clauses:
                with self.subTest(entry=name, clause=clause):
                    self.assertIn(clause, text)

    def test_entry_names_one_file_per_situation(self):
        """The entry names one file per situation and defines sprint strategies."""
        path = SKILLS / "integrated-workflow/SKILL.md"
        if not path.is_file():
            self.skipTest("Integrated Workflow was not selected for this distribution")
        text = path.read_text()
        self.assertIn("## Open the files the active situations need", text)
        self.assertIn("A task may have several\nactive situations.", text)
        self.assertIn(
            "Open each file those situations name. Leave a file closed\n"
            "only when its situation is absent.",
            text,
        )
        self.assertNotIn("## Open only the file this task needs", text)
        for target in (
            "references/ui-ux-implementation.md",
            "references/supporting-methods.md",
            "references/execution-loop.md",
            "references/coderabbit-review.md",
            "references/capability-fallbacks.md",
            "../workflow-orchestrator/references/route-readiness.md",
            "../workflow-orchestrator/references/dynamic-workflows.md",
        ):
            self.assertIn(target, text)
            self.assertTrue((SKILLS / "integrated-workflow" / target).is_file(), target)
        self.assertIn("plan-model-router", text)
        self.assertIn("universal-plan-model-router", text)
        self.assertIn("one vertical slice, or one task inside that slice", text)
        self.assertIn("more than one vertical slice or task", text)
        self.assertNotIn("one write-capable owner per worktree", text)
        self.assertNotIn("one writer at a time", text)
        self.assertIn("The parent selects the playbook and the skills", text)
        self.assertIn("choose another playbook", text)
        self.assertIn("No reusable app recipe exists", text)
        self.assertIn("An existing app recipe has drifted", text)
        self.assertIn("`forge-how`", text)
        self.assertIn("principles/prove-it-works.md", text)  # explicit-only skill; read the principle file
        self.assertIn("benchmark-checklist", text)
        contract = (SKILLS / "workflow-orchestrator/references/method-contract.md").read_text()
        self.assertIn("Name\n   the playbook and the skills in that brief.", contract)
        self.assertIn("does not choose another\n   playbook", contract)

    def test_verification_efficiency_reference_is_linked(self):
        """Proportional checks route through the shared verification-efficiency method."""
        path = SKILLS / "integrated-workflow/SKILL.md"
        loop_path = SKILLS / "integrated-workflow/references/execution-loop.md"
        if not (path.is_file() and loop_path.is_file()):
            self.skipTest("Integrated Workflow was not selected for this distribution")
        text = path.read_text()
        self.assertIn("Choose proportional checks", text)
        self.assertIn("verification-efficiency.md", text)
        self.assertIn("verification-efficiency.md", loop_path.read_text())
        self.assertIn("CodeRabbit", text)

    def test_findings_contract_and_template_are_packaged(self):
        skill = SKILLS / "integrated-workflow"
        if not skill.is_dir():
            self.skipTest("Integrated Workflow was not selected for this distribution")
        contract = skill / "references/findings-tracking.md"
        template = skill / "assets/findings-template.md"
        self.assertTrue(contract.is_file())
        self.assertTrue(template.is_file())
        self.assertIn("../assets/findings-template.md", contract.read_text())
        for ref in ("references/execution-loop.md", "references/durable-handoffs.md"):
            self.assertIn("findings-tracking.md", (skill / ref).read_text())

    def test_forge_mode_includes_claude(self):
        """Both mode rules cover Claude and Devin alongside the other hosts."""
        orchestrator = SKILLS / "workflow-orchestrator"
        text = (orchestrator / "SKILL.md").read_text()
        for source in (text, (orchestrator / "references/dispatch-details.md").read_text()):
            self.assertIn("Codex, Cursor, Claude, Antigravity, Devin and Universal Forge", source)
        self.assertIn("One vertical slice, or one task inside that slice", text)
        self.assertIn("more than one vertical slice or task", text)
        self.assertNotIn("serializes writers in one worktree", text)
        self.assertNotIn("one-writer limits", text)


    def test_unchosen_delivery_line_asks_before_starting(self):
        path = SKILLS / "integrated-workflow/SKILL.md"
        if not path.is_file():
            self.skipTest("Integrated Workflow was not selected for this distribution")
        rule = "more than one option chooses none"
        self.assertIn(rule, " ".join(path.read_text().split()))
        loop = (SKILLS / "integrated-workflow/references/execution-loop.md").read_text()
        self.assertIn(rule, " ".join(loop.split()))
        plan = SKILLS / "create-plan/SKILL.md"
        if plan.is_file():
            self.assertIn("Delivery to main: [LOCAL ONLY | DIRECT COMMIT AUTHORIZED | "
                          "BRANCH + PR, STOP BEFORE MERGE | BRANCH + PR + MERGE AUTHORIZED]",
                          plan.read_text())


if __name__ == "__main__":
    unittest.main()
