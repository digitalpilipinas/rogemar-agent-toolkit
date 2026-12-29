#!/usr/bin/env python3
"""Verify, install, diagnose, roll back, and package Rogemar Agent Toolkit."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_ROOT = ROOT / "plugins" / "rogemar-agent-toolkit"
SKILLS_ROOT = PLUGIN_ROOT / "skills"
CATALOG_PATH = ROOT / "catalog" / "skills.yaml"
LOCK_PATH = ROOT / "catalog" / "skills.lock.json"
CODEX_MANIFEST = PLUGIN_ROOT / ".codex-plugin" / "plugin.json"
PORTABLE_MANIFEST = PLUGIN_ROOT / "plugin.json"
DEVIN_MANIFEST = PLUGIN_ROOT / ".devin-plugin" / "plugin.json"
CURSOR_MANIFEST = PLUGIN_ROOT / ".cursor-plugin" / "plugin.json"
CURSOR_MARKETPLACE = ROOT / ".cursor-plugin" / "marketplace.json"
CLAUDE_MANIFEST = PLUGIN_ROOT / ".claude-plugin" / "plugin.json"
FACTORY_MANIFEST = PLUGIN_ROOT / ".factory-plugin" / "plugin.json"
GEMINI_MANIFEST = PLUGIN_ROOT / "gemini-extension.json"
CLAUDE_MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
FACTORY_MARKETPLACE = ROOT / ".factory-plugin" / "marketplace.json"
MARKETPLACE_MANIFEST = ROOT / ".agents" / "plugins" / "marketplace.json"
README_PATH = ROOT / "README.md"
PACKAGE_NAME = "rogemar-agent-toolkit"
IGNORED_PARTS = {"__pycache__", ".DS_Store", "node_modules"}
IGNORED_SUFFIXES = {".pyc", ".pyo"}
SECRET_FILENAMES = {".env", "id_rsa", "id_ed25519"}
SECRET_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}
MACHINE_PATH_PATTERNS = (
    re.compile(r"/Users/[A-Za-z0-9._-]+/"),
    re.compile(r"/home/[A-Za-z0-9._-]+/"),
    re.compile(r"[A-Za-z]:\\\\Users\\\\[^\\\\\s]+\\\\"),
)
SECRET_CONTENT_PATTERNS = (
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bghp_[A-Za-z0-9]{30,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{40,}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{32,}\b"),
)


class ToolkitError(RuntimeError):
    """Expected, user-facing toolkit failure."""


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def load_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ToolkitError(f"missing required file: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ToolkitError(f"invalid JSON-compatible data in {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ToolkitError(f"expected a JSON object in {path}")
    return value


def write_json_atomic(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    temporary.write_text(
        json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    os.replace(temporary, path)


def package_version() -> str:
    version = load_json(PORTABLE_MANIFEST).get("version")
    if not isinstance(version, str) or not version:
        raise ToolkitError("portable plugin manifest has no valid version")
    return version


def should_ignore(path: Path) -> bool:
    return any(part in IGNORED_PARTS for part in path.parts) or path.suffix in IGNORED_SUFFIXES


def skill_files(skill_dir: Path, eligible_paths: set[str] | None = None) -> list[Path]:
    files: list[Path] = []
    for path in skill_dir.rglob("*"):
        relative = path.relative_to(skill_dir)
        if should_ignore(relative):
            continue
        if eligible_paths is not None and path.relative_to(ROOT).as_posix() not in eligible_paths:
            continue
        if path.is_symlink():
            raise ToolkitError(f"symlink is not portable: {path}")
        if path.is_file():
            files.append(path)
    return sorted(files, key=lambda item: item.relative_to(skill_dir).as_posix())


def tree_digest(skill_dir: Path, *, legacy: bool = False, eligible_paths: set[str] | None = None) -> tuple[str, int]:
    digest = hashlib.sha256()
    files = skill_files(skill_dir, eligible_paths)
    for path in files:
        relative = path.relative_to(skill_dir).as_posix().encode("utf-8")
        digest.update(relative)
        digest.update(b"\0")
        if not legacy:
            digest.update(b"x\0" if path.stat().st_mode & 0o111 else b"-\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest(), len(files)


def vendored_catalog() -> list[dict[str, Any]]:
    catalog = load_json(CATALOG_PATH)
    entries = catalog.get("vendored")
    if not isinstance(entries, list) or not all(isinstance(item, dict) for item in entries):
        raise ToolkitError("catalog vendored field must be an array of objects")
    return entries


def vendored_names() -> list[str]:
    names: list[str] = []
    for entry in vendored_catalog():
        name = entry.get("name")
        if not isinstance(name, str) or not name:
            raise ToolkitError("each vendored catalog entry requires a name")
        names.append(name)
    return names


def safe_name(value: Any) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value):
        raise ToolkitError(f"invalid skill or pack name: {value!r}")
    return value


def resolve_selection(harness: str, profile: str, packs: list[str]) -> dict[str, Any]:
    """Resolve only declared hard requirements. Optional routing never expands a pack."""
    catalog = load_json(CATALOG_PATH)
    if harness not in catalog["harnesses"]:
        raise ToolkitError(f"unknown harness: {harness}")
    profiles = catalog["profiles"]
    if profile not in profiles:
        raise ToolkitError(f"unknown profile: {profile}")
    selected_packs = sorted(set(profiles[profile] + packs))
    unknown = set(selected_packs) - set(catalog["packs"])
    if unknown:
        raise ToolkitError("unknown packs: " + ", ".join(sorted(unknown)))
    entries = {entry["name"]: entry for entry in catalog["vendored"]}
    defaults = catalog["vendored_defaults"]["targets"]
    selected: set[str] = set()
    external: set[str] = set()
    skipped: set[str] = set()
    visiting: set[str] = set()

    def add(name: str, required_by: str | None = None) -> None:
        safe_name(name)
        if name not in entries:
            raise ToolkitError(f"unknown skill requirement: {name}")
        if harness not in entries[name].get("targets", defaults):
            if required_by:
                raise ToolkitError(f"{required_by} requires {name}, incompatible with {harness}")
            skipped.add(name)
            return
        if name in visiting:
            raise ToolkitError(f"cyclic skill requirement at {name}")
        if name in selected:
            return
        visiting.add(name)
        for requirement in entries[name].get("requires", []):
            add(requirement, name)
        visiting.remove(name)
        selected.add(name)

    for pack_name in selected_packs:
        pack = catalog["packs"][pack_name]
        for name in pack["skills"]:
            add(name)
        for dependency in pack.get("external", []):
            if harness in catalog["dependencies"][dependency]["targets"]:
                external.add(dependency)
    return {"harness": harness, "profile": profile, "packs": selected_packs,
            "skills": sorted(selected), "external": sorted(external),
            "incompatible_skills_skipped": sorted(skipped)}


def parse_frontmatter(skill_path: Path) -> tuple[str | None, bool]:
    text = skill_path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None, False
    end = text.find("\n---", 4)
    if end < 0:
        return None, False
    frontmatter = text[4:end]
    match = re.search(r"(?m)^name:\s*['\"]?([^'\"\n]+?)['\"]?\s*$", frontmatter)
    has_description = re.search(r"(?m)^description:\s*.+$", frontmatter) is not None
    return (match.group(1).strip() if match else None), has_description


def build_lock(eligible_paths: set[str] | None = None) -> dict[str, Any]:
    catalog = load_json(CATALOG_PATH)
    skills: dict[str, Any] = {}
    for name in sorted(vendored_names()):
        digest, file_count = tree_digest(SKILLS_ROOT / name, eligible_paths=eligible_paths)
        skills[name] = {"sha256": digest, "file_count": file_count}
    return {
        "schema_version": 2,
        "package": PACKAGE_NAME,
        "version": package_version(),
        "hash_format": "sha256:path-nul-executable-nul-content-nul",
        "skills": skills,
        "selection": {key: catalog[key] for key in
                      ("harnesses", "profiles", "packs", "dependencies")},
        "skill_contracts": {entry["name"]: {
            "targets": entry.get("targets", catalog["vendored_defaults"]["targets"]),
            "requires": entry.get("requires", [])} for entry in catalog["vendored"]},
        "external_dependencies": {
            "skill_groups": catalog.get("external_skill_groups", []),
            "runtime_integrations": catalog.get("runtime_integrations", []),
            "upstream_repositories": catalog.get("upstream_repositories", []),
            "packages": catalog.get("external_packages", []),
        },
    }


def selected_plugin_manifest(harness: str, skills: Iterable[str] | None = None) -> dict[str, Any]:
    portable = load_json(PORTABLE_MANIFEST)
    compatible = set(resolve_selection(harness, "all", [])["skills"])
    selected = compatible if skills is None else compatible.intersection(skills)
    return {key: portable[key] for key in ("name", "version", "description", "author", "license")} | {
        "skills": [f"skills/{name}" for name in sorted(selected)]}


def cursor_marketplace() -> dict[str, Any]:
    portable = load_json(PORTABLE_MANIFEST)
    return {"name": PACKAGE_NAME, "owner": portable["author"],
            "plugins": [{"name": PACKAGE_NAME, "source": f"plugins/{PACKAGE_NAME}",
                         "description": portable["description"]}]}


def native_plugin_manifest() -> dict[str, Any]:
    portable = load_json(PORTABLE_MANIFEST)
    return {key: portable[key] for key in
            ("name", "version", "description", "author", "license", "keywords", "homepage", "repository")}


def gemini_manifest() -> dict[str, Any]:
    portable = load_json(PORTABLE_MANIFEST)
    return {key: portable[key] for key in ("name", "version", "description")}


def native_marketplace() -> dict[str, Any]:
    marketplace = cursor_marketplace()
    marketplace["description"] = load_json(PORTABLE_MANIFEST)["description"]
    marketplace["plugins"][0]["source"] = f"./plugins/{PACKAGE_NAME}"
    return marketplace


def claude_marketplace() -> dict[str, Any]:
    """Point Claude at the plugin folder, the shape claude.ai's marketplace sync accepts.

    A repository-root source with an explicit `skills` list filtered out other
    harnesses' adapters and passed `claude plugin validate`, but Claude Desktop could
    no longer check for updates. The entry version drives update detection there.
    """
    marketplace = native_marketplace()
    marketplace["plugins"][0]["version"] = load_json(PORTABLE_MANIFEST)["version"]
    return marketplace


def structural_errors(check_lock: bool = True, eligible_paths: set[str] | None = None) -> list[str]:
    errors: list[str] = []
    try:
        portable = load_json(PORTABLE_MANIFEST)
        codex = load_json(CODEX_MANIFEST)
        marketplace = load_json(MARKETPLACE_MANIFEST)
        catalog = load_json(CATALOG_PATH)
    except ToolkitError as exc:
        return [str(exc)]
    readme = README_PATH.read_text(encoding="utf-8") if README_PATH.is_file() else ""

    for label, manifest in (("portable", portable), ("Codex", codex)):
        if manifest.get("name") != PACKAGE_NAME:
            errors.append(f"{label} manifest name must be {PACKAGE_NAME}")
        if manifest.get("version") != portable.get("version"):
            errors.append(f"{label} manifest version does not match portable manifest")

    plugins = marketplace.get("plugins")
    if not isinstance(plugins, list) or len(plugins) != 1:
        errors.append("marketplace must declare exactly one plugin")
    elif plugins[0].get("name") != PACKAGE_NAME:
        errors.append("marketplace plugin name does not match package")

    package = catalog.get("package")
    if not isinstance(package, dict) or package.get("name") != PACKAGE_NAME:
        errors.append("catalog package name does not match package")
    elif package.get("version") != portable.get("version"):
        errors.append("catalog version does not match manifests")

    try:
        names = vendored_names()
    except ToolkitError as exc:
        return errors + [str(exc)]
    duplicates = sorted({name for name in names if names.count(name) > 1})
    if duplicates:
        errors.append(f"duplicate vendored catalog names: {', '.join(duplicates)}")

    try:
        for name in names:
            safe_name(name)
        if catalog["package"]["default_profile"] != "core":
            errors.append("fresh environments must default to the core profile")
        for name, harness in catalog["harnesses"].items():
            safe_name(name)
            for scope in ("project", "user"):
                value = Path(harness[scope])
                if value.is_absolute() or ".." in value.parts or not value.parts:
                    errors.append(f"unsafe harness layout: {name}")
        for name, pack in catalog["packs"].items():
            safe_name(name)
            for dependency in pack.get("external", []):
                if dependency not in catalog["dependencies"]:
                    errors.append(f"{name}: unknown external dependency {dependency}")
        for name, dependency in catalog["dependencies"].items():
            safe_name(name)
            if not set(dependency["targets"]).issubset(catalog["harnesses"]):
                errors.append(f"{name}: unknown dependency target")
        covered = {name for pack in catalog["packs"].values() for name in pack["skills"]}
        if covered != set(names):
            errors.append("pack coverage differs from the vendored skill catalogue")
        for harness in catalog["harnesses"]:
            for profile in catalog["profiles"]:
                resolve_selection(harness, profile, [])
    except (KeyError, TypeError, ToolkitError) as exc:
        errors.append(f"invalid selection catalogue: {exc}")

    tree_names = sorted(
        path.name for path in SKILLS_ROOT.iterdir()
        if path.is_dir() and not path.is_symlink()
        and (eligible_paths is None or any(
            p.startswith(path.relative_to(ROOT).as_posix() + "/") for p in eligible_paths
        ))
    ) if SKILLS_ROOT.exists() else []
    if sorted(names) != tree_names:
        missing = sorted(set(names) - set(tree_names))
        extra = sorted(set(tree_names) - set(names))
        if missing:
            errors.append(f"catalog skills missing from tree: {', '.join(missing)}")
        if extra:
            errors.append(f"uncataloged skill directories: {', '.join(extra)}")

    inventory_start = "<!-- BEGIN GENERATED SKILL INVENTORY -->"
    inventory_end = "<!-- END GENERATED SKILL INVENTORY -->"
    if inventory_start not in readme or inventory_end not in readme:
        errors.append("README.md is missing the generated skill inventory")
    for name in sorted(names):
        inventory_link = f"plugins/rogemar-agent-toolkit/skills/{name}/SKILL.md"
        if inventory_link not in readme:
            errors.append(f"README.md inventory is missing vendored skill: {name}")

    entry_by_name = {entry.get("name"): entry for entry in vendored_catalog()}
    # Installed references are generated from the same catalog used for selection.
    import importlib.util
    route_spec = importlib.util.spec_from_file_location("toolkit_routing", ROOT / "scripts/routing_catalog.py")
    if route_spec is None or route_spec.loader is None:
        errors.append("routing verifier unavailable")
    else:
        routing = importlib.util.module_from_spec(route_spec)
        route_spec.loader.exec_module(routing)
        errors.extend(routing.verify(ROOT))
    for name in sorted(set(names) & set(tree_names)):
        skill_dir = SKILLS_ROOT / name
        skill_path = skill_dir / "SKILL.md"
        if not skill_path.is_file():
            errors.append(f"{name}: missing SKILL.md")
            continue
        parsed_name, has_description = parse_frontmatter(skill_path)
        if parsed_name != name:
            errors.append(f"{name}: frontmatter name is {parsed_name!r}")
        if not has_description:
            errors.append(f"{name}: frontmatter description is missing")
        if entry_by_name[name].get("routing", {}).get("activation") == "explicit-only":
            frontmatter = skill_path.read_text().split("\n---", 1)[0]
            if not re.search(r"(?m)^disable-model-invocation:\s*true\s*$", frontmatter):
                errors.append(f"{name}: explicit-only frontmatter policy is missing")
            metadata = skill_dir / "agents/openai.yaml"
            if not metadata.is_file() or not re.search(r"allow_implicit_invocation:\s*false", metadata.read_text()):
                errors.append(f"{name}: explicit-only Codex policy is missing")
        for resource in entry_by_name[name].get("required_resources", []):
            relative = Path(resource)
            if relative.is_absolute() or ".." in relative.parts or not (skill_dir / relative).is_file():
                errors.append(f"{name}: missing or unsafe required resource {resource}")
        if len([p for p in skill_dir.rglob("SKILL.md") if eligible_paths is None
                or p.relative_to(ROOT).as_posix() in eligible_paths]) != 1:
            errors.append(f"{name}: duplicate or missing discovery entry")
        license_evidence = entry_by_name[name].get("license_evidence")
        if license_evidence and not (skill_dir / str(license_evidence)).is_file():
            errors.append(f"{name}: missing license evidence {license_evidence}")
        additional_notices = entry_by_name[name].get("additional_license_evidence", [])
        if not isinstance(additional_notices, list):
            errors.append(f"{name}: additional license evidence must be a list")
        else:
            for notice in additional_notices:
                relative = Path(notice) if isinstance(notice, str) else Path("..")
                if relative.is_absolute() or ".." in relative.parts or not (skill_dir / relative).is_file():
                    errors.append(f"{name}: missing or unsafe additional license evidence {notice}")
        try:
            files = skill_files(skill_dir, eligible_paths)
        except ToolkitError as exc:
            errors.append(str(exc))
            continue
        for path in files:
            relative = path.relative_to(ROOT)
            lowered = path.name.lower()
            if lowered in SECRET_FILENAMES or path.suffix.lower() in SECRET_SUFFIXES:
                errors.append(f"forbidden secret-like file: {relative}")
            if path.suffix.lower() in {".md", ".txt", ".json", ".yaml", ".yml", ".py", ".sh"}:
                try:
                    text = path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue
                for pattern in MACHINE_PATH_PATTERNS:
                    match = pattern.search(text)
                    if match:
                        errors.append(f"machine-specific path in {relative}: {match.group(0)}")
                        break
                for pattern in SECRET_CONTENT_PATTERNS:
                    if pattern.search(text):
                        errors.append(f"secret-like content in {relative}")
                        break

    upstreams = catalog.get("upstream_repositories")
    if not isinstance(upstreams, list) or not all(isinstance(item, dict) for item in upstreams):
        errors.append("catalog upstream_repositories must be an array of objects")
    else:
        upstream_ids: list[str] = []
        for upstream in upstreams:
            upstream_id = upstream.get("id")
            repository = upstream.get("repository")
            install_latest = upstream.get("install_latest")
            if not isinstance(upstream_id, str) or not upstream_id:
                errors.append("each upstream repository requires an id")
            else:
                upstream_ids.append(upstream_id)
            if not isinstance(repository, str) or not repository.startswith("https://github.com/"):
                errors.append(f"{upstream_id or 'upstream'}: invalid GitHub repository URL")
            elif repository not in readme:
                errors.append(f"{upstream_id}: repository is missing from README.md")
            if not isinstance(install_latest, str) or not install_latest:
                errors.append(f"{upstream_id or 'upstream'}: install_latest is required")
        duplicate_upstreams = sorted(
            {name for name in upstream_ids if upstream_ids.count(name) > 1}
        )
        if duplicate_upstreams:
            errors.append(
                "duplicate upstream repository ids: " + ", ".join(duplicate_upstreams)
            )

    runtime_integrations = catalog.get("runtime_integrations", [])
    if not isinstance(runtime_integrations, list) or not all(
        isinstance(item, dict) for item in runtime_integrations
    ):
        errors.append("catalog runtime_integrations must be an array of objects")
    else:
        runtime_ids = [item.get("id") for item in runtime_integrations]
        invalid_ids = [str(item) for item in runtime_ids if not isinstance(item, str) or not item]
        if invalid_ids:
            errors.append("each runtime integration requires a non-empty id")
        required_runtime_fields = ("name", "version", "status", "purpose")
        for runtime in runtime_integrations:
            runtime_id = str(runtime.get("id") or "runtime")
            for field in required_runtime_fields:
                value = runtime.get(field)
                if not isinstance(value, str) or not value.strip():
                    errors.append(f"{runtime_id}: runtime integration requires {field}")
            surfaces = runtime.get("surfaces", [])
            if not isinstance(surfaces, list) or any(
                not isinstance(surface, str) or not surface.strip() for surface in surfaces
            ):
                errors.append(f"{runtime_id}: runtime integration surfaces must be strings")
        duplicate_runtime_ids = sorted(
            {str(item) for item in runtime_ids if runtime_ids.count(item) > 1}
        )
        if duplicate_runtime_ids:
            errors.append(
                "duplicate runtime integration ids: " + ", ".join(duplicate_runtime_ids)
            )

    if check_lock:
        try:
            for path, harness, label in ((DEVIN_MANIFEST, "agent-skills", "Devin"),
                                         (CURSOR_MANIFEST, "cursor", "Cursor")):
                if load_json(path) != selected_plugin_manifest(harness):
                    errors.append(f"{label} manifest is stale; run toolkit.py lock")
            if load_json(CURSOR_MARKETPLACE) != cursor_marketplace():
                errors.append("Cursor marketplace is stale; run toolkit.py lock")
            for path, label, expected in (
                (CLAUDE_MANIFEST, "Claude", native_plugin_manifest()),
                (FACTORY_MANIFEST, "Factory", native_plugin_manifest()),
                (GEMINI_MANIFEST, "Gemini", gemini_manifest()),
                (CLAUDE_MARKETPLACE, "Claude marketplace", claude_marketplace()),
                (FACTORY_MARKETPLACE, "Factory marketplace", native_marketplace()),
            ):
                if load_json(path) != expected:
                    errors.append(f"{label} manifest is stale; run toolkit.py lock")
            expected = build_lock(eligible_paths)
            actual = load_json(LOCK_PATH)
            if actual != expected:
                errors.append("skills.lock.json is stale; run toolkit.py lock")
        except ToolkitError as exc:
            errors.append(str(exc))
    return errors


def command_lock(_args: argparse.Namespace) -> int:
    errors = structural_errors(check_lock=False)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    write_json_atomic(DEVIN_MANIFEST, selected_plugin_manifest("agent-skills"))
    write_json_atomic(CURSOR_MANIFEST, selected_plugin_manifest("cursor"))
    write_json_atomic(CURSOR_MARKETPLACE, cursor_marketplace())
    for path in (CLAUDE_MANIFEST, FACTORY_MANIFEST):
        write_json_atomic(path, native_plugin_manifest())
    write_json_atomic(GEMINI_MANIFEST, gemini_manifest())
    write_json_atomic(CLAUDE_MARKETPLACE, claude_marketplace())
    write_json_atomic(FACTORY_MARKETPLACE, native_marketplace())
    write_json_atomic(LOCK_PATH, build_lock())
    print(f"Wrote {LOCK_PATH.relative_to(ROOT)} for {len(vendored_names())} skills.")
    return 0


def command_verify(_args: argparse.Namespace) -> int:
    errors = structural_errors(check_lock=True)
    limit = 24_000
    required = {"integrated-workflow", "workflow-orchestrator", "create-plan", "project-readiness"}
    required |= set(json.loads(CATALOG_PATH.read_text(encoding="utf-8"))["packs"]["core"]["skills"])
    for path in sorted(SKILLS_ROOT.glob("*/SKILL.md")):
        if not path.is_file():
            continue
        size = path.stat().st_size
        if size <= limit:
            continue
        name = path.parent.name
        message = f"{name}/SKILL.md is {size} bytes (limit {limit})"
        if name in required or name.endswith("-forge"):
            errors.append(message)
        else:
            print(f"WARNING: {message}", file=sys.stderr)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(
        f"Verified {PACKAGE_NAME} {package_version()}: "
        f"{len(vendored_names())} vendored skills, README markers, manifests, "
        f"portability/secret checks, and lockfile."
    )
    return 0


def command_inventory(_args: argparse.Namespace) -> int:
    catalog = load_json(CATALOG_PATH)
    print(f"Package: {PACKAGE_NAME} {package_version()}")
    print(f"Vendored skills: {len(vendored_names())}")
    print("Default: core; run select --harness <name> --pack <pack> for exact resolution.")
    for name, pack in catalog["packs"].items():
        print(f"  pack {name}: {len(pack['skills'])} entries; {pack['description']}")
    groups = catalog.get("external_skill_groups", [])
    packages = catalog.get("external_packages", [])
    upstreams = catalog.get("upstream_repositories", [])
    runtimes = catalog.get("runtime_integrations", [])
    print(f"External skill groups: {len(groups)}")
    print(f"External plugin packages: {len(packages)}")
    print(f"Documented upstream repositories: {len(upstreams)}")
    print(f"Runtime integrations: {len(runtimes)}")
    for group in groups:
        print(f"  dependency: {group.get('name')} ({group.get('mode')})")
    for runtime in runtimes:
        print(f"  runtime: {runtime.get('id')} ({runtime.get('status')})")
    return 0


def run_probe(command: list[str]) -> tuple[bool, str]:
    try:
        result = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            timeout=15,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return False, str(exc)
    output = (result.stdout + "\n" + result.stderr).strip()
    return result.returncode == 0, output


def command_doctor(args: argparse.Namespace) -> int:
    import importlib.util
    spec = importlib.util.spec_from_file_location("toolkit_doctor", ROOT / "scripts/capability_doctor.py")
    doctor = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(doctor)
    errors = structural_errors(check_lock=True)
    catalog = load_json(CATALOG_PATH)
    if args.harness not in catalog["harnesses"]:
        raise ToolkitError("unknown harness: " + args.harness)
    try:
        result = doctor.inspect_capabilities(args.capability or [], auth_check=args.auth_check,
                                             exercise=args.exercise, candidate=args.candidate,
                                             project_root=args.project_root)
    except ValueError as exc:
        raise ToolkitError(str(exc)) from exc
    result.update(harness=args.harness, bundle="invalid" if errors else "verified", errors=errors)
    if args.method:
        skills_root, state_path, _ = target_paths(args)
        state = read_optional_state(state_path) or {}
        entries = {item["name"]: item for item in catalog["vendored"]}
        inventory = {}
        for name in args.method:
            safe_name(name)
            entry = entries.get(name)
            record = state.get("skills", {}).get(name) or state.get("external_skills", {}).get(name)
            path = destination_for(name, args, record) if record else skills_root / name
            resources = ["SKILL.md", *(entry or {}).get("required_resources", [])]
            missing = [resource for resource in resources if not (path / resource).is_file()]
            actual = tree_digest(path)[0] if path.is_symlink() and path.is_dir() else installed_digest(path)
            inventory[name] = {"installed": not missing, "missing_resources": missing,
                               "managed_hash_matches": actual == record["sha256"] if record else None,
                               "harness_discovery": "unverified", "path": str(path)}
        result["skills"] = inventory
    blocked = bool(errors) or any(not r["installed"] or not r["discoverable"]
               or (args.auth_check and r["authenticated"] in ("failed", "unverified"))
               or (args.exercise and r["exercised"] != "passed" and name not in ("e2e-web", "e2e-mobile"))
               for name, r in result["capabilities"].items())
    blocked |= any(not r["installed"] or r["managed_hash_matches"] is False for r in result.get("skills", {}).values())
    result["status"] = "blocked" if blocked else "observed"
    result["execution_and_acceptance"] = "unverified; probes and file hashes do not prove a completed journey"
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"bundle: {result['bundle']}; harness: {args.harness}; status: {result['status']}")
        for name, row in result["capabilities"].items():
            print(f"{name}: installed={row['installed']}, discoverable={row['discoverable']}, authentication={row['authenticated']}, exercised={row['exercised']}")
        for name, row in result.get("skills", {}).items():
            print(f"{name}: installed={row['installed']}, managed hash match={row['managed_hash_matches']}; host discovery unverified")
        print(result["execution_and_acceptance"])
    return int(blocked)


def resource_fingerprint(path: Path) -> str | None:
    if not exists(path):
        return None
    if path.is_symlink() or not path.is_dir():
        raise ToolkitError("resource destination is not a regular directory")
    digest = hashlib.sha256()
    for entry in sorted(path.rglob("*")):
        if entry.is_symlink():
            raise ToolkitError("managed resource directory contains a symlink")
        if entry.is_file():
            digest.update(entry.relative_to(path).as_posix().encode() + b"\0")
            digest.update(b"x\0" if entry.stat().st_mode & 0o111 else b"-\0")
            digest.update(entry.read_bytes())
    return digest.hexdigest()


def command_resources(args: argparse.Namespace) -> int:
    """Import only pinned Git objects, never application state or untracked files."""
    dependency = load_json(CATALOG_PATH)["dependencies"]["opendesign-library"]
    source = Path(args.source).expanduser().resolve()
    destination = Path(args.destination).expanduser().absolute()
    if destination.is_symlink():
        raise ToolkitError("resource destination must not be a symlink")
    if source == destination.resolve() or source in destination.resolve().parents:
        raise ToolkitError("resource destination must be outside the source checkout")
    commit = dependency["commit"]
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ToolkitError("resource source must be a full pinned Git commit")
    result = subprocess.run(
        ["git", "-C", str(source), "archive", "--format=tar", commit, "--", *dependency["paths"]],
        env={**os.environ, "GIT_NO_REPLACE_OBJECTS": "1"}, capture_output=True, check=False,
    )
    if result.returncode:
        raise ToolkitError("pinned OpenDesign resource objects are unavailable; obtain the declared source revision first")
    files: dict[str, bytes] = {}
    modes: dict[str, int] = {}
    with tarfile.open(fileobj=io.BytesIO(result.stdout), mode="r:") as archive:
        for member in archive.getmembers():
            path = Path(member.name)
            if path.is_absolute() or ".." in path.parts or not path.parts:
                raise ToolkitError("unsafe resource archive path")
            if path.parts[0] not in dependency["paths"]:
                raise ToolkitError("unexpected resource archive member")
            if member.isdir():
                continue
            if not member.isfile():
                raise ToolkitError(f"resource is not a regular file: {member.name}")
            handle = archive.extractfile(member)
            assert handle is not None
            data = handle.read()
            if data.startswith(b"version https://git-lfs.github.com/spec/v1"):
                raise ToolkitError(f"resource contains an unresolved Git LFS pointer: {member.name}")
            files[member.name] = data
            modes[member.name] = 0o755 if member.mode & 0o111 else 0o644
    missing = set(dependency["paths"]) - {Path(name).parts[0] for name in files}
    if missing:
        raise ToolkitError("pinned resource groups are missing: " + ", ".join(sorted(missing)))
    receipt = {"package": PACKAGE_NAME, "resource": "opendesign-library",
               "repository": dependency["repository"], "commit": commit,
               "modes": modes,
               "files": {name: hashlib.sha256(data).hexdigest() for name, data in sorted(files.items())}}
    receipt_name = ".toolkit-resources.json"
    before_fingerprint = resource_fingerprint(destination)
    previous = None
    if destination.exists():
        previous = load_json(destination / receipt_name)
        if previous.get("package") != PACKAGE_NAME or previous.get("resource") != "opendesign-library":
            raise ToolkitError("refusing to replace an unmanaged resource directory")
        actual = {p.relative_to(destination).as_posix(): file_sha256(p)
                  for p in skill_files(destination) if p.name != receipt_name}
        actual_modes = {p.relative_to(destination).as_posix(): 0o755 if p.stat().st_mode & 0o111 else 0o644
                        for p in skill_files(destination) if p.name != receipt_name}
        if previous == receipt and actual == receipt["files"] and actual_modes == modes:
            print(f"Resource library already current: {len(files)} files at {destination}")
            return 0
        if not args.backup_conflicts:
            raise ToolkitError("resource library differs; review it before --backup-conflicts")
    if args.dry_run:
        print(json.dumps({"destination": str(destination), "commit": commit,
                          "files": len(files), "paths": dependency["paths"],
                          "replaces_managed_library": previous is not None}, indent=2))
        return 0
    destination.parent.mkdir(parents=True, exist_ok=True)
    operation_lock = destination.with_name(f".{destination.name}.toolkit-operation.lock")
    try:
        lock_fd = os.open(operation_lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise ToolkitError("another resource operation is active; inspect the sibling operation lock") from exc
    os.close(lock_fd)
    stage = None
    backup = None
    try:
        stage = Path(tempfile.mkdtemp(prefix=".opendesign-resources-", dir=destination.parent))
        for name, data in files.items():
            path = stage / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            path.chmod(modes[name])
        write_json_atomic(stage / receipt_name, receipt)
        if resource_fingerprint(destination) != before_fingerprint:
            raise ToolkitError("resource destination changed during preparation; nothing replaced")
        if destination.exists():
            backup = destination.with_name(destination.name + f".backup-{utc_stamp()}-{uuid.uuid4().hex[:8]}")
            os.replace(destination, backup)
        try:
            os.replace(stage, destination)
        except Exception:
            if backup:
                os.replace(backup, destination)
            raise
    finally:
        if stage is not None and stage.exists():
            shutil.rmtree(stage)
        operation_lock.unlink()
    print(f"Imported {len(files)} pinned resource files into {destination}; no app was started.")
    if backup:
        print(f"Recoverable prior library: {backup}")
    return 0


def target_paths(args: argparse.Namespace) -> tuple[Path, Path, Path]:
    catalog = load_json(CATALOG_PATH)
    root = (Path(args.project_root or Path.cwd()).expanduser().resolve()
            if args.target == "project" else Path.home().resolve())
    harness = getattr(args, "harness", None)
    if not harness:
        candidates = {root / layout[args.target] / f"{PACKAGE_NAME}.lock.json"
                      for layout in catalog["harnesses"].values()}
        found = [path for path in candidates if exists(path)]
        if len(found) > 1:
            raise ToolkitError("multiple managed harness installations exist; specify --harness")
        if found:
            checked_path(root, found[0].relative_to(root))
            harness = read_optional_state(found[0]).get("harness")
            if harness:
                args.harness = harness
    harness = harness or "agent-skills"
    if harness not in catalog["harnesses"]:
        raise ToolkitError(f"unknown harness: {harness}")
    layout = catalog["harnesses"][harness][args.target]
    agents_root = root / layout
    paths = (agents_root / "skills", agents_root / f"{PACKAGE_NAME}.lock.json",
             agents_root / f".{PACKAGE_NAME}")
    for path in paths:
        checked_path(root, path.relative_to(root))
    return paths


def checked_path(root: Path, relative: Path) -> Path:
    """The selected root may be explicit; managed descendants may not redirect it."""
    if relative.is_absolute() or ".." in relative.parts:
        raise ToolkitError("managed path leaves its selected root")
    path = root
    for part in relative.parts:
        path = path / part
        if path.is_symlink():
            raise ToolkitError(f"managed path has a symlinked ancestor or control file: {path}")
    return path


def destination_for(name: str, args: argparse.Namespace, record: dict | None = None) -> Path:
    safe_name(name)
    skills_root, _state_path, _control_root = target_paths(args)
    # Codex discovers portable methods once in .agents; its native adapters stay in .codex.
    native = (record or {}).get("native", False)
    if record is None and (getattr(args, "harness", None) or "agent-skills") == "codex":
        native = next(item for item in vendored_catalog() if item["name"] == name).get("targets") == ["codex"]
    if native:
        if (getattr(args, "harness", None) or "agent-skills") != "codex":
            raise ToolkitError("native Codex placement requires the Codex harness")
        parent = checked_path(skills_root.parent.parent, Path(".codex/skills"))
        return parent / name
    return skills_root / name


def read_optional_state(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    state = load_json(path)
    if state.get("package") != PACKAGE_NAME or not isinstance(state.get("skills"), dict):
        raise ToolkitError("invalid managed installation state")
    if not isinstance(state.get("external_only", False), bool):
        raise ToolkitError("invalid external-only installation scope")
    if not isinstance(state.get("external_skills", {}), dict):
        raise ToolkitError("invalid external installation state")
    for name, record in {**state["skills"], **state.get("external_skills", {})}.items():
        safe_name(name)
        if not isinstance(record, dict) or not re.fullmatch(r"[0-9a-f]{64}", str(record.get("sha256", ""))):
            raise ToolkitError(f"invalid managed hash for {name}")
    return state


def exists(path: Path) -> bool:
    return path.exists() or path.is_symlink()


def installed_digest(path: Path) -> str | None:
    if not exists(path):
        return None
    if path.is_symlink():
        return "link:" + str(path.readlink())
    if not path.is_dir():
        return "file:" + file_sha256(path)
    return tree_digest(path)[0]


def copy_or_link(source: Path, destination: Path, link: bool) -> None:
    if link:
        destination.symlink_to(source, target_is_directory=True)
    else:
        shutil.copytree(source, destination, symlinks=False,
                        ignore=shutil.ignore_patterns(*IGNORED_PARTS, "*.pyc", "*.pyo"))


def install_selection(args: argparse.Namespace, state: dict | None) -> dict[str, Any]:
    args.harness = args.harness or (state or {}).get("harness", "agent-skills")
    if state and state.get("harness", args.harness) != args.harness:
        raise ToolkitError("this shared installation has another primary harness; use a separate project or migrate it explicitly")
    if args.profile is not None and args.pack is None:
        args.pack = []  # An explicit profile starts a new selection.
    profile = args.profile if args.profile is not None else (state or {}).get("profile", "core")
    packs = args.pack if args.pack is not None else (state or {}).get("requested_packs", [])
    return resolve_selection(args.harness, profile, packs)


def command_select(args: argparse.Namespace) -> int:
    selection = resolve_selection(args.harness or "agent-skills", args.profile or "core", args.pack or [])
    catalog = load_json(CATALOG_PATH)
    selection["dependencies"] = {name: catalog["dependencies"][name] for name in selection["external"]}
    print(json.dumps(selection, indent=2))
    return 0


def external_payload_digest(path: Path) -> str:
    digest = hashlib.sha256()
    for item in skill_files(path):
        if item.name == ".toolkit-upstream.json" and item.parent == path:
            continue
        digest.update(item.relative_to(path).as_posix().encode() + b"\0")
        digest.update(b"x\0" if item.stat().st_mode & 0o111 else b"-\0")
        digest.update(item.read_bytes() + b"\0")
    return digest.hexdigest()


def valid_external_source(recipe):
    return (re.fullmatch(r"https://github.com/[\w.-]+/[\w.-]+\.git", str(recipe.get("repository", "")))
            and re.fullmatch(r"[0-9a-f]{40}", str(recipe.get("commit", ""))))


def external_skill_plan(selection: dict[str, Any], skills_root: Path) -> list[dict[str, Any]]:
    """Offline plan. A legacy marker alone cannot establish unchanged ownership."""
    result, seen = [], set()
    state_file = skills_root.parent / f"{PACKAGE_NAME}.lock.json"
    recorded = (read_optional_state(state_file) or {}).get("external_skills", {})
    for name, dependency in selection["dependencies"].items():
        recipe = dependency.get("auto_install")
        if not recipe:
            continue
        if not valid_external_source(recipe):
            raise ToolkitError(f"invalid or unpinned external repository: {name}")
        plan = {"dependency": name, **recipe, "missing": {}, "upgrade": {}, "legacy": {}, "conflicts": [], "fingerprints": {}}
        for skill, source in recipe["skills"].items():
            safe_name(skill)
            if skill in seen:
                raise ToolkitError(f"duplicate external skill: {skill}")
            seen.add(skill)
            if Path(source).is_absolute() or ".." in Path(source).parts:
                raise ToolkitError(f"invalid external source path: {name}/{skill}")
            target = skills_root / skill
            try:
                plan["fingerprints"][skill] = installed_digest(target)
            except ToolkitError as exc:
                plan["conflicts"].append(f"{skill}: {exc}")
                continue
            if not exists(target):
                plan["missing"][skill] = source
                continue
            if target.is_symlink() or not (target / "SKILL.md").is_file():
                plan["conflicts"].append(f"{skill}: independently linked or incomplete copy")
                continue
            marker_path = target / ".toolkit-upstream.json"
            if not marker_path.is_file() or marker_path.is_symlink():
                plan["conflicts"].append(f"{skill}: independently installed copy")
                continue
            try:
                marker = load_json(marker_path)
            except ToolkitError as exc:
                plan["conflicts"].append(f"{skill}: {exc}")
                continue
            if skill in recorded and plan["fingerprints"][skill] != recorded[skill]["sha256"]:
                plan["conflicts"].append(f"{skill}: locally modified copy or provenance")
                continue
            if not valid_external_source(marker) or marker.get("repository") != recipe["repository"] or marker.get("source") != source:
                plan["conflicts"].append(f"{skill}: conflicting provenance")
            elif "payload_sha256" not in marker:
                plan["legacy"][skill] = source
            elif marker.get("package") != PACKAGE_NAME or external_payload_digest(target) != marker["payload_sha256"]:
                plan["conflicts"].append(f"{skill}: locally modified copy")
            elif marker["commit"] != recipe["commit"]:
                plan["upgrade"][skill] = source
        # Upstream renamed or removed these; unedited managed copies are retired with a backup.
        plan["retire"] = sorted(skill for skill, item in recorded.items()
                                if item.get("repository") == recipe["repository"] and skill not in recipe["skills"])
        result.append(plan)
    return result


def fetch_external_source(recipe: dict[str, Any], checkout: Path) -> None:
    """Fetch objects without running upstream installers or checkout hooks."""
    commands = (["git", "init", "--quiet", str(checkout)],
                ["git", "-C", str(checkout), "fetch", "--quiet", "--depth=1",
                 recipe["repository"], recipe["commit"]])
    for command in commands:
        completed = subprocess.run(command, capture_output=True, timeout=180, check=False,
                                   env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
        if completed.returncode:
            raise ToolkitError(f"external fetch failed: {recipe['dependency']}; managed skills remain installed; retry install")


def stage_external_recipe(recipe: dict[str, Any], skills_root: Path, *, legacy=False) -> None:
    with tempfile.TemporaryDirectory(prefix="toolkit-external-") as temporary:
        checkout = Path(temporary) / "source"
        fetch_external_source(recipe, checkout)
        result = subprocess.run(["git", "-C", str(checkout), "archive", recipe["commit"]],
                                capture_output=True, timeout=180, check=False,
                                env={**os.environ, "GIT_NO_REPLACE_OBJECTS": "1"})
        if result.returncode:
            raise ToolkitError(f"external archive failed: {recipe['dependency']}")
        with tarfile.open(fileobj=io.BytesIO(result.stdout), mode="r:") as archive:
            for skill, source in recipe["missing"].items():
                staged = Path(temporary) / "skills" / skill
                staged.mkdir(parents=True)
                for member in archive.getmembers():
                    path = Path(member.name)
                    if path.is_absolute() or ".." in path.parts:
                        raise ToolkitError("unsafe external archive path")
                    try:
                        relative = path.relative_to(source)
                    except ValueError:
                        # Preserve upstream notices outside the skill directory.
                        if path.parent not in (Path(source), *Path(source).parents):
                            continue
                        if not path.name.upper().startswith(("LICENSE", "NOTICE", "COPYING")):
                            continue
                        relative = Path("upstream-notices") / path
                    if member.isdir() or should_ignore(relative):
                        continue
                    if not member.isfile():
                        raise ToolkitError(f"non-regular external skill member: {member.name}")
                    handle = archive.extractfile(member)
                    assert handle is not None
                    destination = staged / relative
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(handle.read())
                    destination.chmod(0o755 if member.mode & 0o111 else 0o644)
                if not (staged / "SKILL.md").is_file():
                    raise ToolkitError(f"pinned external skill is missing: {skill}")
                marker = {"repository": recipe["repository"], "commit": recipe["commit"], "source": source}
                if not legacy:
                    marker.update(package=PACKAGE_NAME, schema_version=2, payload_sha256=tree_digest(staged)[0])
                write_json_atomic(staged / ".toolkit-upstream.json", marker)
                shutil.copytree(staged, skills_root / skill)


def install_external_skills(selection: dict[str, Any], skills_root: Path, *, skip: bool = False) -> None:
    if skip:
        print("External skill provisioning skipped explicitly; external readiness is unverified.")
        return
    failures = []
    for recipe in external_skill_plan(selection, skills_root):
        failures.extend(recipe["conflicts"])
        if recipe.get("retire"):
            try:
                failures.extend(retire_external_skills(recipe["retire"], skills_root))
            except (ToolkitError, OSError) as exc:
                failures.append(f"{recipe['dependency']}: {exc}")
        wanted = {**recipe["missing"], **recipe["upgrade"], **recipe["legacy"]}
        if not wanted:
            continue
        try:
            install_external_recipe({**recipe, "missing": wanted}, skills_root)
        except (ToolkitError, subprocess.TimeoutExpired, tarfile.TarError, OSError) as exc:
            failures.append(f"{recipe['dependency']}: {exc}")
    runtime = [name for name, item in selection["dependencies"].items() if item.get("kind") != "skills"]
    if runtime:
        print("Native plugins, runtimes and authentication require separate setup/verification: " + ", ".join(runtime))
    if failures:
        raise ToolkitError("External provisioning incomplete; successful installs preserved; conflicts were not overwritten:\n" + "\n".join(failures))


def retire_external_skills(names, skills_root):
    """Back up and untrack managed external copies their upstream no longer ships."""
    skills_root = skills_root.resolve()
    state_path = checked_path(skills_root.parent, Path(f"{PACKAGE_NAME}.lock.json"))
    control_root = checked_path(skills_root.parent, Path(f".{PACKAGE_NAME}"))
    state = read_optional_state(state_path) or {}
    state_bytes = state_path.read_bytes() if state_path.exists() else None
    tracked = state.get("external_skills", {})
    paths = {name: checked_path(skills_root, Path(name)) for name in names}
    fingerprints = {name: installed_digest(path) for name, path in paths.items()}
    edited = [name for name in names if fingerprints[name] is not None and fingerprints[name] != tracked[name]["sha256"]]
    if edited:
        return [f"{name}: retired upstream but locally modified; preserved" for name in edited]
    new_state = dict(state)
    new_state["external_skills"] = {k: v for k, v in tracked.items() if k not in names}
    backup = apply_prepared_install(
        skills_root=skills_root, state_path=state_path, control_root=control_root,
        state=state, state_bytes=state_bytes, desired={}, sources={}, destinations={},
        previous_paths=paths, fingerprints=fingerprints, changed=[], removed=list(names),
        new_state=new_state)
    print(f"Retired {len(names)} external skills their upstream no longer ships ({', '.join(names)}); recoverable backup: {backup}")
    return []


def install_external_recipe(recipe, skills_root):
    skills_root = skills_root.resolve()
    state_path = checked_path(skills_root.parent, Path(f"{PACKAGE_NAME}.lock.json"))
    control_root = checked_path(skills_root.parent, Path(f".{PACKAGE_NAME}"))
    state = read_optional_state(state_path)
    state_bytes = state_path.read_bytes() if state_path.exists() else None
    wanted = dict(recipe["missing"])
    paths = {name: checked_path(skills_root, Path(name)) for name in wanted}
    fingerprints = {name: installed_digest(path) for name, path in paths.items()}
    if any(fingerprints[name] != recipe.get("fingerprints", {}).get(name) for name in wanted):
        raise ToolkitError("external destination changed since planning; preserved")
    with tempfile.TemporaryDirectory(prefix="toolkit-external-stage-") as temporary:
        stage = Path(temporary)
        # Reconstruct legacy content from its recorded pin before treating it as owned.
        for name, source in recipe.get("legacy", {}).items():
            marker = load_json(paths[name] / ".toolkit-upstream.json")
            old = stage / ("old-" + name)
            old.mkdir()
            stage_external_recipe({**recipe, **marker, "missing": {name: source}}, old, legacy=True)
            if tree_digest(old / name)[0] != fingerprints[name]:
                raise ToolkitError(f"{name}: legacy copy differs from its recorded source; preserved")
        prepared = stage / "new"
        prepared.mkdir()
        stage_external_recipe(recipe, prepared)
        desired = {name: {"sha256": tree_digest(prepared / name)[0], "native": False,
                          "repository": recipe["repository"], "commit": recipe["commit"], "source": source}
                   for name, source in wanted.items()}
        new_state = dict(state or {"schema_version": 2, "package": PACKAGE_NAME, "harness": "agent-skills", "skills": {}})
        new_state["external_skills"] = {**new_state.get("external_skills", {}), **desired}
        backup = apply_prepared_install(
            skills_root=skills_root, state_path=state_path, control_root=control_root,
            state=state, state_bytes=state_bytes, desired=desired,
            sources={name: prepared / name for name in wanted}, destinations=paths,
            previous_paths=paths, fingerprints=fingerprints, changed=list(wanted),
            removed=[], new_state=new_state)
        print(f"Installed/updated {len(wanted)} external skills; recoverable backup: {backup}")


def apply_prepared_install(*, skills_root, state_path, control_root, state, state_bytes,
                           desired, sources, destinations, previous_paths, fingerprints,
                           changed, removed, new_state, link=False):
    """Shared staged transaction and recovery record for vendored and external copies."""
    _skills_root = skills_root
    control_root.mkdir(parents=True, exist_ok=True)
    lock_path = control_root / "operation.lock"
    try:
        lock_fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise ToolkitError(f"another install is active, or a prior process stopped: inspect {lock_path}") from exc
    os.close(lock_fd)
    stage_root = control_root / f"stage-{uuid.uuid4().hex}"
    backup_path = control_root / "backups" / f"{utc_stamp()}-{uuid.uuid4().hex[:8]}"
    moved: list[str] = []
    installed: list[str] = []
    try:
        checked_path(control_root, backup_path.relative_to(control_root))
        stage_root.mkdir()
        for name in changed:
            copy_or_link(sources[name], stage_root / name, link)
            if not link and tree_digest(stage_root / name)[0] != desired[name]["sha256"]:
                raise ToolkitError(f"staged content changed: {name}")
        if (state_path.read_bytes() if state_path.exists() else None) != state_bytes:
            raise ToolkitError("managed state changed during preparation; retry after inspecting it")
        for name, path in previous_paths.items():
            if installed_digest(path) != fingerprints[name]:
                raise ToolkitError(f"installed content changed during preparation: {name}")
        replaced = [name for name in changed + removed if fingerprints[name] is not None]
        created = [name for name in changed if name not in replaced]
        backup_path.mkdir(parents=True)
        # Record placement as a boolean, never accept an arbitrary restore path.
        write_json_atomic(backup_path / "backup.json", {
            "schema_version": 2, "replaced": replaced, "created": created,
            "before_placements": {name: {"native": previous_paths[name] != _skills_root / name} for name in replaced},
            "after_placements": {name: desired[name] for name in changed},
            "state_before": state})
        recovery = control_root / "failed-installs" / uuid.uuid4().hex
        checked_path(control_root, recovery.relative_to(control_root))
        recovery.mkdir(parents=True)
        try:
            for name in replaced:
                os.replace(previous_paths[name], backup_path / name)
                moved.append(name)
            for name in changed:
                destination = destinations[name]
                destination.parent.mkdir(parents=True, exist_ok=True)
                os.replace(stage_root / name, destination)
                installed.append(name)
            new_state.update(installed_at=datetime.now(timezone.utc).isoformat(), last_backup=str(backup_path))
            write_json_atomic(state_path, new_state)
        except Exception:
            for name in reversed(installed):
                os.replace(destinations[name], recovery / name)
            for name in reversed(moved):
                os.replace(backup_path / name, previous_paths[name])
            raise
    finally:
        if stage_root.exists():
            shutil.rmtree(stage_root)
        lock_path.unlink()
    return backup_path


def command_install(args: argparse.Namespace) -> int:
    if structural_errors(check_lock=True):
        raise ToolkitError("bundle verification failed; run toolkit.py verify")
    _skills_root, state_path, control_root = target_paths(args)
    state = read_optional_state(state_path)
    if state and state.get("schema_version") == 1 and not args.harness:
        raise ToolkitError("legacy installation: specify --harness explicitly before migration")
    converting = bool(getattr(args, "convert_external_only", False))
    if converting and (not state or state.get("external_only", False)):
        raise ToolkitError("--convert-external-only needs an existing full managed installation")
    external_only = converting or args.external_only or (state or {}).get("external_only", False)
    if external_only and (args.skip_external or args.link):
        raise ToolkitError("--external-only cannot be combined with --skip-external or --link")
    # Conversion (plugin plus managed extras): remove the managed toolkit skills with the
    # normal recoverable backup and local-edit checks; external skills stay managed.
    if state and args.external_only and not converting and not state.get("external_only", False):
        raise ToolkitError("cannot change a full managed installation to --external-only; use --convert-external-only")
    if external_only and not converting and (state or {}).get("skills"):
        raise ToolkitError("external-only state contains managed toolkit skills; reconcile existing ownership first")
    selection = install_selection(args, state)
    if external_only:
        selection["skills"] = []
        selection["external_only"] = True
    catalog = load_json(CATALOG_PATH)
    selection["dependencies"] = {name: catalog["dependencies"][name] for name in selection["external"]}
    _skills_root, state_path, control_root = target_paths(args)
    state_bytes = state_path.read_bytes() if state_path.exists() else None
    managed = (state or {}).get("skills", {})
    names = selection["skills"]
    removed = sorted(set(managed) - set(names))
    fingerprints: dict[str, str | None] = {}
    previous_paths: dict[str, Path] = {}
    changed: list[str] = []
    conflicts: list[str] = []
    desired: dict[str, Any] = {}
    for name in sorted(set(names) | set(managed)):
        old_path = destination_for(name, args, managed.get(name))
        previous_paths[name] = old_path
        fingerprints[name] = installed_digest(old_path)
        if name in names:
            digest, count = tree_digest(SKILLS_ROOT / name)
            path = destination_for(name, args)
            desired[name] = {"sha256": digest, "file_count": count,
                             "native": path != _skills_root / name}
            # A placement migration may not hide a second destination collision.
            if path != old_path and exists(path):
                conflicts.append(f"{name}: new native destination already exists; reconcile it first")
            wanted = "link:" + str(SKILLS_ROOT / name) if args.link else digest
            same = fingerprints[name] == wanted and path == old_path
            if fingerprints[name] is not None and name not in managed:
                if not (same and args.adopt_identical) and not args.backup_conflicts:
                    conflicts.append(f"{name}: refusing to overwrite unmanaged skill; use --adopt-identical for exact copies or review --backup-conflicts")
            if not same:
                changed.append(name)
        if name in managed and fingerprints[name] is not None:
            expected = managed[name]["sha256"]
            if state.get("schema_version") == 1 and old_path.is_dir() and not old_path.is_symlink():
                if tree_digest(old_path, legacy=True)[0] == expected:
                    expected = fingerprints[name]
            if (state or {}).get("mode") == "link":
                expected = "link:" + str(SKILLS_ROOT / name)
            if fingerprints[name] != expected and not args.backup_conflicts:
                conflicts.append(f"{name}: local edits differ from the managed hash; review before --backup-conflicts")
    plan = {**selection, "changed": changed, "removed": removed,
            "unchanged": len(names) - len(changed), "conflicts": conflicts,
            "destinations": {name: str(destination_for(name, args)) for name in names}}
    if args.dry_run:
        plan["external_skill_install"] = external_skill_plan(selection, _skills_root)
        plan["skip_external"] = args.skip_external
        print(json.dumps(plan, indent=2))
        return 1 if conflicts or any(r["conflicts"] for r in plan["external_skill_install"]) else 0
    if conflicts:
        raise ToolkitError("\n".join(conflicts))
    new_state = {"schema_version": 2, "package": PACKAGE_NAME, "version": package_version(),
                 "harness": args.harness, "profile": selection["profile"],
                 "requested_packs": args.pack if args.pack is not None else (state or {}).get("requested_packs", []),
                 "packs": selection["packs"], "external": selection["external"],
                 "mode": "link" if args.link else "copy", "skills": desired,
                 "external_skills": (state or {}).get("external_skills", {})}
    if external_only:
        new_state["external_only"] = True
    comparable = {key: value for key, value in (state or {}).items()
                  if key not in {"installed_at", "last_backup"}}
    if not changed and not removed and new_state == comparable:
        print(f"Installed {len(names)} managed skills (0 changed); already current.")
        install_external_skills(selection, _skills_root, skip=args.skip_external)
        return 0
    backup_path = apply_prepared_install(
        skills_root=_skills_root, state_path=state_path, control_root=control_root,
        state=state, state_bytes=state_bytes, desired=desired,
        sources={name: SKILLS_ROOT / name for name in changed},
        destinations={name: destination_for(name, args) for name in changed},
        previous_paths=previous_paths, fingerprints=fingerprints, changed=changed,
        removed=removed, new_state=new_state, link=args.link)
    print(f"Installed {len(names)} managed skills ({len(changed)} changed, {len(removed)} removed).")
    print(f"Recoverable backup: {backup_path}")
    install_external_skills(selection, _skills_root, skip=args.skip_external)
    return 0


def command_upgrade(args: argparse.Namespace) -> int:
    _destination_root, state_path, _control_root = target_paths(args)
    if not state_path.exists():
        raise ToolkitError(f"upgrade requires an existing managed installation at {state_path}; use install first")
    return command_install(args)


def command_rollback(args: argparse.Namespace) -> int:
    destination_root, state_path, control_root = target_paths(args)
    state = read_optional_state(state_path)
    if not state:
        raise ToolkitError(f"no managed installation state at {state_path}")
    args.harness = args.harness or state.get("harness", "agent-skills")
    if args.harness != state.get("harness", args.harness):
        raise ToolkitError("rollback harness does not match installed state")
    raw_backup = state.get("last_backup")
    if not raw_backup:
        raise ToolkitError("the managed installation has no prior backup")
    backup_path = Path(str(raw_backup))
    allowed_backups = checked_path(control_root, Path("backups"))
    if not backup_path.is_absolute() or ".." in backup_path.parts or allowed_backups not in backup_path.parents:
        raise ToolkitError("state references a backup outside the managed backup root")
    checked_path(allowed_backups, backup_path.relative_to(allowed_backups) / "backup.json")
    record = load_json(backup_path / "backup.json")
    replaced, created = record.get("replaced"), record.get("created")
    if not isinstance(replaced, list) or not isinstance(created, list):
        raise ToolkitError("invalid backup record")
    affected = replaced + created
    for name in affected:
        safe_name(name)
    if len(affected) != len(set(affected)):
        raise ToolkitError("duplicate names in backup record")
    before = record.get("before_placements", {})
    after = record.get("after_placements", {})
    old_paths = {name: destination_for(name, args, before.get(name, {})) for name in replaced}
    current_paths = {name: destination_for(name, args, after.get(name, state["skills"].get(name, before.get(name, {})))) for name in affected}
    for name in replaced:
        if not exists(backup_path / name):
            raise ToolkitError(f"backup is incomplete: missing {name}")
        if old_paths[name] != current_paths[name] and exists(old_paths[name]):
            raise ToolkitError(f"rollback destination is occupied: {name}")
    lock_path = control_root / "operation.lock"
    try:
        lock_fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise ToolkitError(f"another managed operation is active: {lock_path}") from exc
    os.close(lock_fd)
    displaced = control_root / "displaced" / f"{utc_stamp()}-{uuid.uuid4().hex[:8]}"
    moved, restored = [], []
    try:
        checked_path(control_root, displaced.relative_to(control_root))
        displaced.mkdir(parents=True)
        for name, current in current_paths.items():
            if exists(current):
                os.replace(current, displaced / name)
                moved.append(name)
        for name in replaced:
            old_paths[name].parent.mkdir(parents=True, exist_ok=True)
            os.replace(backup_path / name, old_paths[name])
            restored.append(name)
        previous_state = record.get("state_before")
        if previous_state is None:
            os.replace(state_path, displaced / state_path.name)
        else:
            write_json_atomic(state_path, previous_state)
    except Exception:
        for name in reversed(restored):
            os.replace(old_paths[name], backup_path / name)
        for name in reversed(moved):
            os.replace(displaced / name, current_paths[name])
        raise
    finally:
        lock_path.unlink()
    print(f"Restored the prior managed state. Displaced current files are in {displaced}.")
    return 0


def archive_files(paths: Iterable[tuple[Path, str]], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for source, archive_name in sorted(paths, key=lambda item: item[1]):
            info = zipfile.ZipInfo(archive_name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o100755 if source.stat().st_mode & 0o111 else 0o100644) << 16
            archive.writestr(info, source.read_bytes())


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def iter_archive_tree(source_root: Path, prefix: str) -> Iterable[tuple[Path, str]]:
    for path in source_root.rglob("*"):
        relative = path.relative_to(source_root)
        if path.is_file() and not path.is_symlink() and not should_ignore(relative):
            yield path, f"{prefix}/{relative.as_posix()}"


def release_receipt(selection: dict[str, Any]) -> dict[str, Any]:
    lock = load_json(LOCK_PATH)
    return {"schema_version": 1, "package": PACKAGE_NAME, "version": package_version(),
            "selection": selection,
            "skills": {name: lock["skills"][name] for name in selection["skills"]},
            "dependencies": {name: load_json(CATALOG_PATH)["dependencies"][name]
                             for name in selection["external"]}}


def package_source_paths(root: Path, additions: list[str], trust_unversioned: bool) -> set[str]:
    """Select tracked source files plus explicitly named additions, without reading private extras."""
    roots = ("scripts", "docs", "tests", "catalog", "plugins/rogemar-agent-toolkit/skills")
    fixed = {"README.md", "AGENTS.md", "CHANGELOG.md", "LICENSE",
             ".agents/plugins/marketplace.json",
             "plugins/rogemar-agent-toolkit/plugin.json",
             "plugins/rogemar-agent-toolkit/.codex-plugin/plugin.json",
             "plugins/rogemar-agent-toolkit/.claude-plugin/plugin.json",
             "plugins/rogemar-agent-toolkit/.factory-plugin/plugin.json",
             "plugins/rogemar-agent-toolkit/gemini-extension.json"}
    def allowed(relative: Path) -> bool:
        return relative.as_posix() in fixed or any(relative == Path(x) or Path(x) in relative.parents for x in roots)

    def validate(value: str) -> str:
        relative = Path(value)
        if not value or relative.is_absolute() or ".." in relative.parts or not allowed(relative):
            raise ToolkitError(f"unsafe or out-of-scope package source: {value}")
        if (should_ignore(relative) or any(part.lower() in SECRET_FILENAMES
                or part.lower().startswith(".env.") or Path(part).suffix.lower() in SECRET_SUFFIXES
                for part in relative.parts)):
            raise ToolkitError(f"excluded or secret-like package source: {value}")
        path = root / relative
        if any((root / part).is_symlink() for part in (relative, *relative.parents) if str(part) != "."):
            raise ToolkitError(f"symlink package source is not permitted: {value}")
        if not path.is_file():
            raise ToolkitError(f"package source is not a file: {value}")
        return relative.as_posix()

    try:
        result = subprocess.run(["git", "-C", str(root), "rev-parse", "--show-toplevel"],
                                capture_output=True, text=True, check=False)
    except FileNotFoundError:
        result = None
    git_root = bool(result and result.returncode == 0 and Path(result.stdout.strip()).resolve() == root.resolve())
    if git_root:
        if trust_unversioned:
            raise ToolkitError("--trust-unversioned-source is only for a source tree without Git metadata")
        conflicts = subprocess.run(["git", "-C", str(root), "ls-files", "--unmerged", "-z"],
                                   capture_output=True, check=False)
        if conflicts.returncode:
            raise ToolkitError("could not inspect Git conflicts for packaging")
        if conflicts.stdout:
            raise ToolkitError("resolve unmerged Git entries before packaging")
        tracked = subprocess.run(["git", "-C", str(root), "ls-files", "--cached", "-z"],
                                 capture_output=True, check=False)
        if tracked.returncode:
            raise ToolkitError("could not enumerate Git-tracked package sources")
        paths = {os.fsdecode(value) for value in tracked.stdout.split(b"\0") if value}
        paths = {name for name in paths if allowed(Path(name)) and not should_ignore(Path(name)) and (root / name).is_file()}
    elif trust_unversioned:
        paths = {name for name in fixed if (root / name).is_file()}
        for name in roots:
            directory = root / name
            if directory.is_dir():
                for current, dirs, files in os.walk(directory, followlinks=False):
                    current_path = Path(current)
                    dirs[:] = [d for d in dirs if d not in IGNORED_PARTS and not (current_path / d).is_symlink()]
                    for filename in files:
                        path = current_path / filename
                        relative = path.relative_to(root)
                        if path.is_file() and not should_ignore(relative):
                            paths.add(relative.as_posix())
    else:
        raise ToolkitError("Git metadata is unavailable; inspect the source and pass --trust-unversioned-source to package it explicitly")
    paths.update(validate(value) for value in additions)
    return {validate(value) for value in paths}


def copy_package_tree(source: Path, destination: Path, allowed_paths: set[str]) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    prefix = source.relative_to(ROOT).as_posix() + "/"
    for name in sorted(allowed_paths):
        if not name.startswith(prefix):
            continue
        path = ROOT / name
        relative = Path(name[len(prefix):])
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)


def command_package(args: argparse.Namespace) -> int:
    allowed_paths = package_source_paths(ROOT, args.include_source, args.trust_unversioned_source)
    errors = structural_errors(check_lock=True, eligible_paths=allowed_paths)
    if errors:
        raise ToolkitError("selected source verification failed; check tracked/explicit inputs:\n" + "\n".join(errors))
    locked_skills = load_json(LOCK_PATH)["skills"]
    for required in ("README.md", "AGENTS.md", "CHANGELOG.md", "LICENSE",
                     ".agents/plugins/marketplace.json", "catalog/skills.yaml", "catalog/skills.lock.json",
                     "plugins/rogemar-agent-toolkit/plugin.json", "plugins/rogemar-agent-toolkit/.codex-plugin/plugin.json",
                     "plugins/rogemar-agent-toolkit/.claude-plugin/plugin.json", "plugins/rogemar-agent-toolkit/.factory-plugin/plugin.json",
                     "plugins/rogemar-agent-toolkit/gemini-extension.json"):
        if required not in allowed_paths:
            raise ToolkitError(f"required package source excluded: {required}; add it to Git or use --include-source")
    output = Path(args.output or (ROOT / "dist")).expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)
    version = package_version()
    portable_archive = output / f"{PACKAGE_NAME}-agent-plugin-{version}.zip"
    codex_archive = output / f"{PACKAGE_NAME}-codex-marketplace-{version}.zip"
    portable_selection = resolve_selection(args.harness or "agent-skills", args.profile or "core", args.pack or [])
    codex_selection = resolve_selection("codex", args.profile or "core", args.pack or [])
    with tempfile.TemporaryDirectory(prefix="toolkit-release-") as temporary:
        temp = Path(temporary)
        portable = temp / "portable" / PACKAGE_NAME
        portable.mkdir(parents=True)
        shutil.copy2(PORTABLE_MANIFEST, portable / "plugin.json")
        if args.harness == "antigravity":
            manifest = load_json(PORTABLE_MANIFEST)
            write_json_atomic(portable / "plugin.json", {key: manifest[key] for key in ("name", "description")})
        for path in (CLAUDE_MANIFEST, FACTORY_MANIFEST, GEMINI_MANIFEST):
            write_json_atomic(portable / path.relative_to(PLUGIN_ROOT),
                              gemini_manifest() if path == GEMINI_MANIFEST else native_plugin_manifest())
        write_json_atomic(portable / ".devin-plugin/plugin.json", selected_plugin_manifest("agent-skills", portable_selection["skills"]))
        write_json_atomic(portable / ".cursor-plugin/plugin.json", selected_plugin_manifest("cursor", portable_selection["skills"]))
        shutil.copy2(ROOT / "LICENSE", portable / "LICENSE")
        for name in portable_selection["skills"]:
            copy_package_tree(SKILLS_ROOT / name, portable / "skills" / name, allowed_paths)
            if tree_digest(portable / "skills" / name)[0] != locked_skills[name]["sha256"]:
                raise ToolkitError(f"{name}: excluded skill source; add intended files to Git or use --include-source")
        write_json_atomic(portable / "release-selection.json", release_receipt(portable_selection))
        archive_files(iter_archive_tree(portable, PACKAGE_NAME), portable_archive)

        # The Codex archive is a self-validating selected source distribution.
        # It retains the installer and provenance, while its plugin exposes only
        # the requested selection (core by default). Use the full repository to
        # add packs absent from a selected release.
        bundle = temp / "codex" / PACKAGE_NAME
        bundle.mkdir(parents=True)
        for name in ("README.md", "AGENTS.md", "CHANGELOG.md", "LICENSE"):
            shutil.copy2(ROOT / name, bundle / name)
        for name in ("scripts", "docs", "tests", "catalog"):
            copy_package_tree(ROOT / name, bundle / name, allowed_paths)
        manifest_destination = bundle / ".agents/plugins/marketplace.json"
        manifest_destination.parent.mkdir(parents=True)
        shutil.copy2(MARKETPLACE_MANIFEST, manifest_destination)
        plugin = bundle / "plugins" / PACKAGE_NAME
        plugin.mkdir(parents=True)
        shutil.copy2(PORTABLE_MANIFEST, plugin / "plugin.json")
        (plugin / ".codex-plugin").mkdir()
        shutil.copy2(CODEX_MANIFEST, plugin / ".codex-plugin/plugin.json")
        selected = set(codex_selection["skills"])
        for name in sorted(selected):
            copy_package_tree(SKILLS_ROOT / name, plugin / "skills" / name, allowed_paths)
            if tree_digest(plugin / "skills" / name)[0] != locked_skills[name]["sha256"]:
                raise ToolkitError(f"{name}: excluded skill source; add intended files to Git or use --include-source")
        catalog = load_json(CATALOG_PATH)
        catalog["package"]["distribution_selection"] = codex_selection
        catalog["vendored"] = [entry for entry in catalog["vendored"] if entry["name"] in selected]
        for pack in catalog["packs"].values():
            pack["skills"] = [name for name in pack["skills"] if name in selected]
            pack["external"] = [name for name in pack.get("external", []) if name in codex_selection["external"]]
        catalog["packs"] = {name: pack for name, pack in catalog["packs"].items()
                            if pack["skills"] or pack["external"] or name == "core"}
        catalog["profiles"] = {"core": ["core"], "all": list(catalog["packs"])}
        write_json_atomic(bundle / "catalog/skills.yaml", catalog)
        write_json_atomic(bundle / "release-selection.json", release_receipt(codex_selection))
        for command in ([sys.executable, "scripts/inventory_readme.py", "--write"],
                        [sys.executable, "scripts/toolkit.py", "lock"],
                        [sys.executable, "scripts/toolkit.py", "verify"]):
            result = subprocess.run(command, cwd=bundle, capture_output=True, text=True, check=False)
            if result.returncode:
                raise ToolkitError("selected release validation failed: " + result.stderr.strip())
        archive_files(iter_archive_tree(bundle, PACKAGE_NAME), codex_archive)
    checksums = output / "SHA256SUMS"
    checksums.write_text("".join(f"{file_sha256(path)}  {path.name}\n"
                                  for path in (portable_archive, codex_archive)), encoding="utf-8")
    print(f"Created {portable_archive} ({len(portable_selection['skills'])} selected skills)")
    print(f"Created {codex_archive} ({len(codex_selection['skills'])} selected skills)")
    print(f"Created {checksums}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("inventory", help="summarize vendored and external capabilities")
    subparsers.add_parser("lock", help="regenerate deterministic skill content hashes")
    subparsers.add_parser("verify", help="validate manifests, skills, paths, and hashes")
    doctor_parser = subparsers.add_parser("doctor", help="scoped read-only capability and installation checks")
    doctor_parser.add_argument("--harness", default="agent-skills")
    doctor_parser.add_argument("--target", choices=("project", "user"), default="project")
    doctor_parser.add_argument("--project-root")
    doctor_parser.add_argument("--method", action="append")
    doctor_parser.add_argument("--capability", action="append")
    doctor_parser.add_argument("--candidate")
    doctor_parser.add_argument("--auth-check", action="store_true", help="run selected known read-only authentication status probes; never log in")
    doctor_parser.add_argument("--exercise", action="store_true", help="run selected CLI version probes; not functional acceptance")
    doctor_parser.add_argument("--json", action="store_true")

    def selection_options(subparser: argparse.ArgumentParser) -> None:
        subparser.add_argument("--harness", help="receiving harness; defaults to agent-skills or installed state")
        subparser.add_argument("--profile", help="core by default; all explicitly selects every compatible pack")
        subparser.add_argument("--pack", action="append", help="optional pack; repeat to combine packs")

    selection_parser = subparsers.add_parser("select", help="show resolved skills, native exclusions and external dependencies without installing")
    selection_options(selection_parser)

    for name in ("install", "upgrade", "rollback"):
        subparser = subparsers.add_parser(name)
        subparser.add_argument("--target", choices=("project", "user"), default="project")
        subparser.add_argument("--project-root")
        if name in {"install", "upgrade"}:
            selection_options(subparser)
            subparser.add_argument("--dry-run", action="store_true")
            subparser.add_argument("--adopt-identical", action="store_true", help="manage exact existing copies after comparing every file")
            subparser.add_argument("--backup-conflicts", action="store_true", help="explicitly replace differing copies after review, retaining a recoverable backup")
            subparser.add_argument("--link", action="store_true", help="development-only symlink install")
            subparser.add_argument("--external-only", action="store_true", help="install only selected external skills; retained by subsequent upgrades")
            subparser.add_argument("--convert-external-only", action="store_true",
                                   help="convert a full managed installation to external-only: back up and remove the managed toolkit skills (for a native plugin plus managed extras)")
            subparser.add_argument("--skip-external", action="store_true", help="explicit offline/vendor-only install; skip automatic external skill provisioning")
        else:
            subparser.add_argument("--harness")

    package_parser = subparsers.add_parser("package", help="build portable and Codex release archives")
    package_parser.add_argument("--output")
    package_parser.add_argument("--include-source", action="append", default=[], metavar="PATH",
                                help="include one explicitly selected new source file; repeat as needed")
    package_parser.add_argument("--trust-unversioned-source", action="store_true",
                                help="explicitly trust all eligible files in a source tree without Git metadata")
    selection_options(package_parser)
    resources_parser = subparsers.add_parser("resources", help="import the complete optional OpenDesign library from pinned local Git objects")
    resources_parser.add_argument("--source", required=True)
    resources_parser.add_argument("--destination", required=True)
    resources_parser.add_argument("--dry-run", action="store_true")
    resources_parser.add_argument("--backup-conflicts", action="store_true")
    return parser


COMMANDS = {
    "inventory": command_inventory,
    "lock": command_lock,
    "verify": command_verify,
    "doctor": command_doctor,
    "select": command_select,
    "resources": command_resources,
    "install": command_install,
    "upgrade": command_upgrade,
    "rollback": command_rollback,
    "package": command_package,
}


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return COMMANDS[args.command](args)
    except (ToolkitError, OSError, tarfile.TarError, subprocess.TimeoutExpired) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
