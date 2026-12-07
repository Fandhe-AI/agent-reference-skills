---
source: https://antigravity.google/docs/learn
---

# Learn with Antigravity

Effective agentic development starts with how you frame problems, manage context, and verify outputs. Use **Learn** to build practical AI engineering fundamentals, then apply them in step-by-step build guides you can launch directly in Google Antigravity.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/learn/prompting

```prompt
Inspect this repository's build scripts, test runner, and code style config, then draft a concise AGENTS.md with our real commands and conventions without editing any other files.
```

### Choose your path

| Your goal | Start here | What you get |
| --- | --- | --- |
| **New to coding agents** | AI foundations in order | Core mental models for prompting, context hygiene, tools, and verification. |
| **Learn by building** | [Build a playable 3D browser world](./build-3d-browser-world.md) | A Three.js game built from an empty folder in one `/swarm` prompt. |
| **Scaling existing workflows** | [Context windows and tokens](./context-and-tokens.md) and [Verification and guardrails](./verification-and-guardrails.md) | Antigravity context commands (`/compact`, `/btw`), sandboxing, hooks, and review gates. |

### AI foundations

These fundamentals apply across every Antigravity surface and any frontier model.

| Topic | Summary |
| --- | --- |
| [Prompting and instructions](./prompting.md) | Turn vague requests into clear specifications using goals, constraints, rules, and examples. |
| [Context windows and tokens](./context-and-tokens.md) | Understand how models read tokens, keep active context focused, and avoid context bloat. |
| [How AI agents work](./how-agents-work.md) | See how agents plan, call tools, connect via MCP, and split work across parallel swarms. |
| [Verification and guardrails](./verification-and-guardrails.md) | Pair automated tests, live browser checks, permissions, hooks, and sandboxing to ship reliable code. |

### Build guides

| Guide | Summary |
| --- | --- |
| [Build a playable 3D browser world](./build-3d-browser-world.md) | Build a playable Three.js archipelago with glider physics and three sky presets from an empty folder in one /swarm prompt, then verify it live with /browser. (1 prompt, /swarm + /browser, App & CLI) |

### Ready to go deeper

- Get started: install the Antigravity App, CLI, or IDE extensions and run your first task.
- Choose a model: compare frontier models, Orchestrator mode, and reasoning effort controls across plans.
- Slash commands: built-in workflow commands including /plan, /swarm, /browser, /btw, and /compact.

## Notes

- Source: https://antigravity.google/docs/learn (retrieved 2026-12-07)
- Google Antigravity is a separate product from Claude Code, OpenAI Codex, and OpenCode; see the anthropic-claude-code, openai-codex, and opencode-usage skills for those.

## Related

- [Prompting and instructions](./prompting.md)
- [Context windows and tokens](./context-and-tokens.md)
- [How AI agents work](./how-agents-work.md)
- [Verification and guardrails](./verification-and-guardrails.md)
- [Build a playable 3D browser world](./build-3d-browser-world.md)
