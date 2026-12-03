# Share rules, skills and agents across terminal harnesses

Start with the file your team needs and let each harness read it.
Add a native agent profile only when you need a selectable role, a separate session or enforced tool limits.
For plans, logs and hand-offs, see [native sessions and Tara's shared working documents](agent-working-docs.md#native-session-or-shared-document).

| Need | Use | What remains harness-specific |
| --- | --- | --- |
| Project rules that apply to most changes | [`AGENTS.md`](https://agents.md/) for test commands and repository conventions. | Which files the harness reads and which instructions take precedence. |
| A repeatable task such as checking CI | An [Agent Skill](https://agentskills.io/specification) with a `SKILL.md` and any templates it needs. | Discovery paths, command spelling and permissions. |
| A mentor you can select by name | A native agent profile that uses the shared mentoring instructions. | Profile format, selection, delegation and tool restrictions. |
| A spec that developers and tools can review | An [OpenSpec](https://openspec.dev/) scenario if the team uses OpenSpec. | The harness runs the work; the scenario does not register a command. |
| A live catalog | [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/learn/architecture) for content supplied by a running service. | The client decides which features it exposes. MCP does not guarantee `/name`. |

## Files or MCP?

| Task | Simplest choice | Trade-off |
| --- | --- | --- |
| Compare CI with a template or guide a TDD session | Keep the skill and template in versioned files. | A developer can review the exact revision and read it offline; updates must reach each project. |
| Browse current recommendations across teams | Publish the catalog as Markdown first. Add an MCP resource if clients need live reads from the same source. | The client must support resources and reach the server. |
| Look up the latest CI run | Use the project's existing CLI, or an MCP tool if the team already uses that integration. | A tool can act with the credentials it receives; grant only the access the lookup needs. |
| Offer a parameterized workflow from a server | Publish an MCP prompt if the intended clients support prompts. | Discovery is portable at the protocol level; the shortcut is not. |

A local MCP server can use standard input and output without a network service, but it still needs a running process.
Files and MCP can work together: keep the review procedure in `SKILL.md` and query live CI results only when the review needs them.
The [Skills over MCP extension](https://modelcontextprotocol.io/extensions/skills/overview) lets a server distribute an Agent Skill and its supporting files without installing them in each client's skill directory.
Both client and server must support the extension; a plain MCP resource or prompt does not register a skill.
[Claude Code supports it in public beta](https://code.claude.com/docs/en/mcp#use-skills-from-mcp-servers) starting in version 2.1.331: a directly configured server named `tara` serving `check-ci` would expose `/tara:check-ci`.
Check the installed client version and its release documentation alongside the [extension support matrix](https://modelcontextprotocol.io/extensions/client-matrix).
Keep the file version available for other clients and offline work.
Serving a skill does not register a named agent, enforce read-only tools or save the team's hand-off notes.

## Load one skill

For a new shared setup, put the instructions in `.agents/skills/check-ci/SKILL.md`.
Give the file a `name: check-ci` and a `description` in YAML frontmatter, followed by the steps in Markdown.
Keep references relative to the skill directory so they also work through a link.
Tara currently installs skills under `.github/skills/`; an existing installation can remain the source.
The discovery paths and invocation examples below were checked against the linked harness documentation on 2026-12-02.
They describe documented behavior, not end-to-end Tara certification.

| Harness | Project skill location | How to use `check-ci` |
| --- | --- | --- |
| [Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | `.agents/skills/` or `.github/skills/` | Check `copilot skill list`, then use `/check-ci` in the session. VS Code `.prompt.md` files do not register CLI commands. |
| [Pi](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md) | `.agents/skills/` | Use `/skill:check-ci`. |
| [Codex CLI](https://developers.openai.com/codex/skills/) | `.agents/skills/` | Type `$check-ci` in your request or select it from `/skills`. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.agents/skills/` or `.gemini/skills/` | Check `/skills list`, then ask Gemini to use `check-ci`. |
| [OpenCode](https://opencode.ai/docs/skills/) | `.agents/skills/` or `.opencode/skills/` | Ask it to load the `check-ci` skill. |
| [Mistral Vibe](https://docs.mistral.ai/vibe/code/cli/skills) | `.agents/skills/` or `.vibe/skills/` in a trusted project | Use `/check-ci` if the skill is user-invocable. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | Link the skill directory here and use `/check-ci`. |

For example, from the repository root on macOS or Linux, link one shared skill for Claude Code:

```sh
test -f .agents/skills/check-ci/SKILL.md &&
  mkdir -p .claude/skills &&
  test ! -e .claude/skills/check-ci && test ! -L .claude/skills/check-ci &&
  ln -s ../../.agents/skills/check-ci .claude/skills/check-ci
```

If Tara installed the skill under `.github/skills/`, substitute `.github` for `.agents` in both source paths.
Leave an existing destination alone and inspect what it points to.
If links are unavailable or the shortcut is missing, ask the harness to follow the `SKILL.md` by its repository path.
That uses the instructions without relying on command discovery.

## Make Yoda a named mentor only where needed

For a teaching conversation, a mentoring skill can guide one attempt at a time in the current session.
To enforce read-only access, restrict the tools in the harness profile, including shell commands and other tools that can write.
Text such as “do not edit” describes behavior but does not enforce a permission.

| Harness | Native option |
| --- | --- |
| Copilot CLI | Tara's `.github/agents/yoda.agent.md` defines the agent; select it with `/agent yoda`. |
| [Claude Code](https://code.claude.com/docs/en/sub-agents) | Define `.claude/agents/yoda.md` with the prompt and permitted tools. |
| [OpenCode](https://opencode.ai/docs/agents/) | Define `.opencode/agents/yoda.md` with `mode: primary` for conversation or `subagent` for delegation. |
| [Mistral Vibe](https://docs.mistral.ai/vibe/code/cli/agents) | Use `.vibe/agents/yoda.toml` with `agent_type = "agent"` and start `vibe --agent yoda`. |
| [Pi](https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/extensions/subagent) | Use a skill for conversation. The optional subagent extension runs delegated agents separately and requires opt-in for project profiles. |

Share the mentoring text, but keep the profile metadata native to each harness.
Do not symlink a Copilot `.agent.md` into every agent directory and assume its tool limits carry over.
The [Agent Client Protocol](https://agentclientprotocol.com/protocol/slash-commands) lets an agent advertise commands it already implements; it does not convert profile files between harnesses.
