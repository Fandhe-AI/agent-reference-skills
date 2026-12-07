---
source: https://docs.grok.com/build/agents-window/cloud-agent/capabilities#grok-build-cloud-mcp
---

# Grok Build Cloud MCP

A built-in diagnostics server available during Cloud Agent runs. It lets an agent inspect the current run, browse related runs in the same environment, and fetch transcripts, diff metadata, environment details, run events, and setup logs.

## Signature / Usage

Typical diagnostics flow, in order (`run-info`, then `get-events`, `environment-info`, `list-cloud-agents`, `batch-fetch-details`):

```text
run-info
get-events
environment-info
list-cloud-agents
batch-fetch-details
include_events
```

Set `include_events` on `batch-fetch-details` when you need other runs' dashboard events.

## Options / Props

Access and permissions (all tools enforce access checks on every request):

| Role | What you can access |
| :-- | :-- |
| Team admin | List and fetch details (including transcripts) for Cloud Agent runs across the team, for repositories and environments they already have access to |
| Non-admin | Only your own runs and transcripts. You cannot view other team members' chats through this MCP |

What you can inspect:

| Category | Examples |
| :-- | :-- |
| Current run | Run ID, URL, repo, branch, model, owner, lifecycle status, and where the run was started (Grok Build, Slack, GitHub, API, and others) |
| Events | Setup, pull request, artifact, and MCP authentication outcomes shown on the run dashboard. Use `get-events` for the current run, or `batch-fetch-details` with `include_events` for other runs. See the event kinds under Tools. |
| Related runs | Other Cloud Agents in the same environment, or on the same repository when no saved environment is attached |
| Environment | Environment version, full environment config, dashboard URL, and effective egress network policy |
| Transcript | Full user-agent conversation, including tool calls when available |
| Diff metadata | Whether the agent changed code, how much changed, and whether it opened a PR |
| Setup logs | Raw logs from environment setup and image-build steps |

Tools:

| Tool | Purpose |
| :-- | :-- |
| `run-info` | Get the current run's identity, metadata, and URL. Start here. |
| `environment-info` | Get the current run's environment version, config, dashboard URL, effective egress policy, and the Build the run started from. |
| `get-events` | List the current run's dashboard events, oldest first. |
| `rename-chat` | Rename the current run's chat. The new title, up to 200 characters, shows in the agents list and the conversation header. |
| `list-cloud-agents` | Browse Cloud Agent runs visible to you in this environment. Filter by source, status, date, code changes, PR creation, and archived state. |
| `batch-fetch-details` | Fetch details for specific run IDs (`bcId`s). Optionally include transcripts, diff metadata, setup logs, environment info, and run events via `include_events` (writes `events.json` per run; up to 50 runs per batch). |
| `get-automation` | Get an automation's details like name and owner from its ID. |
| `list-environment-builds` | List recent Builds for the current environment and inspect their status. |
| `environment-build-logs` | Download the install and setup logs for a Build. |
| `trigger-environment-build` | Run a test Build with the current configuration or proposed install and start commands. |
| `propose-environment-json` | Present install and start commands for you to review before saving the environment. |
| `take-environment-snapshot` | Snapshot a machine after the agent verifies its environment setup. |
| `check-environment-snapshot` | Check whether an environment snapshot is ready. |
| `request-environment-setup-actions` | Request user actions that block environment setup, such as adding a secret. |

Dashboard event `kind` values from `get-events` and `batch-fetch-details` with `include_events`:

| `kind` | Meaning |
| :-- | :-- |
| `setup_started` | Environment setup began. |
| `setup_completed` | Environment setup finished. |
| `setup_failed` | Environment setup failed. |
| `pr_created` | Pull request opened. |
| `pr_creation_failed` | Pull request creation failed. |
| `artifact_created` | Walkthrough artifact uploaded. |
| `mcp_auth_error` | MCP server authentication failed; its tools were skipped, and the run continued. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/capabilities#grok-build-cloud-mcp (retrieved 2026-12-07)
- This is a Grok Build built-in MCP server; it is not related to MCP servers in Claude Code (skills `anthropic-claude-code-*`), OpenAI Codex (`openai-codex`), or OpenCode (`opencode-usage`).
- Team admins can disable Grok Build Cloud MCP for their team from **MCP Configuration** in team settings (https://grok.com/dashboard/workspace-settings?section=mcp-configuration).
- Cloud Agent conversations can include prompts, code, tool output, and secrets. Even when listing runs in a shared environment, non-admins only see agents they started or own. Service accounts follow the same rules as the user or team context they run under.
- Depending on your MCP client, tool names may include a server prefix (for example, `cursor-cloud-run-info`).

## Related

- [capabilities.md](./capabilities.md)
- [builds.md](./builds.md)
