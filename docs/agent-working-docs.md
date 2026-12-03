# Agent working docs

`tara init` creates `.agents/`, a folder where coding agents keep the documents they produce while they work.
It is committed by default, so the next session, another agent, or a colleague can pick up where the last one stopped.
The instructions Tara installs tell agents when to write to each folder.

## Native session or shared document?

Use the harness to resume your own work.
Use a project document when a colleague or a different harness must be able to act without access to your session.
If the team has no shared location yet, start with `.agents/` and create only the folder you need.
Point to the relevant folder index from the issue or project instructions.
A teammate can then find the plan in a fresh clone if the project commits it, even when they use a different harness.
The following examples reflect upstream documentation checked on 2026-12-02.

| Harness | What you can recover or draft there |
| --- | --- |
| Copilot CLI | `/session plan` shows the session plan and `/session checkpoints` shows checkpoints. |
| [Claude Code](https://code.claude.com/docs/en/settings-reference) | `plansDirectory` selects where plan mode writes files. Auto memory is separate and has its own trust restrictions. |
| [Codex CLI](https://developers.openai.com/codex/cli/slash-commands/) | `codex resume` reopens a saved conversation. |
| [Gemini CLI](https://geminicli.com/docs/cli/settings/) | `general.plan.directory` selects where to write planning artifacts. A custom directory needs a policy that allows plan-mode writes. |
| [OpenCode](https://opencode.ai/docs/agents/) | The Plan agent can explore and write its own plan files without editing normal project files. |
| [Mistral Vibe](https://docs.mistral.ai/vibe/code/cli/work-with-cli) | `vibe --resume` reopens a logged session; `/log` shows the current interaction log path. |
| [Pi](https://pi.dev/docs/latest/tree) | Sessions are saved as branching JSONL histories; `/tree` revisits an earlier turn. |

If the team already reviews a durable artifact, such as an OpenSpec change or a pull request review, link to it instead of maintaining a second plan or review.
Respect the location selected by the harness or project; do not redirect native plans, logs or memory into `.agents/`.
If the native record is private or temporary and someone needs a hand-off, write a short summary in the team's chosen location.
Use Tara's folders and naming rules below only when the team has selected that convention.
If planning mode restricts writes, finish the native plan first and save the agreed result after leaving that mode.
Put a short pointer to the working-doc convention in the project's agent instructions so the next harness knows where to look.

## Folders and the flow of a change

Every change follows the workflow in the base instructions, and each folder belongs to a step in it.

| Folder | When it is written | What it holds |
| ------ | ------------------ | ------------- |
| `design/` | Before the plan, when there are options to weigh. | The options, the trade-offs, and the choice. |
| `plan/` | When the change is planned. | The files, edge cases, and steps for one change. |
| `review/` | After the checks pass. | Findings from a code or maturity review. |
| `memory/` | At the end of every phase and at every hand-off. | What was done, what is left, and the open decisions. |
| `runbooks/` | When a procedure is repeated, such as a release. | Steps, rollback, and verification that an agent executes with the `/runbook` prompt. |

A design and a plan are written once for one change and are done when the change lands.
A runbook is reused and stays current, and an agent proposes an edit to it when a step turns out to be wrong.

### Naming and indexes in the current layout

Each folder has an `index.md` with one row per doc, newest first, so an agent can scan it instead of opening every file.
Docs are named `YYYYMMDDHHMM_<short-descriptive-title>.md`, so they sort by time and rarely collide across parallel sessions.
Runbooks keep a stable `<slug>.md` name instead, because other docs and issues link to them.

For example, `.agents/plan/202612021209_check-ci.md` holds the agreed scope and verification steps for a CI check.
At hand-off, record the result, outstanding work and next action under `memory/`, with a link to the plan or review.
For diagnostic evidence, record the command, outcome and a link to the relevant CI run or access-controlled log.
Do not copy raw transcripts, terminal output or private agent memory into the shared store.

### Working docs and official records in the current layout

A working doc supports the agent while it works, and an official record is what other people rely on afterwards.
Each stage of the DevOps cycle has one of each.

| Stage | Official record | Working doc |
| ----- | --------------- | ----------- |
| Plan the backlog | Epics, stories, bugs, and spikes on the board | Drafts in `plan/`, reviewed before they are posted |
| Design | An ADR in `docs/decisions/` | Options and trade-offs in `design/` |
| Build and test | Code, tests, and the pull request | The plan for one change in `plan/` |
| Review | The pull request review | Findings in `review/` |
| Release | The changelog, the tag, and the GitHub release | The release procedure in `runbooks/` |
| Operate | Issues for the follow-up actions | Operational procedures in `runbooks/` and post-mortems in `review/` |
| Hand off | Issues for work that is left | Session notes in `memory/` |

A post-mortem is a short write-up after an incident, such as an outage or a broken release, with the timeline, the cause, and what to change.

## What does not belong here

Finalized architecture decisions belong in `docs/decisions/`, and stories and epics belong in the issue tracker.
Never put secrets or credentials in `.agents/`, because the folder is committed and shared.
To keep a subfolder local, such as `memory`, list it under `[agents] gitignore` in `.tara/config.toml`.
