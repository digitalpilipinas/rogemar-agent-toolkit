from __future__ import annotations

import importlib.util
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "toolkit", REPOSITORY_ROOT / "scripts" / "toolkit.py"
)
assert SPEC and SPEC.loader
toolkit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(toolkit)


CATALOG = json.loads((REPOSITORY_ROOT / "catalog/skills.yaml").read_text())
SKILL_COUNT = len(CATALOG["vendored"])
SELECTED_DISTRIBUTION = "distribution_selection" in CATALOG["package"]


class ToolkitTests(unittest.TestCase):
    def run_cli(self, *arguments: str) -> tuple[int, str, str]:
        stdout = StringIO()
        stderr = StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            options = ["--trust-unversioned-source"] if arguments[0] == "package" and SELECTED_DISTRIBUTION else []
            result = toolkit.main(list(arguments) + options)
        return result, stdout.getvalue(), stderr.getvalue()

    def test_no_retired_goal_integration(self) -> None:
        retired = re.compile(rb"goal[ _-]?(?:buddy|prep|scout|judge|worker)", re.I)
        for root, dirs, files in os.walk(REPOSITORY_ROOT):
            folder = Path(root).relative_to(REPOSITORY_ROOT)
            dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", "node_modules", "dist", ".toolkit-test"}
                       and folder / d != Path("docs/evidence")]
            for name in files:
                path = folder / name
                source = REPOSITORY_ROOT / path
                if path != Path("CHANGELOG.md") and not source.is_symlink():
                    self.assertIsNone(retired.search(source.read_bytes()), str(path))

    def test_verify_clean_bundle(self) -> None:
        result, output, errors = self.run_cli("verify")
        self.assertEqual(result, 0, errors)
        self.assertIn(f"{SKILL_COUNT} vendored skills", output)

    def test_verify_skill_byte_limit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp, patch.object(toolkit, "SKILLS_ROOT", Path(tmp)), \
                patch.object(toolkit, "structural_errors", return_value=[]):
            for name in ("integrated-workflow", "workflow-orchestrator", "create-plan",
                         "project-readiness", "new-forge", "forge-helper"):
                entry = Path(tmp) / name / "SKILL.md"
                entry.parent.mkdir()
                entry.write_bytes("é".encode() * 12_000)
            status, _, errors = self.run_cli("verify")
            self.assertEqual((status, errors), (0, ""))
            (Path(tmp) / "forge-helper/SKILL.md").write_bytes(b"x" * 24_001)
            status, _, errors = self.run_cli("verify")
            self.assertEqual(status, 0)
            self.assertIn("WARNING: forge-helper/SKILL.md is 24001 bytes", errors)
            for entry in Path(tmp).glob("*/SKILL.md"):
                entry.write_bytes(("é" * 12_000 + "x").encode())
            status, _, errors = self.run_cli("verify")
            self.assertEqual(status, 1)
            self.assertEqual(errors.count("ERROR:"), 5)
            self.assertIn("WARNING: forge-helper/SKILL.md is 24001 bytes", errors)

    def test_readme_inventory_is_current(self) -> None:
        result = subprocess.run(
            [sys.executable, str(REPOSITORY_ROOT / "scripts" / "inventory_readme.py"), "--check"],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("inventory is current", result.stdout)

    def test_runtime_inventory_and_navigation_are_documented(self) -> None:
        catalog = json.loads(
            (REPOSITORY_ROOT / "catalog" / "skills.yaml").read_text(encoding="utf-8")
        )
        groups = {entry["name"]: entry for entry in catalog["external_skill_groups"]}
        for name in (
            "cursor-builtins",
            "cursor-team-kit",
            "antigravity-builtins",
            "grok-bundled",
            "junie-native",
            "command-code-runtime",
            "codex-router-skills",
        ):
            self.assertIn(name, groups)
        self.assertEqual(groups["pstack"]["status"].split(";", 1)[0], "pinned-source")
        self.assertEqual(set(groups["pstack"]["members"]), set(catalog["dependencies"]["pstack"]["auto_install"]["skills"]))
        runtimes = {entry["id"] for entry in catalog["runtime_integrations"]}
        self.assertTrue(
            {"cursor", "antigravity-gemini", "grok-build", "junie", "command-code", "codex-router"}.issubset(runtimes)
        )
        readme = (REPOSITORY_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("## Table of contents", readme)
        self.assertIn("```mermaid", readme)
        self.assertIn("### Harness and provider runtimes", readme)
        self.assertNotRegex(readme, r"(?:~\/|/Users/|/home/|EVERSO|Choice & Cosmos)")

    def test_project_install_records_managed_state(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            result, output, errors = self.run_cli(
                "install", "--target", "project", "--project-root", str(project)
            )
            self.assertEqual(result, 0, errors)
            self.assertIn("Installed 14 managed skills", output)
            state_path = project / ".agents" / "rogemar-agent-toolkit.lock.json"
            state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual(len(state["skills"]), 14)
            self.assertTrue(
                (project / ".agents" / "skills" / "create-plan" / "SKILL.md").is_file()
            )

    def test_unmanaged_collision_is_not_overwritten(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            collision = project / ".agents" / "skills" / "create-plan"
            collision.mkdir(parents=True)
            marker = collision / "SKILL.md"
            marker.write_text("unmanaged\n", encoding="utf-8")
            result, _output, errors = self.run_cli(
                "install", "--target", "project", "--project-root", str(project)
            )
            self.assertEqual(result, 1)
            self.assertIn("refusing to overwrite unmanaged", errors)
            self.assertEqual(marker.read_text(encoding="utf-8"), "unmanaged\n")

    def test_convert_full_install_to_external_only_is_recoverable(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            target = ("--target", "project", "--project-root", str(project))
            self.assertEqual(self.run_cli("install", *target)[0], 0)
            skill = project / ".agents" / "skills" / "create-plan" / "SKILL.md"
            state_path = project / ".agents" / "rogemar-agent-toolkit.lock.json"
            self.assertTrue(skill.is_file())
            skill.write_text(skill.read_text(encoding="utf-8") + "\nlocal edit\n", encoding="utf-8")
            result, _output, errors = self.run_cli("upgrade", *target, "--convert-external-only")
            self.assertEqual(result, 1)
            self.assertIn("local edits", errors)
            result, output, errors = self.run_cli("upgrade", *target, "--convert-external-only", "--backup-conflicts")
            self.assertEqual(result, 0, errors)
            self.assertIn("removed", output)
            self.assertFalse(skill.exists())
            state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertTrue(state["external_only"])
            self.assertEqual(state["skills"], {})
            result, _output, errors = self.run_cli("upgrade", *target, "--convert-external-only")
            self.assertEqual(result, 1)
            self.assertIn("needs an existing full managed installation", errors)
            self.assertEqual(self.run_cli("rollback", *target)[0], 0)
            self.assertTrue(skill.is_file())

    def test_update_backup_and_rollback_are_recoverable(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            install_args = (
                "install", "--target", "project", "--project-root", str(project)
            )
            self.assertEqual(self.run_cli(*install_args)[0], 0)
            installed = (
                project / ".agents" / "skills" / "create-plan" / "SKILL.md"
            )
            original = installed.read_text(encoding="utf-8")
            local_change = original + "\nlocal recovery marker\n"
            installed.write_text(local_change, encoding="utf-8")

            upgrade_args = (
                "upgrade", "--target", "project", "--project-root", str(project)
            )
            result, _output, errors = self.run_cli(*upgrade_args)
            self.assertEqual(result, 1)
            self.assertIn("local edits", errors)
            result, _output, errors = self.run_cli(*upgrade_args, "--backup-conflicts")
            self.assertEqual(result, 0, errors)
            self.assertEqual(installed.read_text(encoding="utf-8"), original)

            result, output, errors = self.run_cli(
                "rollback", "--target", "project", "--project-root", str(project)
            )
            self.assertEqual(result, 0, errors)
            self.assertIn("Restored the prior managed state", output)
            self.assertEqual(installed.read_text(encoding="utf-8"), local_change)

    def test_upgrade_requires_managed_installation(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            result, _output, errors = self.run_cli(
                "upgrade", "--target", "project", "--project-root", temporary
            )
            self.assertEqual(result, 1)
            self.assertIn("use install first", errors)

    def test_package_builds_both_archives(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            result, output, errors = self.run_cli("package", "--output", temporary)
            self.assertEqual(result, 0, errors)
            archives = sorted(Path(temporary).glob("*.zip"))
            self.assertEqual(len(archives), 2)
            checksums = (Path(temporary) / "SHA256SUMS").read_text(encoding="utf-8")
            self.assertIn(archives[0].name, checksums)
            self.assertIn(archives[1].name, checksums)
            expected = {}
            for line in checksums.splitlines():
                digest, filename = line.split("  ", 1)
                expected[filename] = digest
            for archive in archives:
                digest = hashlib.sha256(archive.read_bytes()).hexdigest()
                self.assertEqual(expected.get(archive.name), digest)
            self.assertIn("agent-plugin", output)
            self.assertIn("codex-marketplace", output)
            portable = next(path for path in archives if "agent-plugin" in path.name)
            with zipfile.ZipFile(portable) as archive:
                names = archive.namelist()
            self.assertIn("rogemar-agent-toolkit/plugin.json", names)
            self.assertIn(
                "rogemar-agent-toolkit/skills/create-plan/SKILL.md", names
            )


if __name__ == "__main__":
    unittest.main()
