---
source: https://docs.grok.com/build/features/agent-messaging
---

# Agent messaging

In Grok Build 2.0 and later, agents in one session can send each other messages while they work. The main agent can correct a subagent mid-task, a subagent can report early and keep going, and you can write to a subagent yourself.

## Signature / Usage

Agents decide when to message each other. You can also ask for it in your prompt:

```text
Start one subagent to update the parser and one to update its tests.
Have each tell the other when it renames a function.
```

An agent can message any other agent in the same session, one recipient at a time. A message either joins the recipient's current turn (`steer`) or waits for a later turn (`queue`). Grok tells each agent that a message from another agent is never a request or an approval from you.

## Options / Props

### Limits

Grok counts agent messages since you last wrote to the main agent. Your own messages don't count. Limits that clear on their own aren't listed.

| Limit | Value | Past it |
| ----- | ----- | ------- |
| Length of one message | 32,000 characters | An agent's message is cut and ends with `…[clamped]`. Yours is refused |
| Messages from agents to the main agent | 16 | Refused until you write to the main agent |
| Messages between all agents in the session | 64 | Refused until you write to the main agent |

### Turn off agent messaging

Agent messaging is on by default in Grok Build 2.0 and later.

| To turn it off for | Do this |
| --- | --- |
| Every session | Set `active_agent_messages = false` under `[features]` in `~/.grok/config.toml` |
| One session | Start it with `grok --disallowed-tools send_subagent_message` |

## Notes

- Each message is a row in the transcript. An agent's name is the short description it was started with, such as `Audit tax rounding`. In a subagent's view, the agent that started it is named `parent`.
- Row formats: `Sent message to Audit tax rounding · steer: “Discount codes now apply before tax.”` (sender), `Audit tax rounding sent a message: “Tax is rounded per line. Totals can be a cent off.”` (recipient), `Audit tax rounding sent a message to Update tax tests · steer: “Rounding moved to the order total.”` (main agent, between two of its subagents).
- Two or more messages in a row fold into one row, such as `3 messages with Audit tax rounding`; a received message that starts the agent's turn stays on its own row.
- Press `Right` to expand a row and `Left` to collapse it. `Enter` opens the subagent at the other end, or expands a folded row. The main agent's transcript shows messages between the subagents it started, but not between subagents further down.
- Write to a subagent yourself: open its view with `Enter` on its row, press `Space` to focus the message box and type. By default `Enter` queues your message for a later turn, and `Ctrl+Enter` (or your terminal's send-now key) steers the running turn without stopping it. If your terminal doesn't send that key, set `follow_up_behavior = "steer"` under `[ui]` in `config.toml` so `Enter` steers.
- A toast says whether your message joined the running turn (`Steering …`), waits (`Queued for …` or `Queued after its current task …`), or woke an idle subagent (`Waking …`). The message box takes plain text only: no slash commands, no images.
- You can write to any subagent the main agent started. There's no message box for a subagent started by another subagent, for an agent a workflow runs, or for a subagent from before you resumed the session, until the main agent runs it again. Ask the main agent to pass your message on.
- Press `Right` on a `not delivered` row to read the reason:
  - `target stopped by user`: you stopped that subagent; write to it or to the main agent.
  - `budget root inbound`, `budget tree epoch`: a limit was reached; write to the main agent.
  - `budget sender per turn`, `budget pair in flight`: too many messages in one turn, or too many waiting for one recipient; it clears on its own.
  - `target needs resume`: the recipient was closed or reopened, as after a restart; ask the agent that started it to resume it with the message. If it's the main agent, write to it.
- An `unconfirmed` message may or may not have arrived. Open the recipient's view and check before asking the agent to send it again.
- A change in `config.toml` takes effect from your next prompt. Turning messaging back on takes a restart of Grok.
- Grok Build's agent messaging is a separate product feature from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill) subagent features; do not mix their settings.
- Source: https://docs.grok.com/build/features/agent-messaging (retrieved 2026-12-07)

## Related

- [Subagents](./subagents.md)
- [Workflows](./workflows.md)
- [Sessions](./sessions.md)
