---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# Grok Build SDK Overview

The `@cursor/sdk` (TypeScript) and `cursor-sdk` (Python) packages let you call Grok Build's agent from your own code. The same agent that runs in the Grok Build editor and web app is scriptable, with local and cloud runtimes behind one interface.

## Signature / Usage

```bash
npm install @cursor/sdk
```

```bash
pip install cursor-sdk
```

```bash
export CURSOR_API_KEY="your-key"
```

## Options / Props

### Runtimes

| Runtime | What it does | When to use |
| :--- | :--- | :--- |
| **Local** | Runs the agent loop inline in your Node process. Files come from disk. | Dev scripts and CI checks against a working tree. |
| **Cloud (Grok Build-hosted)** | Runs in an isolated VM with your repo cloned in. Grok Build runs the VMs. | When the caller doesn't have the repo, you want many agents in parallel, or runs need to survive the caller disconnecting. |

### Core concepts

| Concept | Description |
| :--- | :--- |
| **Agent** | Durable container that holds conversation state, workspace config, and settings. Survives across multiple prompts. |
| **Run** | One prompt submission. Owns its own stream, status, result, and cancellation. |
| **SDKMessage** | Normalized stream events emitted during a run. Same shape across all runtimes. |

### Choosing an SDK path

| Path | Use when |
| :--- | :--- |
| [TypeScript SDK](./typescript-install-quickstart.md) | You're writing TypeScript or JavaScript. |
| [Python SDK](./python-sdk.md) | You're writing Python. |
| [SDK Bridge](./sdk-bridge.md) | You need Go, Rust, Java, C#, or another language. |
| [Cloud Agents API](./api-overview.md) | You only need cloud agents over HTTP, with no local agent runtime. |

## Notes

- Runtime is picked by which key you pass to `Agent.create()` (`local` or `cloud`). Use the same `CURSOR_API_KEY` for either.
- "Local" describes where the agent loop and filesystem access run, not where the model runs. All inference goes through Grok Build's hosted models in both modes.
- The SDK accepts user API keys and service account API keys for both local and cloud runs. Team Admin API keys are not yet supported. User API key: Grok Dashboard → API Keys (https://grok.com/dashboard/api-keys). Service account API key: Team settings (https://grok.com/dashboard/workspace-settings).
- SDK runs follow the same pricing, request pools, and Privacy Mode rules as runs from the IDE and Cloud Agents. Spend shows up in the team's usage dashboard (https://grok.com/dashboard/usage) under the SDK tag. Service account API keys bill to the team that owns the service account; user API keys bill to that user's plan.
- The packages, exports and environment variables keep their published names (`@cursor/sdk`, the `Cursor` namespace, `CURSOR_API_KEY`, `.cursor/`, `cursor-sdk`, `cursor_sdk`, `CursorClient`) because they are what npm / PyPI and existing code use.
- This is the Grok Build SDK (`@cursor/sdk`), not the Claude Agent SDK (anthropic-agent-sdk skill) nor the OpenAI Agents SDK (openai-agents skill); the APIs are unrelated.
- The Grok Build SDK is an agent SDK, not a standalone model-inference or chat-completions API; for the Grok API itself see the xai-grok-api skill.
- Cookbook: end-to-end examples live in the Grok Build Cookbook (https://github.com/cursor/cookbook): an SDK quickstart, an app-builder prototyping tool, a kanban board for cloud agents, and a coding-agent CLI.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/agents-window/sdk/python (retrieved 2026-12-07)
- The Agent SDK section of the docs index (`/build/agents-window/agent-sdk/**`, 47 pages: `defineAgent`, `bot/` layout, channels, deployment, evals, etc.) is a different surface (`@grok/agent-sdk`); it is covered in the `agent-sdk` category of this skill, not here.

## Related

- [TypeScript install and quick start](./typescript-install-quickstart.md)
- [Python SDK](./python-sdk.md)
- [SDK Bridge](./sdk-bridge.md)
- [SDK changelog](./sdk-changelog.md)
