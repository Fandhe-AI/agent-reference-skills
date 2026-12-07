---
source: https://geminicli.com/docs
---

# Gemini CLI documentation overview

Gemini CLI brings the power of Gemini models directly into your terminal. Use it to understand code, automate tasks, and build workflows with your local project context.

## Signature / Usage

```bash
npm install -g @google/gemini-cli
```

## Options / Props

Documentation map (sections of the official docs home page):

| Section | Entries |
| --- | --- |
| Get started | Quickstart, Installation, Authentication, CLI cheatsheet, Gemini 3 on Gemini CLI |
| Use Gemini CLI | File management, Get started with Agent skills, Manage context and memory, Execute shell commands, Manage sessions and history, Plan tasks with todos, Web search and fetch, Set up an MCP server, Automate tasks |
| Features | Extensions, Agent Skills, Checkpointing, Headless mode, Hooks, IDE integration, MCP servers, Model routing, Model selection, Plan mode (experimental), Subagents (experimental), Remote subagents (experimental), Rewind, Sandboxing, Settings, Telemetry, Token caching |
| Configuration | Custom commands, Enterprise configuration, Ignore files (.geminiignore), Model configuration, Project context (GEMINI.md), System prompt override, Themes, Trusted folders |
| Reference | Command reference, Configuration reference, Keyboard shortcuts, Memory import processor, Policy engine, Tools reference |
| Resources | FAQ, Quota and pricing, Terms and privacy, Troubleshooting, Uninstall |
| Development | Contribution guide, Integration testing, Issue and PR automation, Local development, NPM package structure |
| Releases | Release notes, Stable release, Preview release |

## Notes

- Gemini CLI (npm `@google/gemini-cli`, command `gemini`) is a separate product from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill). Its Extensions, Agent Skills, Hooks and MCP features are not interchangeable with theirs.
- It is also distinct from the Gemini Developer API (google-gemini-api skill); the CLI is an agent that runs in your terminal.
- The status announcement is in the repository root README.md at v0.72.1 (not in `docs/index.md`); it is quoted verbatim below.
- Source: https://geminicli.com/docs (v0.72.1)
- Source: https://github.com/google-gemini/gemini-cli/blob/v0.72.1/README.md (v0.72.1)

### Repository README status announcement (verbatim)

> [!IMPORTANT]
> **Read before installing — Gemini CLI status & tool guide**
>
> - **Enterprise Code Assist only:** Designed for **Gemini Code Assist Standard / Enterprise** licenses and **Code Assist for GitHub** on Google Cloud (your access remains unchanged).
> - **No free tier or Google AI plans:** Free individual access and **Google AI Pro / Ultra** (Google One) moved to [Antigravity CLI](https://antigravity.google/product/antigravity-cli) on June 18, 2026 ([transition post](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)).
> - **Not optimized for Gemini 4+:** Not tuned for the **Gemini 4** series (for example, [Gemini 4 Argon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/)) or future releases in this or later generations.
> - **Not for model benchmarks:** Don't use Gemini CLI to benchmark Gemini models—its harness isn't tuned for Gemini 4+ and produces unrepresentative scores.
>
> **Which Google CLI do you need?**
>
> | Tool | Best for | Links |
> | :--- | :--- | :--- |
> | **[Antigravity CLI](https://antigravity.google/product/antigravity-cli)** (`agy`) | Interactive multi-agent coding terminal. Use for **Gemini 4 Argon**+, free / **Google AI Pro & Ultra** accounts, or Google Cloud. | [Download](https://antigravity.google/download) · [Migrate](https://antigravity.google/docs/cli/gcli-migration) · [Argon post](https://antigravity.google/blog/gemini-4-argon-in-google-antigravity) |
> | **[Gemini API CLI](https://github.com/google-gemini/gemini-api-cli)** (`gemini-api`) | Stateless API CLI *(not a coding harness)*. Gives agents (`agy`, Claude Code, Codex), scripts, and CI direct commands for Gemini models, media gen, file analysis, and managed agents. | [GitHub](https://github.com/google-gemini/gemini-api-cli) · [Releases](https://github.com/google-gemini/gemini-api-cli/releases) · [API docs](https://ai.google.dev/gemini-api/docs) |
> | **Gemini CLI** (`gemini`, *this repo*) | Organizations with **Gemini Code Assist Standard / Enterprise** or **Code Assist for GitHub** on Google Cloud *(plus legacy paid API / Vertex keys)*. | [Docs](https://geminicli.com/docs/) |

Gemini CLI (`gemini`) is an open-source terminal agent maintained for enterprise Gemini Code Assist workflows on Google Cloud. Learn more in the [Gemini CLI documentation](https://geminicli.com/docs/).

## Related

- [Quickstart](./quickstart.md)
- [Installation](./installation.md)
- [Authentication](./authentication.md)
- [CLI cheatsheet](./cli-cheatsheet.md)
- [Gemini 3 on Gemini CLI](./gemini-3.md)
