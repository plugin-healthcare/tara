"""Offline starter workflows from the perspective of a project maintainer."""

import json

import pytest
from typer.testing import CliRunner

from tara.cli import app

runner = CliRunner()


def test_browse_outside_a_project(repo):
    result = runner.invoke(app, ["browse", "spec-driven", "--kind", "tool"])
    assert result.exit_code == 0, result.output
    assert "https://openspec.dev/" in result.output
    assert "Browse only" in result.output
    assert list(repo.iterdir()) == []


def test_scan_project_environment_without_imports_or_writes(repo):
    site = repo / ".venv/lib/python3.12/site-packages"
    for package in ("duckdb", "polars"):
        meta = site / f"{package}-1.0.dist-info"
        meta.mkdir(parents=True)
        (meta / "METADATA").write_text(f"Name: {package}\nVersion: 1.0\n")
    (repo / ".mcp.json").write_text(json.dumps({"mcpServers": {"polars": {}}}))
    existing = repo / ".agents/skills/query"
    existing.mkdir(parents=True)
    (existing / "SKILL.md").write_text("Project-owned query helper")
    before = set(repo.rglob("*"))
    result = runner.invoke(app, ["scan"])
    assert result.exit_code == 0, result.output
    assert "duckdb: consider skill/duckdb" in result.output
    assert "polars: mcp/polars already configured" in result.output
    assert "present locally: .agents/skills/query" in result.output
    assert set(repo.rglob("*")) == before


def test_scan_reports_invalid_config_without_echoing_values(repo):
    (repo / ".venv").mkdir()
    (repo / ".mcp.json").write_text('{"mcpServers": "private-value"}')
    result = runner.invoke(app, ["scan"])
    assert result.exit_code == 1
    assert "mcpServers" in result.output
    assert "private-value" not in result.output


def test_scan_identifies_local_mcp_selection(repo):
    (repo / ".venv/Lib/site-packages/polars-1.dist-info").mkdir(parents=True)
    (repo / ".tara").mkdir()
    (repo / ".tara/mcp.local.json").write_text('{"servers":{"polars":{}}}')
    result = runner.invoke(app, ["scan"])
    assert result.exit_code == 0, result.output
    assert "polars: mcp/polars selected in .tara/mcp.local.json" in result.output


def test_scan_refuses_external_environment(repo):
    external = repo / "other-env"
    external.mkdir()
    (repo / ".venv").symlink_to(external, target_is_directory=True)
    result = runner.invoke(app, ["scan"])
    assert result.exit_code == 1
    assert "linked .venv" in result.output


def test_standalone_ci_check_carries_its_reference(repo):
    from tara.core import data_path

    result = runner.invoke(app, ["skill", "copy", "check-ci", "--target", "shared"])
    assert result.exit_code == 0, result.output
    copied = repo / ".agents/skills/check-ci/references/ci-github.yml"
    assert copied.read_bytes() == (data_path() / "templates/ci-github.yml").read_bytes()


def test_missing_reference_does_not_publish_partial_skill(repo, monkeypatch):
    from tara import catalog

    monkeypatch.setitem(catalog._REFERENCE_TEMPLATES, "check-ci", ("missing.yml",))
    result = runner.invoke(app, ["skill", "copy", "check-ci", "--target", "shared"])
    assert result.exit_code != 0
    assert not (repo / ".agents/skills/check-ci").exists()


def test_migration_install_preserves_legacy_selections(repo):
    pins = repo / ".tara/skills.lock"
    pins.parent.mkdir()
    pins.write_text('# Project pin\n[skills.tdd]\ncommit = "abcdef"\n')
    rules = repo / "CLAUDE.md"
    rules.write_text("Run make test-offline.\n")
    args = ["skill", "copy", "migrating-tara", "--target", "claude"]
    result = runner.invoke(app, [*args, "--dry-run"])
    assert result.exit_code == 0, result.output
    assert not (repo / ".claude").exists()
    result = runner.invoke(app, args)
    assert result.exit_code == 0, result.output
    skill = repo / ".claude/skills/migrating-tara/SKILL.md"
    assert skill.is_file()
    skill.write_text("Team edition\n")
    result = runner.invoke(app, args)
    assert "skipped" in result.output
    assert skill.read_text() == "Team edition\n"
    assert rules.read_text() == "Run make test-offline.\n"
    assert pins.read_text() == '# Project pin\n[skills.tdd]\ncommit = "abcdef"\n'
    assert {p.name for p in repo.iterdir()} == {".tara", ".claude", "CLAUDE.md"}


@pytest.mark.parametrize("dangling", [False, True])
def test_copy_refuses_linked_target_parent(repo, dangling):
    outside = repo / "elsewhere"
    if not dangling:
        outside.mkdir()
    (repo / ".claude").symlink_to(outside, target_is_directory=True)
    result = runner.invoke(
        app, ["skill", "copy", "migrating-tara", "--target", "claude"]
    )
    assert "skipped" in result.output
    assert not (outside / "skills").exists()
    assert result.exit_code != 0
