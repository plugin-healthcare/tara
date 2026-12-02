# Scale Tara down to a DevOps starter pack

Status: proposed for maintainer review.

## Implementation order and release gates

The [design](../design/202612021210_portable-devops-catalog.md) defines R1–R10.
Use the [qualification runbook](../runbooks/qualify-portable-starter.md) for evidence and stop conditions.

| Increment | Depends on | Implementation scope | Exit gate |
| --- | --- | --- | --- |
| 0. Establish the baseline | None | Compare `main` and #17 for `core.py`, `cli.py`, catalog ownership and native discovery. Preserve local document and Yoda edits independently. | Reproduce each proposed safety fix on `main` with a failing regression test; list what to port, supersede or leave unchanged. No bulk merge. |
| 1. Publish one catalog view | Baseline | Adapt `catalog.py`, `data/skills/index.toml` and `data/mcp/catalog.toml`; render public Markdown and the local task picker from the same records. | R1–R2 pass offline; recommended links cannot trigger installation. |
| 2. Offer read-only discovery | Catalog IDs | Separate metadata inspection from mutation in `sync.py` and its CLI callers; add fixtures for missing, installed and conflicting entries. | R3 passes with network and writes disabled; legacy `sync` remains covered. |
| 3. Deliver a file-based starter | Baseline and catalog IDs | Scope changes to `skills.py`, `catalog.py`, `generate.py` and the selected installer path; reuse existing manifests and ownership checks. | R4 and R9 pass in fresh and legacy repos, with no writes on preview and no diff on the second install. |
| 4. Qualify practices and hand-off | File delivery | Exercise the bundled checks, upstream TDD helper, OpenSpec example, Yoda behavior and working-doc guide. | R5–R8 pass in fixtures; publish interactive evidence only for clients actually exercised. |
| 5. Spike Skills over MCP | One versioned skill and template | Expose `check-ci` locally over the official extension; do not add server dependencies to default setup. | Compare behavior against the file baseline using R10; defer production hosting if a second target client cannot load the same revision. |
| 6. Release the proven subset | Passing gates for selected features | Update guides, runnable example and changelog; keep current configurations and command names working. | `tara check` passes; maintainer reviews compatibility evidence and separately approves any default change. |

Tara should offer DevOps templates and helpers that a team can load individually into the coding tools it already uses.
Make the curated catalog available to people who want a recommendation without adopting Tara.
The first release should reduce what a new user has to learn without changing what existing installations do.
Vivek Trivedy's [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) explains how a harness gives a model tools, state and an execution environment.
For Tara, this sets a scope boundary: a helper can tell the agent which test result to look for, while the chosen harness runs the test under the project's existing permissions.
Leave model selection, sandboxing, session state and agent orchestration to that harness.

## Portability contract

Publish templates and rules as Markdown and package reusable skills using the [Agent Skills specification](https://agentskills.io/specification).
Keep harness-specific paths, commands and tool names out of the shared instructions.
Document discovery separately because a shared file format does not guarantee that each harness loads it automatically.
For live catalog access, offer read-only MCP resources; for native skill discovery, trial the [Skills over MCP extension](https://modelcontextprotocol.io/extensions/skills/overview).
The local files remain usable without MCP, OpenSpec or a particular CLI.
For the first compatibility check, load the same TDD skill in a Claude-only repo without generating any Copilot files.

## Current state and first fixes

The checkout already ships story, bug, ADR, runbook, post-mortem and CI templates under `src/tara/data/templates/`, a `tara new` command, and a catalog of prompts, skills and scoped rules.
The coupling is in setup: `init` in `src/tara/cli.py` writes Copilot instructions, MCP configuration and working docs before artifact selection, and applies Python standards by default.
`normalize_integrations` in `src/tara/core.py` always includes Copilot; the configured targets are Copilot, Claude Code and opencode, with no Vibe target.
The Claude Code and opencode generators mirror skills from `.github/skills/`.
These findings describe the `feat/claude-code-support` branch; confirm each issue on `main` before porting a fix.

Address the existing write risk first: `write_instructions` and `write_mcp` call `_write`, which replaces the target without checking ownership.
Start with a failing test that runs setup against a repository with existing instructions and MCP servers and expects both files to survive unchanged.
Keep unrelated audit, hook and orchestration work outside this release.

## 1. Agree on the contents

Pilot an optional read-only repo advisor on Tara's own agent files, instructions, skills and documentation.
Use ASD-STE100 as a plain-language guide: give each instruction one clear action and use the same term for the same thing.
Flag a passage for removal if cutting it would leave the reader able to choose, perform and verify the task safely.
Report up to three cuts with file references, starting with repeated text loaded on every task.
Keep necessary conditions, warnings and examples even when they take more words.

Use one short shared rule: agree on observable acceptance criteria before changing behavior, then implement one criterion at a time with a failing test, a passing test and a refactor.
Use [OpenSpec](https://openspec.dev/) as the proposed spec layer for teams looking for an alternative to Spec Kit or openGSD.
Let OpenSpec own the specification format, change lifecycle and its harness integrations.
Tara contributes an on-demand TDD helper that takes an agreed scenario as input and works with the team's existing test runner.
Use an ordinary OpenSpec scenario as the worked example rather than maintaining a second spec template.
Keep the TDD helper usable with a plain acceptance criterion when a team does not choose OpenSpec.
Reuse useful content from the existing plan, implement and review prompts instead of requiring a separate prompt or agent for each step.

Curate each helper around a known practice that solves a specific engineering problem.
Prefer original accounts from practitioners, including engineering blogs that show a worked example and explain the trade-offs.
Link to the relevant article, credit its author, and distinguish the source's advice from choices Tara makes for the template.
Write the helper in Tara's own words and include an example and a condition where the practice would add little value.
For example, the OpenSpec scenario could turn “reject unsafe deployments” into an observable criterion: an unknown environment produces an error before any deployment starts.
In [Gergely Orosz's interview with Titus Winters](https://newsletter.pragmaticengineer.com/p/software-engineering-at-google-and), Winters describes migrating callers while the old and new APIs coexisted.
Apply that idea to Tara itself: exercise the standalone helper path alongside the existing setup and keep a compatibility test for existing users.
This is a reason for a rollout decision, not a reason to add another mandatory skill.
In [eXtreme Programming, Revisited](https://impatientprogramming.org/xp-revisited/), Obie Fernandez argues for short feedback loops and warns against generating plans that nobody reads.
Apply that to the first example: review one OpenSpec scenario with the developer, turn it into a failing acceptance test, and show the result before expanding the spec.
Keep the reading optional so a developer can use the template immediately and follow the source when they want the reasoning.

Keep team-authored skills and rules selectable alongside the pack.
Leave Python tooling, MCP servers, hooks, personas, working-doc scaffolding and the check gate out of the starter install.
Offer Python and uv setup through the existing `structuring-python-packages` skill when someone creates a package or adopts uv.
Link to uv's installation guide if uv is missing and let `uv init` scaffold new packages.
Reuse Tara's `pyproject-tools.toml` and `pre-commit-config.yaml` templates instead of copying configuration into the skill.
For an existing package, preview missing settings and conflicts before applying selected changes; appending the full TOML template can duplicate tables.
Verify that a second run produces no diff and that a project with custom Ruff settings keeps them.
Keep only ongoing conventions, such as the project's test command, in project instructions.
Keep existing commands available and defer new orchestration features.

## 2. Prove discovery before building adapters

Use the same rule and skill in a disposable repo with GitHub Copilot, Claude Code and Mistral Vibe.
The [OpenSpec support matrix](https://openspec.dev/docs/supported-tools) lists all three, so test its project-scoped setup before considering any Tara adapter.
In a repo that already uses OpenSpec, load only the Tara helper and verify that no existing spec, config or skill changes.
Record where each product reads project rules and skills, how a developer invokes a skill, and what happens when project instructions already exist.
Verify discovery in the actual tool before claiming support.
Use a shared file directly where supported and add a tool-specific entry point only where required.
Keep existing opencode support intact.

## 3. Make the catalog browsable before setup

Publish a Markdown list that people can browse on the web without installing Tara.
Generate it from the same catalog entries as the CLI picker, starting with the existing skill index and MCP catalog.
Let people search by task and filter by kind so a search for spec-driven development can return OpenSpec, a TDD helper and a practitioner article as distinct choices.
For each entry, give the upstream link, the problem it solves, why the maintainers recommend it and when to skip it.
Distinguish entries that Tara can install from tools and reading that it only recommends.
Keep browsing read-only and available outside a repository.
Offer an optional project scan that matches installed packages to relevant skills and MCP servers.
Show the match explicitly, for example “DuckDB is installed in this project,” and distinguish installed tools from available recommendations.
Scanning must not fetch skills, start servers or change configuration until the user selects an action.
For beginners, show a task, a reason to use the recommendation and a first step.
For experienced users, show the upstream source, prerequisites, version and direct command without requiring the guided steps.
Use the optional Matt Pocock set alongside existing DuckDB, Dagster and Anthropic entries before adding more sources.
The first acceptance case is a developer finding OpenSpec and opening its documentation without initializing a project, installing a dependency or writing a file.
If an MCP interface is added later, have it read the same catalog.

## 4. Ship one opt-in install path

First demonstrate loading one template or helper without running `tara init`.
Reuse `tara new` for documents and the existing catalog for helpers where possible.
Treat `tara init --preset devops` as an optional convenience only after individual loading works.
Ask which tools to target, show what will be installed, then write only the selected artifacts.
Reference external skills at pinned revisions and leave team-owned files untouched.
Report conflicts with the exact path and let the user decide how to integrate them.
Keep plain `tara init` and existing `rebuild` behavior unchanged for existing configurations.

Write acceptance tests first for a fresh repo, a repo with team rules and a custom skill, and a repo with an existing Tara configuration.
A second install must produce no diff, and restoring a starter configuration must not install excluded extras.

## 5. Show how to use the starter

Lead the quick start with a single worked example: specify that a deployment check rejects an unknown environment, watch the acceptance test fail for that reason, then implement the rejection and rerun the test.
Run the same example with each supported tool and confirm it finds the shared guidance without needing another tool's setup.
Move advanced setup out of the quick start once the example works.
Decide separately whether to change the default for fresh repositories; no command removal or automatic migration is needed for this release.
