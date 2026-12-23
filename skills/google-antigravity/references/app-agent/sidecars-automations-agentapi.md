---
source: https://antigravity.google/docs/sidecars
---

# Sidecars: schedule builtin, Automations, and agentapi

The `schedule` builtin runs recurring commands, Automations are scheduled sidecars that continue their latest unarchived conversation or start a new one on each run, and `agentapi` lets sidecars interact with Antigravity programmatically.

## Signature / Usage

`schedule` is a built-in scheduler for running recurring commands:

```json
{
  "builtin": "schedule",
  "args": [
    "* * * * *",
    "<command>",
    "<arg1>",
    "<arg2>"
  ]
}
```

An automation that checks open pull requests every Monday at 9:00 AM Pacific time in a workspace you choose when you turn it on:

```json
{
  "display_name": "Weekly PR check",
  "description": "Lists open pull requests with failing checks every Monday at 9:00 AM.",
  "builtin": "schedule",
  "args": [
    "CRON_TZ=America/Los_Angeles 0 9 * * 1",
    "agentapi",
    "new-conversation",
    "--",
    "In ${repo_dir}, list my open pull requests with failing checks and summarize what's failing."
  ],
  "arguments": [
    {
      "key": "repo_dir",
      "description": "Repository to check",
      "workspace_arg": {}
    }
  ],
  "agent_permissions": {
    "workspace_uris": ["${repo_dir}"],
    "access_grants": ["command(gh pr list)", "command(gh pr checks)"]
  }
}
```

## Options / Props

Additional Automation fields (on top of the `schedule` builtin with `agentapi new-conversation`):

| Name | Type | Description |
| --- | --- | --- |
| `arguments` | array of objects | Optional. Inputs you provide when you turn the automation on. Each entry has a `key`, a `description`, and either a `string_arg` (text, with an optional `default_value`) or a `workspace_arg` (a workspace folder). Reference a value as `${key}` in other string fields, such as `args`, `env`, or `agent_permissions`. |
| `agent_permissions` | object | Optional. What the unattended agent may do without asking. |
| `agent_permissions.workspace_uris` | array of strings | Folder URIs the agent can access. |
| `agent_permissions.access_grants` | array of strings | Scoped, pre-approved permissions, such as `command(gh issue list)`, `read_file(/abs/path)`, `write_file(/abs/path)`, `mcp(<server>/<tool>)`, or `read_url(github.com)`. |

`agentapi` subcommands (the executable is automatically added to the sidecar's path):

| Subcommand | Description |
| --- | --- |
| `agentapi new-conversation <prompt>` | Creates a new conversation in the sidecar's dedicated project. |
| `agentapi send-message <conversation_id> <prompt>` | Sends a message to an existing conversation. |

## Notes

- Available on: Antigravity App.
- The first `schedule` argument is a standard five-field cron expression. The remaining arguments are the command and arguments to run on that schedule. To pin the schedule to a timezone, prefix the expression with `CRON_TZ=<IANA zone>` (for example, `CRON_TZ=America/Los_Angeles 0 9 * * 1`).
- For `"builtin": "schedule"`, keep `restart_policy` at `always` (the default). `on-failure` and `never` only apply to one-shot `command` sidecars.
- The `/automation` command creates automations at `~/.gemini/config/sidecars/<automation-id>/sidecar.json`, and they're listed in the **Automations** tab.
- Source: https://antigravity.google/docs/sidecars (retrieved 2026-12-23)

## Related

- [sidecars.md](./sidecars.md)
- [remote-agents-environment.md](./remote-agents-environment.md)
- Antigravity docs (plain text, other scopes): /automation command (https://antigravity.google/docs/commands/automation)
