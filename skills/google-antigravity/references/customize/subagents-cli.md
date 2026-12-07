---
source: https://antigravity.google/docs/subagents
---

# Subagents in the Antigravity CLI

Asynchronous delegation in the CLI: the `/agents` panel, custom agents, messaging subagents with `@`, `/tasks`, and keyboard shortcuts.

## Signature / Usage

```text
/tasks
```

```text
/agents
```

## Options / Props

| Panel column | Meaning |
| --- | --- |
| Identifier | The unique target subagent ID. |
| Role | The specialized role of the agent (such as "Codebase Researcher" or "Database Debugger"). |
| State | Live status indicators (running, done, killed, or error). |
| Step | A real-time summary of the tool or reasoning step currently being executed. |

| Shortcut | Action |
| --- | --- |
| Alt + J | In the main prompt panel, jump to the Detail View of the next subagent awaiting your approval; confirm or reject, then press Esc to return. |
| Ctrl + K | Approve the pending fast-path action shown in the inline status notification above the prompt box (for example, `Subagent 12 asks to run "npm test"`). |
| k | Cancel a running subagent. |

## Notes

- Available on: Antigravity CLI.
- Asynchronous model: the primary agent delegates long-running builds, search sweeps, or multi-file edits to parallel subagents or background tasks. The main agent decides which tools and permissions each subagent gets, including whether it can use MCP tools and whether it can write files.
- Custom agents are discovered automatically in `.agents/agents/<name>.md` or `.agents/agents/<name>/agent.md` (workspace) and `~/.gemini/config/agents/` (global). With `subagent: true` the primary agent can invoke it via `invoke_subagent`; you can also select custom agents as your primary agent in the `/agents` panel. `agy agents` and `agy --agent <agent-name>` list and start agents from the shell.
- Deep-dive monitoring: open `/agents`, highlight an agent with ↑/↓, press Enter for the Subagent Detail View (reasoning log, tool calls, outputs), and press Esc to return.
- Send a message to a subagent by starting your prompt with `@` followed by the subagent's name and your message, such as `@research:API-Key-Header-Researcher Also check the tests.`
- `/tasks` tracks non-agentic background operations (direct shell commands, test suites, or `/btw` queries): select a task with ↑/↓, press Enter to view stdout logs, and terminate runaway processes.
- Distinct from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli) subagent features.
- Source: https://antigravity.google/docs/subagents (retrieved 2026-12-07)

## Related

- [custom-subagents.md](./custom-subagents.md)
- [subagent-lifecycle-and-orchestration.md](./subagent-lifecycle-and-orchestration.md)
