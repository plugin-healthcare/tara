"""Offline catalog browsing and project-scoped package recommendations."""

from __future__ import annotations

import json
from pathlib import Path

from tara import catalog, skills
from tara.core import MCP_CONFIG
from tara.sync import normalize_package_name


def browse(query: str, kind: str | None) -> list[str]:
    """Render task matches from packaged records without inspecting a project."""
    entries = [
        (
            "tool",
            "openspec",
            "Spec-driven development with maintained change scenarios. Skip for a one-off acceptance criterion.",
            "Browse only: https://openspec.dev/",
        ),
    ]
    sets = skills.read_sets_index()
    tdd = sets.get("matt-pocock")
    if tdd and tdd.include and "tdd" in tdd.include:
        entries.append(
            (
                "skill",
                "matt-pocock/tdd",
                "Implement one testable behavior at a time. Use with or without a spec tool.",
                f"Browse only: {tdd.repo}/tree/{tdd.ref}/{tdd.path}/tdd",
            )
        )
    for item in catalog.catalog_skills():
        if item.source:
            action = f"`tara skill copy {item.name} --target shared`"
        elif item.name in sets:
            action = f"Upstream collection: {sets[item.name].repo}"
        else:
            action = "See the upstream skill index."
        entries.append(("skill", item.name, item.description, action))
    for item in catalog.catalog_mcp():
        entries.append(("mcp", item.name, item.description, "Select in `tara add`."))
    return [
        f"- **{category}/{name}**: {description} {action}"
        for category, name, description, action in entries
        if (kind is None or category == kind)
        and all(
            word in " ".join((name, description, action)).casefold()
            for word in query.casefold().split()
        )
    ]


def _checked_dir(path: Path) -> bool:
    if path.is_symlink():
        raise ValueError(f"refusing to inspect a linked {path.name}")
    return path.is_dir()


def _installed_names(root: Path) -> set[str]:
    """Read wheel directory names in the project's .venv without loading packages."""
    env = root / ".venv"
    if not _checked_dir(env):
        raise ValueError("no project .venv found; use tara browse for the full catalog")
    names: set[str] = set()
    libraries: list[Path] = []
    if _checked_dir(env / "lib"):
        libraries.extend(p for p in (env / "lib").glob("python*") if _checked_dir(p))
    if _checked_dir(env / "Lib"):
        libraries.append(env / "Lib")
    for lib in libraries:
        site = lib / "site-packages"
        if _checked_dir(site):
            for entry in site.glob("*.dist-info"):
                if not entry.is_symlink() and entry.is_dir():
                    names.add(normalize_package_name(entry.stem.rsplit("-", 1)[0]))
    return names


def _local_skills(root: Path) -> list[str]:
    lines: list[str] = []
    for target in catalog.SkillTarget:
        folder = root / target.directory
        if not _checked_dir(folder.parent) or not _checked_dir(folder):
            continue
        for path in sorted(folder.iterdir()):
            rel = path.relative_to(root)
            if path.is_symlink():
                lines.append(f"linked locally (not inspected): {rel}")
            elif path.is_dir():
                skill = path / "SKILL.md"
                if not skill.is_symlink() and skill.is_file():
                    lines.append(f"present locally: {rel}")
    return lines


def _server_names(root: Path, rel: Path) -> set[str]:
    path = root / rel
    if path.parent.is_symlink() or path.is_symlink():
        raise ValueError(f"refusing to inspect a linked {rel}")
    if not path.exists():
        return set()
    data = json.loads(path.read_text())
    if isinstance(data, dict):
        names = data.get("mcpServers", data.get("servers", {}))
        if isinstance(names, dict):
            return {key for key in names if isinstance(key, str)}
    raise ValueError(
        f"{rel} must contain an object with a mcpServers or servers object"
    )


def scan(root: Path) -> list[str]:
    """Suggest catalog items from installed wheels and identify configured servers."""
    installed = _installed_names(root)
    result = _local_skills(root)
    for name, theme in skills.read_sets_index().items():
        for package in sorted(
            installed.intersection(map(normalize_package_name, theme.packages))
        ):
            result.append(f"{package}: consider skill/{name}")
    configured = _server_names(root, MCP_CONFIG)
    local_config = Path(".tara/mcp.local.json")
    selected = _server_names(root, local_config)
    for package, server in catalog.mcp_package_matches(installed):
        if server in configured:
            result.append(f"{package}: mcp/{server} already configured")
        elif server in selected:
            result.append(f"{package}: mcp/{server} selected in {local_config}")
        else:
            result.append(f"{package}: consider mcp/{server}")
    return result
