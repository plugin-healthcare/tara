# Choose a coding harness and a skill

## Skills we recommend

| When you need to... | Try this skill | Why choose it |
| --- | --- | --- |
| Agree on what should change | [`to-spec`](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-spec) | Turn an idea into a spec you can review before coding. If your team already uses [OpenSpec](https://openspec.dev/), start with its existing scenario instead. |
| Implement an agreed behavior | [`tdd`](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) | Take one behavior through a failing test, a minimal fix, and a refactor. |
| Investigate a failure | [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) | Test a possible cause before changing the implementation. |
| Check a user interaction | [`webapp-testing`](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | Exercise the flow in a browser with Playwright when a unit test cannot show what the user sees. |
| Explore a data file | [`query`](https://github.com/duckdb/duckdb-skills) | Answer a question with SQL before writing a data-processing script. |

See [Skills in Tara](skills.md) for sets and install commands.
See [Sources and inspiration](sources.md) for the articles and upstream projects behind these recommendations.

## Compare a project with Tara's templates

Select `check-py-env` or `check-ci` under skills in `tara add`.
In Copilot CLI, use `/skills` to confirm the skill is enabled, then run `/check-py-env` or `/check-ci`.
In a harness without skill slash commands, ask it to follow the installed `SKILL.md` by path.
Both checks report differences and suggest changes without applying them.

## Choose a harness

Maarten Grootendorst's [comparison illustration](https://substack-post-media.s3.amazonaws.com/public/images/978ac9a2-79f5-4d7a-bc32-bd7308752988_1456x1316.png) shows how the same model behaves in four different harnesses.
His article [A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) explains the differences using specific versions.

| Harness | When to consider it |
| --- | --- |
| [GitHub Copilot](https://docs.github.com/en/copilot) | You already work in GitHub and want assistance in your editor or terminal. |
| [Claude Code](https://code.claude.com/docs/en/overview) | You want to work with Claude directly in a repository from your terminal. |
| [Codex CLI](https://developers.openai.com/codex/skills/) | You work with OpenAI models and want to select a project skill explicitly with `$`. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | You use Gemini and want it to suggest a matching project skill for your approval. |
| [Mistral Vibe](https://github.com/mistralai/mistral-vibe) | You use Mistral models and want a terminal coding assistant. |
| [OpenCode](https://github.com/anomalyco/opencode) | You want a choice of model providers or several clients connected to one server. |
| [Pi](https://github.com/earendil-works/pi) | You want a small coding harness and prefer to add extensions yourself. |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | You want an assistant that can retain skills and context across tasks. |
| [OpenClaw](https://github.com/openclaw/openclaw) | You want to reach an assistant through messaging channels. |

For skill paths, slash commands and named agent profiles, see [Share rules, skills and agents across terminal harnesses](portable-agent-setup.md).
