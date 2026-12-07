---
source: https://antigravity.google/docs/cli/commands/agents
---

# /agents

Browse, select, and switch between custom agents, or monitor active and completed background subagents directly inside an interactive TUI panel.

## Signature / Usage

Open the interactive **Agent Manager** panel by typing `/agents` in the TUI and pressing Enter:

```bash
/agents
```

The panel header displays template locations for creating new custom agents:

```text
Create New Agents
  Workspace: {workspace}/.agents/agents/{agent_name}/agent.md
  Global: ~/.gemini/config/agents/{agent_name}/agent.md
```

Create a custom agent available across all workspaces by adding an `agent.md` file with YAML frontmatter under the global customization directory:

```bash
mkdir -p ~/.gemini/config/agents/code-reviewer
cat << 'EOF' > ~/.gemini/config/agents/code-reviewer/agent.md
---
name: code-reviewer
description: Rigorous code review specialist focusing on edge cases and security.
---
You are an expert code reviewer. Analyze diffs carefully and verify edge cases.
EOF
```

## Options / Props

Panel keybindings (when focused inside the `/agents` panel):

| Key | Action | Behavior |
| --- | --- | --- |
| ↑ / ↓ | Navigate | Move the cursor between headers, subagents, and available agents. |
| Enter | Select / Toggle | Expand/collapse groups, open Subagent Detail View, or select a custom agent. |
| K | Kill Active Subagent | Instantly cancel (`CancelSubagent`) the highlighted running subagent. |
| Esc | Go Back | Exit the panel, return to the prompt box, and apply any prepared agent switch. |

Subagent lifecycle states shown on each row:

| State | Description |
| --- | --- |
| `running` | Actively executing tools or generating reasoning steps. |
| `done` | Completed its assigned background task. |
| `error` | Encountered a terminal failure during execution. |
| `killed` | Terminated manually by you or the parent process. |

Common mistakes:

| Mistake | Why it fails | Fix |
| --- | --- | --- |
| Expecting custom agent switches to modify turn history | Switching agents forks the conversation to preserve historical integrity | Continue your workflow in the newly forked session |
| Placing agent files directly in config root | Scanner looks specifically inside `agents/` directories | Move definition to `.agents/agents/<name>/agent.md` |
| Pressing K on completed subagents | Only targets active (`running`) subagent processes | Press Enter to inspect completed logs instead |

## Notes

- Available on: Antigravity CLI.
- The panel serves two purposes: custom agent selection and discovery (choose between the default agent and custom workflow-specific agents), and subagent monitoring and control (track, inspect, or terminate background subagents running concurrently during your active session).
- Switching agents: use ↑/↓ to highlight an agent (`Default agent` or a custom agent) under **Available Agents**, then press Enter. A green circle (`●`) indicates the active or prepared agent. Press Esc to close the panel and apply your selection.
- If you are inside an active conversation, switching custom agents automatically forks your current session (`[ Switch will fork the current conversation on exit ]`). From a fresh session, the switch applies directly (`[ Switch will create a new conversation on exit ]`).
- After creating an agent, reopening `/agents` discovers it and lists it under **Available Agents**. For an agent scoped to a single project repository, place it inside that workspace's `.agents/agents/` directory (for example, `/home/user/projects/my-app/.agents/agents/code-reviewer/agent.md`). Custom agents can also be packaged and distributed inside plugins.
- Spawned subagents appear under **Subagents**, grouped by their triggering prompt. Press Enter on a group header (`▸ Subagents (1 running, 2 done)`) to expand or collapse (`▾`) it. Highlight a subagent row and press Enter to open the full-screen **Subagent Detail View** (complete internal thoughts, tool calls, execution stdout, and any pending approvals to approve or deny); press Esc to return to the list.
- To terminate a running subagent and all its child threads, open `/agents`, highlight the running subagent row, and press K.
- If a subagent attempts a protected operation (such as modifying a file or running a shell command in a sandboxed environment), the authorization prompt displays inline in the panel; press A to approve or D to deny.
- Antigravity subagents and `/agents` are distinct from Claude Code subagents (anthropic-claude-code-extend), OpenAI Codex subagents (openai-codex), and OpenCode agents (opencode-usage); custom agent files here are `agent.md` under `.agents/agents/` or `~/.gemini/config/agents/`.
- Prerequisites: install Antigravity CLI and understand the asynchronous execution model (https://antigravity.google/docs/cli/subagents).
- Source: https://antigravity.google/docs/cli/commands/agents (retrieved 2026-12-07)

## Related

- [subagents-cli.md](https://antigravity.google/docs/subagents)
- [plugins.md](https://antigravity.google/docs/plugins)
- [sandbox-cli.md](https://antigravity.google/docs/sandbox)
- [reference-slash-commands.md](./reference-slash-commands.md)
