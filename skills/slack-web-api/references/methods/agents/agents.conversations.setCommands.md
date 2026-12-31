---
source: https://docs.slack.dev/reference/methods/agents.conversations.setCommands
---

# agents.conversations.setCommands

Registers the slash commands an agent offers in a code channel.

## Signature / Usage

```http
POST https://slack.com/api/agents.conversations.setCommands
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.conversations.setCommands` |
| JavaScript (Bolt) | `app.client.agents.conversations.setCommands` |
| Python (Bolt) | `app.client.agents_conversations_setCommands` |
| Java (Bolt) | `app.client().agentsConversationsSetCommands` |

Example success response:

```json
{
  "ok": true,
  "channel_id": "C9876543210",
  "command_count": 3
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `code_channels:manage` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Auth token with the `code_channels:manage` scope; it has to be a granular bot token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | Code channel to register the commands in. |
| `commands` | array | yes | — | The agent's complete command list (empty clears it). Names must be unique in the list and not clash with built-in Slack commands; at most 10 across all agents in the channel. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `agent_required` | No agent could be determined for the command set because the caller isn't a bot. |
| `channel_not_found` | The channel is nonexistent or inaccessible. |
| `colliding_with_builtin` | Some command names clash with built-in Slack slash commands. |
| `duplicate_command` | The set has commands with identical names. |
| `invalid_commands` | A command is malformed: invalid name, no description, or a field over its length limit. |
| `no_actions_url` | The calling agent app has no request URL (slash command or interactivity) to receive command invocations. |
| `not_agent_channel` | The channel given is not a code channel. |
| `not_authorized` | The caller is not this channel's agent bot. |
| `properties_update_failed` | Saving the command set to the channel properties failed. |
| `too_many_agents` | Registering another agent would pass the channel's limit of agents with commands. |
| `too_many_commands` | All agents in a channel can have at most 10 commands combined; this set would exceed that. |

## Notes

- Each call replaces the calling agent's entire command set here; resend the full list to add, change or remove one. An empty `commands` array clears it.
- Other agents' commands are untouched. Agents may register the same name, and invocation goes to the agent the user chose in the composer.
- The limit of 10 commands is shared by all agents in the channel.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
