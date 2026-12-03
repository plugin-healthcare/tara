"""The catalog: bundled agents/prompts/instructions plus indexed skills.

Drives the interactive ``tara init`` / ``tara add`` selection. Skills are
fetched from git via :mod:`tara.skills`; agents, prompts, and scoped
instructions are copied from package data into the repo's ``.github/``.
"""

from __future__ import annotations

import os
import shutil
import tempfile
import tomllib
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

from tara import skills
from tara.core import add_mcp_server, data_path, repo_root

GITHUB = Path(".github")


@dataclass
class CatalogItem:
    """One offerable catalog artifact (skill, agent, prompt, instructions, or MCP)."""

    name: str
    kind: str  # skill | agent | prompt | instructions | mcp
    description: str
    source: Path | None = None  # package-data path for bundled items
    is_set: bool = False  # skill themes that install a bundle of skills
    checked: bool = False  # pre-selected in the picker (e.g. default MCP servers)


# ── Discovery ─────────────────────────────────────────────────────────────────


def _first_paragraph(text: str) -> str:
    from tara.audit import parse_frontmatter

    fm, body = parse_frontmatter(text)
    if fm.get("description"):
        return fm["description"]
    for line in body.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    return ""


def _bundled(kind: str, folder: str, pattern: str) -> list[CatalogItem]:
    base = data_path() / "catalog" / folder
    if not base.is_dir():
        return []
    items: list[CatalogItem] = []
    for path in sorted(base.glob(pattern)):
        rel = path.relative_to(base)
        items.append(
            CatalogItem(
                name=str(rel),
                kind=kind,
                description=_first_paragraph(path.read_text()),
                source=path,
            )
        )
    return items


def _bundled_skills() -> list[CatalogItem]:
    """Skills shipped as package data under ``data/catalog/skills/<name>/``.

    Each is a folder holding a ``SKILL.md``; the folder name is the skill name.
    These have no upstream git source, so they carry a ``source`` path and are
    installed by copying the tree (not tracked in the manifest).
    """
    base = data_path() / "catalog" / "skills"
    if not base.is_dir():
        return []
    items: list[CatalogItem] = []
    for skill_md in sorted(base.glob("*/SKILL.md")):
        folder = skill_md.parent
        items.append(
            CatalogItem(
                name=folder.name,
                kind="skill",
                description=_first_paragraph(skill_md.read_text()),
                source=folder,
            )
        )
    return items


def catalog_skills() -> list[CatalogItem]:
    """Skill themes offered in the picker, one entry per theme (set).

    Selecting a theme installs all of its skills. Tara's own bundled skills
    (package data, copied in) are listed first, then any loose ``[skills.*]``
    index entries not covered by a theme are appended as individual items.
    """
    items: list[CatalogItem] = _bundled_skills()
    seen = {it.name for it in items}

    for name, sset in skills.read_sets_index().items():
        items.append(
            CatalogItem(
                name=name, kind="skill", description=sset.description, is_set=True
            )
        )

    index = data_path() / "skills" / "index.toml"
    if index.exists():
        loose = tomllib.loads(index.read_text()).get("skills", {})
        for name, entry in loose.items():
            if name in seen:
                continue
            items.append(
                CatalogItem(
                    name=name,
                    kind="skill",
                    description=entry.get("description", ""),
                )
            )
    return items


def _mcp_catalog_raw() -> dict:
    path = data_path() / "mcp" / "catalog.toml"
    if not path.exists():
        return {}
    return tomllib.loads(path.read_text()).get("servers", {})


def _is_remote(config: dict) -> bool:
    """True for http endpoints whose request payload leaves the machine."""
    return "url" in config or config.get("type") == "http"


def catalog_mcp() -> list[CatalogItem]:
    """Optional MCP servers offered in the picker, one entry per server.

    Each description is prefixed with where the server runs and whether data
    leaves the machine: ``[local]`` (stdio subprocess, files stay on disk) or
    ``[remote]`` (http endpoint, queries go to a third party).
    """
    items: list[CatalogItem] = []
    for name, entry in _mcp_catalog_raw().items():
        config = entry.get("config", {})
        tag = "[remote]" if _is_remote(config) else "[local]"
        description = f"{tag} {entry.get('description', '')}".strip()
        items.append(
            CatalogItem(
                name=name,
                kind="mcp",
                description=description,
                checked=bool(entry.get("default", False)),
            )
        )
    return items


def mcp_package_matches(packages: set[str]) -> list[tuple[str, str]]:
    """Return explicit package-to-server recommendations from the catalog."""
    return [
        (package, name)
        for name, entry in _mcp_catalog_raw().items()
        for package in entry.get("packages", [])
        if package in packages
    ]


def catalog(kinds: list[str]) -> dict[str, list[CatalogItem]]:
    """Collect catalog items for each requested kind, keyed by kind."""
    out: dict[str, list[CatalogItem]] = {}
    if "skills" in kinds:
        out["skills"] = catalog_skills()
    if "agents" in kinds:
        out["agents"] = _bundled("agent", "agents", "*.agent.md")
    if "prompts" in kinds:
        out["prompts"] = _bundled("prompt", "prompts", "**/*.prompt.md")
    if "instructions" in kinds:
        out["instructions"] = _bundled(
            "instructions", "instructions", "*.instructions.md"
        )
    if "mcp" in kinds:
        out["mcp"] = catalog_mcp()
    return out


def find_agent(name: str) -> CatalogItem | None:
    """Resolve a catalog agent by short name ('yoda') or filename ('yoda.agent.md')."""
    filename = name if name.endswith(".agent.md") else f"{name}.agent.md"
    return next(
        (it for it in catalog(["agents"])["agents"] if it.name == filename), None
    )


# ── Install ───────────────────────────────────────────────────────────────────

_DEST = {
    "agent": GITHUB / "agents",
    "prompt": GITHUB / "prompts",
    "instructions": GITHUB / "instructions",
}

_REFERENCE_TEMPLATES = {
    "check-ci": ("templates/ci-github.yml",),
    "check-py-env": (
        "standards/python/pyproject-tools.toml",
        "standards/python/pre-commit-config.yaml",
    ),
}


class SkillTarget(StrEnum):
    """Project directories available for an explicit file copy."""

    shared = "shared"
    claude = "claude"
    copilot = "copilot"

    @property
    def directory(self) -> Path:
        """Return the target directory relative to the project root."""
        return {
            self.shared: Path(".agents/skills"),
            self.claude: Path(".claude/skills"),
            self.copilot: skills.SKILLS_DIR,
        }[self]


def copy_bundled_skill(
    item: CatalogItem, target: SkillTarget, dry_run: bool = False
) -> str:
    """Copy one bundled directory without replacing existing project files."""
    if item.source is None or item.kind != "skill":
        raise ValueError(f"{item.name} is not a bundled skill")
    root = repo_root()
    rel = target.directory / item.name
    dest = root / rel
    for component in (*reversed(rel.parents), rel):
        path = root / component
        if path.is_symlink():
            raise skills.SkillError(f"skipped {rel} (symlink at {component})")
        if path.exists() and not path.is_dir():
            raise skills.SkillError(f"skipped {rel} ({component} is not a directory)")
        if component == rel and path.exists():
            if not (path / "SKILL.md").is_file() or (path / "SKILL.md").is_symlink():
                raise skills.SkillError(f"skipped {rel} (no regular skill file)")
            return f"  skipped {rel} (already exists: {component})"
    if dry_run:
        return f"  [dry-run] copy bundled {item.name} to {rel}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as scratch:
        payload = Path(scratch) / "payload"
        shutil.copytree(item.source, payload, ignore=shutil.ignore_patterns(".git"))
        for template in _REFERENCE_TEMPLATES.get(item.name, ()):
            source = data_path() / template
            references = payload / "references"
            references.mkdir(exist_ok=True)
            with (references / source.name).open("xb") as stream:
                stream.write(source.read_bytes())
        # Windows rename refuses existing targets; POSIX needs an exclusive reservation.
        if os.name == "posix":
            dest.mkdir()
        payload.rename(dest)
    return f"  skill   {rel} (bundled)"


def install_item(item: CatalogItem) -> str:
    """Install one catalog item into the repo. Returns a status line."""
    if item.kind == "skill":
        if item.source is not None:  # bundled skill: copy the tree, no manifest entry
            return copy_bundled_skill(item, SkillTarget.copilot)
        if item.is_set:
            installed = skills.add_set(item.name)
            names = ", ".join(s.name for s, _ in installed)
            return f"  theme   {item.name} ({len(installed)} skills: {names})"
        source, commit = skills.add(item.name)
        return f"  skill   {source.name} @ {commit[:12]}"

    if item.kind == "mcp":
        entry = _mcp_catalog_raw().get(item.name)
        if entry is None:
            raise ValueError(f"unknown MCP server '{item.name}'")
        config = entry.get("config", {})
        line = add_mcp_server(item.name, config)
        # Opt-in remote servers send the model's tool-call arguments to a
        # third party. The curated defaults (Copilot-hosted github, local git)
        # stay within the trust boundary, so only warn for the rest.
        if _is_remote(config) and not entry.get("default", False):
            line += (
                f"\n  \u26a0 {item.name} is a remote server: the model composes "
                "the request, so your queries (and any data, schema, or code it "
                "embeds) are sent to a third party. Enable only for non-sensitive "
                "work (see docs/mcp.md)."
            )
        return line

    assert item.source is not None
    dest = repo_root() / _DEST[item.kind] / item.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(item.source, dest)
    return f"  {item.kind:7s} {item.name}"
