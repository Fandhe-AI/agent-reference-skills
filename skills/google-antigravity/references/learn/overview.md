---
source: https://antigravity.google/docs/learn
---

# Learn with Antigravity

Effective work with AI agents starts with how you frame problems, share the right context, and verify outputs. Use **Learn** to build practical AI fundamentals, choose the right Antigravity setup for writing, research, or coding, and apply both in step-by-step guides you can launch directly in Google Antigravity.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/learn/prompting

```prompt
Inspect this repository's build scripts, test runner, and code style config, then draft a concise AGENTS.md with our real commands and conventions without editing any other files.
```

### Choose your path

| Your goal | Start here | What you get |
| --- | --- | --- |
| **Writing, research, and everyday knowledge work** | [Getting started with Knowledge Work](https://antigravity.google/docs/learn/knowledge-work) and the Knowledge Work guides below | Day-1 workspace setup, Google Workspace connections, inline document review, safe team sharing, and step-by-step walkthroughs with sample files. |
| **New to AI agents** | AI foundations in order | Core mental models for prompting, context hygiene, tools, and verification. |
| **Matching features to a task** | Choosing your workflow | Side-by-side guides for picking where to work, adding extensions, using multiple agents, working remotely, setting permissions, and setting up Knowledge Work. |
| **Learn by building software** | Build guides | Playable 3D worlds and real-time browser games built from an empty folder with runnable prompts. |
| **Scaling existing workflows** | [Context windows and tokens](./context-and-tokens.md) and [Verification and guardrails](./verification-and-guardrails.md) | Antigravity context commands (`/compact`, `/btw`), sandboxing, hooks, and review gates. |

### AI foundations

These fundamentals apply across every Antigravity surface and any frontier model.

| Topic | Summary |
| --- | --- |
| [Prompting and instructions](./prompting.md) | Turn vague requests into clear specifications using goals, constraints, rules, and examples. |
| [Context windows and tokens](./context-and-tokens.md) | Understand how models read tokens, keep active context focused, and avoid context bloat. |
| [How AI agents work](./how-agents-work.md) | See how agents plan, call tools, connect via MCP, and split work across parallel swarms. |
| [Verification and guardrails](./verification-and-guardrails.md) | Pair automated tests, live browser checks, permissions, hooks, and sandboxing to ship reliable code. |

### Choosing your workflow

Pick the simplest setup for the task in front of you.

| Guide | Summary |
| --- | --- |
| [Choosing a surface](https://antigravity.google/docs/learn/choosing-a-surface) | Compare the desktop App, terminal CLI, code-editor extensions, and Python library (SDK), and see what carries over when you switch. |
| [Extending Antigravity](https://antigravity.google/docs/learn/extending-antigravity) | Start with built-in tools, then add only what you need: skills, external connections (MCP), interactive panels, background helpers, or plugins. |
| [Choosing an agent pattern](https://antigravity.google/docs/learn/choosing-an-agent-pattern) | Match your task to a single chat, Orchestrator (planner + fast model), `/boost` for one tough problem, `/swarm` for collaborating helpers, or `/run-workflow` for repeatable multi-step runs. |
| [Working remotely](https://antigravity.google/docs/learn/working-remotely) | Choose between Connect over SSH, Remote Control, and Remote Agents based on where you type and where Antigravity works. |
| [Permissions and unattended runs](https://antigravity.google/docs/learn/permissions-and-unattended-runs) | Set how much Antigravity can do without asking, and pick between in-chat timers (`/schedule`), background jobs (`/automation`), and one-shot terminal runs (`agy -p`). |
| [Getting started with Knowledge Work](https://antigravity.google/docs/learn/knowledge-work) | Set up the Knowledge Work layout, connect local folders and Google Workspace, review drafts with inline comments, and share work safely with teammates. |

### Build guides

Each guide builds a complete project from an empty folder using runnable prompts.

| Guide | Summary |
| --- | --- |
| [Build a playable 3D browser world](./build-3d-browser-world.md) | Build a playable Three.js archipelago with glider physics and three sky presets from an empty folder in one `/swarm` prompt, then verify it live with `/browser`. (1 prompt, App & CLI) |
| [Build a live bouncing-ball odds game](https://antigravity.google/docs/learn/build-live-bouncing-ball-odds-game) | Build BounceOdds, a zero-dependency Node.js and HTML5 Canvas prediction market game with live SSE odds and three rival bots, using `/plan` to lock down architecture and `/browser` for a targeted smoke check. (1 prompt, App & CLI) |
| [Build a 3D pop-out poster studio](https://antigravity.google/docs/learn/build-3d-pop-out-poster-studio) | Build a zero-dependency Node.js studio powered by Nano Banana 3 that splits flat posters into editable floating 3D layers, using `/rewind` to snap experiments back and `/copy btw` to paste tailored layer-swap prompts. (1 prompt, App & CLI) |

### Knowledge Work guides

Everyday knowledge work workflows with downloadable or auto-generated sample files, for the Antigravity App.

| Guide | Summary |
| --- | --- |
| [Draft a launch brief from messy files](https://antigravity.google/docs/learn/draft-a-launch-brief) | Turn four sample launch files into a polished one-page brief in 10 to 15 minutes, refine it with inline draft comments, and package it for team review. |
| [Build an interactive quarterly review hub](https://antigravity.google/docs/learn/build-interactive-quarterly-review) | Connect the official Google Drive (`@drive`), Google Sheets, and Gmail plugins in Knowledge Work layout to turn scattered quarterly files into a clickable 4-tab review hub with `/generative_ui`, save team style rules with `/learn`, and stage an unsent Gmail pre-read draft. |

### Ready to go deeper

- Get started: install the Antigravity App, CLI, or IDE extensions and run your first task.
- Choose a model: compare frontier models, Orchestrator mode, and reasoning effort controls across plans.
- Slash commands: built-in workflow commands including /plan, /swarm, /browser, /btw, and /compact.

## Notes

- Guides linked to `antigravity.google` aren't collected in this skill; open the official page for their steps.
- Source: https://antigravity.google/docs/learn (retrieved 2026-12-23)
- Google Antigravity is a separate product from Claude Code, OpenAI Codex, and OpenCode; see the anthropic-claude-code, openai-codex, and opencode-usage skills for those.

## Related

- [Prompting and instructions](./prompting.md)
- [Context windows and tokens](./context-and-tokens.md)
- [How AI agents work](./how-agents-work.md)
- [Verification and guardrails](./verification-and-guardrails.md)
- [Build a playable 3D browser world](./build-3d-browser-world.md)
