---
source: https://docs.grok.com/build/agents-window/agent/overview
---

# Grok Build agent

Agent is Grok Build's assistant that completes complex coding tasks independently, runs terminal commands, and edits code. Open it in the sidepane with `Cmd+I` / `Ctrl+I`.

## Signature / Usage

```text
/goal fix all flaky tests and make CI green
```

## Options / Props

### Agent components

| Component | Description |
| --- | --- |
| Instructions | The system prompt and rules that guide agent behavior |
| Tools | File editing, codebase search, terminal execution, and more |
| Model | The agent model you pick for the task |

### Tools

| Tool | Description |
| --- | --- |
| Search files and folders | Search for files by name, read directory structures, and find exact keywords or patterns within files. |
| Web | Generate search queries and perform web searches. |
| Fetch Rules | Retrieve specific rules based on type and description. |
| Read files | Intelligently read the content of a file. Also supports image files (.png, .jpg, .gif, .webp, .svg) and includes them in the conversation context for analysis by vision-capable models. |
| Edit files | Suggest edits to files and apply them automatically. |
| Run shell commands | Execute terminal commands and monitor output. By default, Grok Build uses the first terminal profile available. |
| Browser | Control a browser to take screenshots, test applications, and verify visual changes. |
| Image generation | Generate images from text descriptions or reference images. Images are saved to your project's `assets/` folder by default and shown inline in chat. |
| Ask questions | Ask clarifying questions during a task. While waiting for your response, the agent continues reading files, making edits, or running commands. |

### Queued messages and shortcuts

| Key | Behavior |
| --- | --- |
| `Enter` (while Agent works) | Add the message to the queue; it waits until Agent finishes the current task |
| `Cmd+Enter` / `Ctrl+Enter` | Send immediately, bypassing the queue; appended to the most recent user message and attached to tool results |
| **Send now** or `Enter` twice | Steer the agent; delivered at the agent's next tool call |
| `Tab` | Queue the message for after the turn |
| `/side` or `/btw` | Open a side chat |
| `Cmd+K` / `Ctrl+K` | Open the command palette and search across conversations |
| `Cmd+F` / `Ctrl+F` | Find text in the open conversation |

## Notes

- There is no limit on the number of tool calls Agent can make during a task.
- To set the preferred terminal profile: open Command Palette (`Cmd/Ctrl+Shift+P`), search "Terminal: Select Default Profile", and choose the profile.
- Checkpoints: Agent automatically creates snapshots before significant changes. Click any checkpoint in the chat timeline to preview files, then restore. Also available via the `Restore Checkpoint` button on previous requests or the + button when hovering over a message. Restoring reverts files only; it does not remove messages from the conversation. Checkpoints are stored locally and separate from Git; use Git for permanent version control.
- Queue: type the next instruction while Agent works, press `Enter`, drag to reorder queued messages; Agent processes them sequentially.
- Steering is available on cursor.com/agents and rolling out in the Agents Window. In the Grok Build TUI, pressing `Enter` while the agent works steers the active run at a safe boundary, and pressing `Enter` again interrupts the turn.
- Side chat: a durable agent conversation that uses the parent thread as hidden reference context and keeps its own transcript. @-mention the side chat in the main thread to pull that context back. Also reachable via the plus button at the top of the chat panel.
- Conversation search: Grok Build builds a local search index.
- `/goal` gives the agent a long-lived objective. In the Grok Build TUI, `Ctrl+C` pauses the goal. Pair with a Custom Mode or the built-in `/loop` skill; without a fixed interval the agent chooses when to wake. `/goal` is rolling out; if you don't see it, try a new chat.
- For a larger body of work, create a Project: a coordinator agent plans the work and delegates it to other agents.
- The source text still contains Cursor names and URLs (for example cursor.com/agents).
- Distinct from Claude Code, OpenAI Codex, and OpenCode agents; this page describes the Grok Build agent only.
- Source: https://docs.grok.com/build/agents-window/agent/overview (retrieved 2026-12-07)
- See also: Projects (https://docs.grok.com/build/agents-window/agent/projects)
- See also: Prompting (https://docs.grok.com/build/agents-window/agent/prompting)
- See also: Rules (https://docs.grok.com/build/agents-window/rules)

## Related

- [Agents Window](./agents-window.md)
- [Browser](./browser.md)
