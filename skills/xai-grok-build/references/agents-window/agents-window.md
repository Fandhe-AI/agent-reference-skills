---
source: https://docs.grok.com/build/agents-window/agent/agents-window
---

# Agents Window

The Agents Window is Grok Build's agent-first interface: one workspace to build with agents across repos and environments (your machine, the cloud, and remote SSH hosts).

## Signature / Usage

Open it from the editor with `Cmd+Shift+P` / `Ctrl+Shift+P` and run **Open Agents Window**. To return to the editor, run **Open IDE** from the same palette.

Snippet taken from https://docs.grok.com/build/agents-window/agent/overview

```text
/goal fix all flaky tests and make CI green
```

## Options / Props

| Feature | Description |
| --- | --- |
| Multi-workspace | Work with agents across all your projects from one place. |
| Diffs view | Review and commit changes, and manage pull requests, without leaving the app. |
| Parallel agents | Run many agents in the cloud, and follow them from your phone, the web, Slack, GitHub, and Linear. |
| Local and cloud handoff | Move an agent from the cloud to your machine to iterate quickly, then back to the cloud so it keeps working on its own. |
| Cloud subagents | Hand a task to a cloud subagent with `/in-cloud`, or put a pull request on `/autopilot`. |
| Worktrees | Run agents in isolated Git checkouts so each task has its own files and changes. |

## Notes

- To view or edit files without leaving the Agents Window, press `Cmd+P` / `Ctrl+P` to find a file, or `Cmd+Shift+F` / `Ctrl+Shift+F` to search across all files.
- Use the Agents Window to run and manage many agents in parallel; use the editor for the classic IDE, with VS Code extensions and flexible splits. Both stay supported.
- Availability: every user has the Agents Window by default, including members of Enterprise teams.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; this page describes the Grok Build Agents Window only.
- Source: https://docs.grok.com/build/agents-window/agent/agents-window (retrieved 2026-12-07)

## Related

- [Agent overview](./agent-overview.md)
- [Subagents](https://docs.grok.com/build/agents-window/subagents)
- [Worktrees](https://docs.grok.com/build/agents-window/configuration/worktrees)
