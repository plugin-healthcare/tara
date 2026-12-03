# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Initial setup skips existing Copilot instructions and MCP configuration and reports their paths.

### Added

- An optional `migrating-tara` skill guides upgrades while preserving project edits and pinned skills.
- `tara browse` lists offline recommendations, `tara scan` inspects local package evidence, and `tara skill copy` installs one bundled skill without project setup.
- Optional repo, CI and Python setup advisors report findings without changing the project.
- A `markdown-wrap` pre-commit hook (`tara.markdown_lint`) in the standard `.pre-commit-config.yaml`, failing on hard-wrapped markdown lines. Coding agents and editors default to wrapping prose at a column width like code; this repo's convention is one sentence per source line instead, so the hook catches the wrap before it's committed.

### Changed

- The `markdown.instructions.md` catalog instructions now state the one-sentence-per-line rule explicitly and reference the `markdown-wrap` hook that enforces it.

## [1.0.0] - 2026-07-27

Initial release of Tara, an agentic engineering toolkit that installs and maintains the guardrails your agent reads while you code (Copilot-first, with opencode supported).

### Added

- `tara init` to set up a repo: writes `.github/copilot-instructions.md` and `.mcp.json`, then adds selected instructions, skills, agents, and prompts.
- `.tara/config.toml` records the repo's setup state (the selected tool and stack) and holds optional `[standards]` tooling overrides and `[agents]` doc-store options; fresh configs self-document these.
- A git-tracked `.agents/` doc store (`plan/`, `design/`, `review/`, `memory/`), each with an `index.md`, for standardized working docs agents produce; set `[agents] gitignore` in `.tara/config.toml` to keep chosen subfolders local.
- `tara add` and `tara list` to manage bundled artifacts, and `tara sync` to pull in `SKILL.md` files shipped by installed packages (library-skills convention).
- `tara check`: a single gate running lint, format, type-check, tests, and a dependency audit, configurable per repo via `.tara/checks.toml`.
- `tara standards`: opinionated `pyproject.toml` tool tables and a `.pre-commit-config.yaml` baseline (ruff, ty, pytest, uv).
- `tara audit` to flag issues in MCP config and dependencies.
- `tara new` to scaffold ADRs, epics, stories, spikes, and other docs from templates.
- `tara skill`, `tara agent`, and `tara opencode` command groups.
- Bundled guardrails: base and Python instructions, a curated skill catalog, helper agents, and design, implement, refine, integrate, and review prompts.
