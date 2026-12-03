# Skills in tara

Skills are reference files Copilot loads on demand, stored as `.github/skills/<name>/SKILL.md` (plus optional `references/` and `assets/`).
Tara fetches them from git, pins them in `.tara/skills.lock`, and records them in `.tara/skills.toml`.

## Installing

For an existing Tara setup, select `migrating-tara` in `tara add` or [read the migration steps](../src/tara/data/catalog/skills/migrating-tara/SKILL.md) without installing the skill.

## Try a starter skill without setup

Use the [offline catalog](starter-catalog.md) to choose one task.
For example, to review a Claude project's instructions without running `tara init`:

```bash
tara browse repo-advisor
tara skill copy repo-advisor --target claude --dry-run
tara skill copy repo-advisor --target claude
```

Ask the harness to use `repo-advisor` to find duplicated rules.
The copy command skips existing destinations and symlinks.
Choose `shared` for `.agents/skills`, `claude` for `.claude/skills`, or `copilot` for `.github/skills` according to the reader's discovery rules.
Tara copies only the selected bundled skill; the command does not register it for updates.

Use `tara scan` from the project root to list local skills and package matches from wheel installations in `.venv`.
It does not inspect a global environment, import project code, contact a registry or start an MCP server.
An installed package is a reason to consider a skill, not evidence that a corresponding server is running.

For TDD, use the linked upstream skill with one agreed criterion, from an OpenSpec scenario or plain text.
For example: given an unsupported environment, when a deployment is requested, report an error before invoking the deployer.
Write a test with a recording deployer, observe it fail on the original code, then make it pass before refactoring.

## Install upstream skills

The existing upstream installer can replace a same-named skill directory.
Check for local edits and name conflicts before using it in an existing project.
Only `tara skill copy` guarantees that it skips an existing bundled-skill destination.

Skills are grouped into themes in the `tara init` / `tara add` picker: pick a theme and all of its skills install at once.
You can also install directly:

```bash
tara skill add query      # one skill from the index
tara skill add duckdb      # a theme (all DuckDB skills at once)
tara skill add streamlit   # the official Streamlit skill
tara skill add https://github.com/org/repo --path skills/foo --ref main
```

Manage installed skills:

```bash
tara skill list            # installed skills (--all also shows themes)
tara skill update [name]   # re-fetch one or all to the latest commit
tara skill remove <name>   # delete from disk and the manifest
```

## Themes in the index

- `duckdb` (from [duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills)): every official DuckDB skill (`query`, `read-file`, `attach-db`, `convert-file`, `s3-explore`, `spatial`, and so on).
- `streamlit` (from [streamlit/agent-skills](https://github.com/streamlit/agent-skills)): building, styling, and deploying Streamlit apps.
- `dagster` (from [dagster-io/skills](https://github.com/dagster-io/skills)): `dagster-expert` (Dagster and the `dg` CLI) and `dignified-python` (opinionated production Python standards).
- `agent-tooling` (from [anthropics/skills](https://github.com/anthropics/skills)): `skill-creator` and `mcp-builder`.
- `developing` (from [anthropics/skills](https://github.com/anthropics/skills)): `webapp-testing` (Playwright-driven web app testing).
- `likec4` (from [likec4/likec4](https://github.com/likec4/likec4)): `likec4-dsl` reference for `.c4`/`.likec4` files.
- `gh-stack` (from [github/gh-stack](https://github.com/github/gh-stack)): `gh-stack` skill for creating, viewing, and managing stacked pull requests with the `gh stack` CLI.

## Sets

A theme is a set: it bundles every skill under a directory so you install them in one go.
`tara skill add duckdb` clones the repo once and installs all its skills (minus the Claude-Code-only `read-memories`), recording each one individually so `skill list`, `update`, and `remove` still work per-skill.
See the sets at the bottom of `tara skill list --all`.

## Libraries without a skill

Not every popular library has an official skill.
FastAPI, Pydantic, and Polars ship no official `SKILL.md`.
Polars is covered through its MCP server, and Pydantic through the `docs` MCP server (its `llms.txt`).
Add your own to `.tara/skills.toml` (or the index) any time.

## Discovering skills from installed packages

`tara sync` scans installed packages for `SKILL.md` files bundled under the library-skills convention and copies them into `.github/skills/`.
For packages with a known theme in the index it fetches those, and for the rest (with `--docs`, on by default) it probes PyPI for an `llms.txt` and wires it into the `docs` MCP server.
