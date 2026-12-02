# Design: a portable DevOps catalog

Status: proposed for maintainer review, 2026-12-02.
Use the [implementation plan](../plan/202612021103_devops-starter-pack.md) to sequence changes and the [qualification runbook](../runbooks/qualify-portable-starter.md) to decide what Tara can claim to support.

## Decision and alternatives

Tara helps a developer choose a practice, understand why it applies and use it in the harness they already have.
Keep one versioned catalog with a human-readable guide, a local picker and an optional read-only MCP delivery path.
Start with files because they work offline after installation, appear in a diff and can be used without a Tara process.
Prototype Skills over MCP early with the same files: it can remove per-client installation work without forcing teams to run a service.

| Alternative | Benefit | Decision |
| --- | --- | --- |
| Generate every integration from Copilot files | Preserves current installations. | Maintain compatibility for existing projects; do not make a new Claude, Pi or Vibe project adopt Copilot. |
| Make Tara an MCP server only | One catalog connection can serve many clients. | Do not require it: support for MCP tools does not imply support for skill discovery, and the server would become an availability dependency. |
| Ship only a list of links | Easy to browse and maintain. | Provide this view, but also meet the need to identify relevant local packages and install selected skills reproducibly. |
| Build an agent runtime | Full control over planning, tools and memory. | Out of scope: use the harness for execution, approvals, credentials, delegation and session recovery. |

## Requirements and acceptance evidence

| ID | Requirement | Acceptance evidence |
| --- | --- | --- |
| R1 | Let beginners browse by task and experienced users filter by kind or source without running setup. | Find a spec tool and a TDD skill from the public guide; obtain the same entry IDs from the local catalog outside a repository. |
| R2 | Distinguish Tara content, team-owned content and upstream recommendations. | Show why each item is useful, when to skip it, its source and whether it is installable; installing an optional external skill records its resolved revision without vendoring it into Tara. |
| R3 | Recommend skills and MCP servers from project evidence without side effects. | In a fixture with DuckDB installed, report the matching package, recommendations and existing installations separately; browsing and scanning write nothing, make no network requests and start no server. |
| R4 | Let teams select individual artifacts without adopting an entire stack. | A Claude-only install writes no Copilot setup, MCP configuration, working-doc folders or Python tooling; repeating the install yields no diff. |
| R5 | Make SDD and TDD usable independently of the harness. | Use one agreed OpenSpec scenario to produce a failing behavior test, passing implementation and refactor; repeat with a plain acceptance criterion and no OpenSpec dependency. |
| R6 | Compare Python and CI against the shipped templates without applying changes. | `check-py-env` preserves custom Ruff settings; `check-ci` accepts equivalent checks, distinguishes unknown from missing and launches no workflow. |
| R7 | Preserve the difference between mentoring and delegation. | Yoda asks for a prediction or suggests one action, waits, then responds to the learner's attempt; claim read-only enforcement only for a native profile tested without write-capable tools. |
| R8 | Support hand-off across people and harnesses without exporting private history. | A second reader can identify the decision, evidence and next action from a linked project record or the relevant `.agents/` index without access to the first session. |
| R9 | Keep existing users' files, commands and selections intact. | Exercise legacy configuration, dry-run, rebuild, edited generated content, name collisions and links to external directories; report conflicts without overwriting or deleting anything. |
| R10 | Make transport and client support claims independently verifiable. | Record the client version, source, discovery result, invocation and observed behavior; a documented capability or generated file alone cannot earn a tested label. |

## Catalog and delivery boundaries

Use the existing skill index, MCP catalog and bundled template directories as inputs to a normalized catalog view.
Do not migrate existing manifests merely to add descriptive metadata.
Each entry needs a stable ID, kind, task tags, short recommendation, limitation, upstream or bundled source, prerequisites and supported actions.
For example, `matt-pocock/tdd` could identify a referenced skill; an OpenSpec entry would point to upstream setup rather than installing anything.
Keep recommendations optional and use the existing lockfile mechanism for selected upstream revisions.
Keep skill prose direct, use consistent technical terms and remove sentences that change no action, condition, warning or decision.
Use ASD-STE100 as a readability guide without imposing a word cap or claiming formal compliance.

The scanner reads local package metadata and configured server names; it does not import packages or examine credential values.
Keep project discovery as the default scope and require explicit selection before inspecting personal directories.
Treat a cache hit as evidence of presence only, never as proof that a plugin is enabled.
Return a reason for each match, deduplicate by catalog ID and distinguish installed, recommended and unknown states.
Keep the scanner separate from existing `sync` behavior, which can fetch or write files.

The installer resolves a selection into a preview of sources, targets, versions and conflicts.
Prefer a shared `SKILL.md` directory and only add a client-specific entry point where native discovery requires one.
Preview and skip a destination whose ownership cannot be established, including broken links and user edits.
Do not rewrite user configuration to enforce Tara preferences.
Treat external scripts and MCP launch commands as executable code that requires separate approval.

For the MCP trial, serve one immutable revision of `check-ci` with its reference template.
Use the [Skills over MCP extension](https://modelcontextprotocol.io/extensions/skills/overview) for native skill discovery; an ordinary resource or prompt is not a substitute.
Expose only files declared in the manifest and verify the specified sizes and digests.
Exclude project scanning, credentials, command execution and repository writes from the server.
Keep the same local skill usable when the server is unavailable or the client lacks the extension.
Defer hosting, authentication and service operations until the local trial demonstrates a benefit for at least two target clients.

## Harness and document contracts

The [source-linked harness guide](../../docs/portable-agent-setup.md) distinguishes the shared formats from each client's discovery paths, command names, role profiles and permissions.
`AGENTS.md` provides project guidance, `SKILL.md` describes an on-demand task, and neither grants or denies tool access.
OpenSpec owns its own scenarios and change lifecycle; Tara should neither copy its records nor require its installation.
If an accepted plan or review already has a durable team location, link to it.
When no existing record fits, a short hand-off is enough.
Recommend `.agents/` as the shared location for teams without an established convention so people and harnesses know where to search.
Use the [folder for the document type](../../docs/agent-working-docs.md#folders-and-the-flow-of-a-change) and link related documents across folders.
Keep reusable runbooks at stable paths outside individual changes and preserve existing dated documents and indexes.
The portable starter must not create those folders by default.
Selecting the template does not select a Git policy: preserve the project's existing ignore rules and do not stage the generated documents automatically.
Only change `.gitignore` when the project explicitly requests it; never untrack existing files as part of setup or sync.
Link to restricted logs rather than copying transcripts, private memory or secrets into the repository.

## Evidence behind the choices

| Source | Observation | Consequence for Tara |
| --- | --- | --- |
| Maarten Grootendorst, [A Visual Guide to LLM Agents](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-llm-agents) and [A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) | Model, tools and memory serve distinct roles; his versioned Pi, OpenCode, Hermes and OpenClaw examples show that the same model can behave differently. | Test the same artifact in the actual client and distinguish conversation from delegation. Link the original illustrations rather than distributing copies. |
| Vivek Trivedy, [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) | Execution, state and feedback depend on the harness. | Package the practice and its expected result; let the harness enforce permissions and run the test. |
| Obie Fernandez, [eXtreme Programming, Revisited](https://impatientprogramming.org/xp-revisited/) | Short feedback loops matter more than producing long plans. | Qualify one scenario through red, green and refactor before expanding the catalog. |
| Gergely Orosz with Titus Winters, [Software engineering at Google](https://newsletter.pragmaticengineer.com/p/software-engineering-at-google-and) | Old and new interfaces can coexist while callers migrate. | Introduce the starter alongside existing installs and test both before changing a default. |
| [OpenSpec supported tools](https://openspec.dev/docs/supported-tools), [Agent Skills](https://agentskills.io/specification) and the [MCP extension matrix](https://modelcontextprotocol.io/extensions/client-matrix) | Content format, installation path and delivery support are different contracts. | Reuse upstream discovery where available and record actual client and server versions for every compatibility claim. |

As of 2026-12-02, Copilot CLI discovery of the two draft checks was observed; interactive execution across harnesses has not been demonstrated.
Claude Code documents MCP skills from 2.1.331; the observed local version was 2.1.326.
Use the client manuals linked in the guide for Copilot CLI, Claude Code, Mistral Vibe, Pi, OpenCode, Gemini CLI and Codex CLI, and recheck them at qualification time.
Hermes and OpenClaw are comparison entries unless a maintainer separately qualifies them.
