# Sources and inspiration

These are the articles, projects and standards behind Tara's design choices.
Inclusion here does not mean Tara installs a project or supports every feature it describes.

## Engineering articles

| Source | What we take from it |
| --- | --- |
| Birgitta Böckeler, [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) | Decide whether a spec guides one change or remains the reference for a feature. Keep project-wide instructions separate. Her comparisons describe the tools she tried in 2025. |
| Obie Fernandez, [eXtreme Programming, Revisited](https://impatientprogramming.org/xp-revisited/) | Keep feedback short: agree on one behavior, see its test fail, then implement it. A small fix need not produce a stack of planning documents. |
| Thibaud Gloaguen et al., [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988v3) | Reserve always-loaded instructions for project rules an agent would otherwise miss, and avoid generating an overview that duplicates the repository. |
| [SkillsBench](https://www.skillsbench.ai/) | Compare the same task with and without a skill in the same harness and model to find out whether the skill improves the outcome. |
| Gergely Orosz with Titus Winters, [Software engineering at Google & CS education](https://newsletter.pragmaticengineer.com/p/software-engineering-at-google-and) | Let old and new interfaces coexist while teams migrate. For Tara, this means testing existing setups before changing defaults. |
| Maarten Grootendorst, [A Visual Guide to LLM Agents](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-llm-agents) and [A Visual Guide to Agent Harnesses](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses) | The first explains the roles of tools and memory; the second illustrates how Pi, OpenCode, Hermes and OpenClaw behave differently around the same model. |
| Vivek Trivedy, [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) | Leave execution, permissions and session state with the harness. A Tara skill describes the practice and the result to look for. |
| Harrison Chase, [Your harness, your memory](https://www.langchain.com/blog/your-harness-your-memory) | Record decisions worth keeping in project-owned `.agents/` files so the team can switch harnesses without losing the reasoning stored in a session. |
| Nick Lawson, [A Practical Guide to Memory for Autonomous LLM Agents](https://towardsdatascience.com/a-practical-guide-to-memory-for-autonomous-llm-agents/) | When evaluating search across project notes, check whether a reader can distinguish a current decision from an older handover that contradicts it. |
| Di Wu et al., [LongMemEval](https://arxiv.org/abs/2410.10813) | Include a lookup question that the project records cannot answer and check that the agent identifies the missing evidence. |
| Anthropic, [Components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) | Compare plain search with linked notes separately for questions answered by one document and questions that require tracing a decision across several documents. |
| Wei-Chieh Huang et al., [A Survey of Agent Memory in the Second Half](https://openreview.net/forum?id=XycbogUAeJ), §7.1 | For each lookup question, record which of the required sources appear in the first three results, then separately check whether those sources support the answer. |
| LangChain, [How we built Agent Builder’s memory system](https://www.langchain.com/blog/how-we-built-agent-builders-memory-system) | Agent Builder exposes records stored in PostgreSQL as files, illustrating how Tara could preserve `.agents/` paths if a team later needs shared storage. |

## Projects and skill collections

| Project | Why it is here |
| --- | --- |
| [OpenSpec](https://openspec.dev/) | An optional home for maintained specifications and change scenarios. A Tara helper can use an existing scenario without duplicating it. |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | A comparison point for a more structured specification workflow. |
| [Awesome Agent Harness](https://github.com/Picrew/awesome-agent-harness) | Use this curated index to find harness implementations and benchmarks when evaluating how a Tara skill works across tools. |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | Examples of focused engineering skills, including `to-spec`, `tdd`, `diagnosing-bugs` and `code-review`. |
| [Anthropic's skills](https://github.com/anthropics/skills) | Examples of packaging instructions with supporting resources, including browser testing and skill authoring. |
| [DuckDB skills](https://github.com/duckdb/duckdb-skills), [Dagster skills](https://github.com/dagster-io/skills) and [Streamlit skills](https://github.com/streamlit/agent-skills) | Upstream expertise worth recommending when the corresponding package is present, rather than rewriting its guidance in Tara. |
| [uv](https://docs.astral.sh/uv/) | Let the package manager scaffold and manage Python projects; keep Tara's tooling template a separate recommendation. |

## Writing and interoperability

- Use the [Diátaxis compass](https://diataxis.fr/compass/) to choose between a tutorial, how-to, reference or explanation, and [ASD-STE100](https://www.asd-ste100.org/) as a plain-language guide.
- Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) for commit subjects; the single-line limit is a project choice.
- Refer to [AGENTS.md](https://agents.md/) for project instructions, [Agent Skills](https://agentskills.io/specification) for portable skill files and [Skills over MCP](https://modelcontextprotocol.io/extensions/skills/overview) for optional server delivery.
- For current client behavior, use the official manuals linked in the [harness compatibility guide](portable-agent-setup.md); for available collections, see the [skill catalog](skills.md).
