---
source: https://docs.slack.dev/ai/agent-governance
---

# Governance and trust

Controls for admins, compliance, developers and end users: auditability, human-in-the-loop and gradually earned authority.

## Signature / Usage

Ask for permission with buttons before a new capability:

```json
{
  "type": "actions",
  "elements": [
    {
      "type": "button",
      "text": { "type": "plain_text", "text": "Always allow" },
      "action_id": "canvas_always_allow",
      "style": "primary"
    },
    {
      "type": "button",
      "text": { "type": "plain_text", "text": "Allow once" },
      "action_id": "canvas_allow_once"
    },
    {
      "type": "button",
      "text": { "type": "plain_text", "text": "Deny" },
      "action_id": "canvas_deny",
      "style": "danger"
    }
  ]
}
```

Status strings for visible progress:

```txt
status="is thinking..."

status="is searching company knowledge..."
```

## Options / Props

Metrics to log per response:

| Key | Meaning |
| --- | --- |
| `total_latency_ms` | Wall time including tool calls |
| `outcome` | `success`, `partial` or `failure`: was the request actually fulfilled |
| `user_id` | Requesting user |
| `agent_id` | Agent or handler that answered |
| `tools_called` | Tool names invoked |
| `model` | Model name and version |
| `retry_attempts` | Retry count |
| `total_tokens` | Input plus output tokens |
| `token_efficiency` | Output/input ratio; low means over-prompting |
| `error_type` | `llm_error`, `tool_error`, `validation_error` or `timeout` |

Human-in-the-loop controls:

| Surface | Use |
| --- | --- |
| [App Home](../surfaces-interactivity/app-home.md) | Running, done and blocked work; pause, resume, stop, retry, redirect |
| Block Kit actions | Next-step choices; confirmation for high-impact actions |
| Slash commands such as `/agent logs`, `/agent state`, `/agent settings` | Inspect activity and state, configure |
| `chat.startStream` with `task_display_mode` | `plan` (grouped) or `timeline` (step by step); tasks move `pending` → `in_progress` → `complete` |

## Notes

- Admins: document models used, data sent and retained; log channels accessed, actions, requester and model; use the [Audit Logs API](https://docs.slack.dev/admins/audit-logs-api) for admin changes; make capabilities modular so they can start narrow.
- Compliance: define fallbacks, set timeouts and retries, rate-limit and monitor usage, cite sources, test consistency, show business value.
- Search scopes raise privacy questions. Consider [optional scopes](https://docs.slack.dev/authentication/installing-with-oauth#optional-scopes); for secure workspaces (for example FedRAMP), either install only there or block apps with any `search:read.*` scope.
- On validation failure, send a fixed local fallback message, never raw model output.
- Require approval before the agent creates, sends or deletes anything; offer undo and re-run paths; use least-privilege scopes, widened only by explicit user or admin action.
- Make clear it is an agent, never pose as a human.
- The page recommends `assistant.threads.setStatus` for progress, but newer Slack guidance replaces it with `agents.sessions.setStatus`, which takes no free text; see [migration](./migrating-to-agent-messaging.md).

## Related

- [Building for multiplayer](./building-for-multiplayer.md)
- [Managing context](./agent-context-management.md)
- [Task card block](../block-kit/task-card-block.md)
