---
source: https://firebase.google.com/docs/crashlytics/ai-assistance-mcp
---

# Crashlytics MCP tools

Prioritize, debug, and manage issues from an AI development tool through the Firebase MCP server. The feature is experimental.

## Signature / Usage

The commands start the newest `firebase-tools` release each time, with your Firebase credentials. To run a version that you have checked, replace `@latest` with it, for example `@16.0.1`.

Claude Code, MCP server only:

```bash
claude mcp add firebase -- npx -y firebase-tools@latest mcp
```

Codex, MCP server only:

```bash
codex mcp add firebase -- npx -y firebase-tools@latest mcp
```

Cursor, Claude Desktop, and other tools with an `mcpServers` configuration:

```json
{
  "mcpServers": {
    "firebase": {
      "command": "npx",
      "args": ["-y", "firebase-tools@latest", "mcp"]
    }
  }
}
```

VS Code Copilot, `.vscode/mcp.json`:

```json
{
  "servers": {
    "firebase": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "firebase-tools@latest", "mcp"]
    }
  }
}
```

## Options / Props

| Tool | Description |
| --- | --- |
| `crashlytics_get_issue` | Data of one issue |
| `crashlytics_list_events` | Recent events for a filter, with stack traces |
| `crashlytics_batch_get_events` | Specific events by resource name |
| `crashlytics_get_report` | Aggregated events and affected users by dimension |
| `crashlytics_list_notes` | Notes of an issue |
| `crashlytics_create_note` | Adds a note |
| `crashlytics_delete_note` | Deletes a note |
| `crashlytics_update_issue` | Changes the state of an issue |

| Workflow | How |
| --- | --- |
| Guided | Run the MCP command `crashlytics:connect`, then ask for prioritized issues or give an issue ID or URL |
| Free-form | Ask questions; also for tools without support for MCP commands |

## Notes

- The app must already use Crashlytics. Node.js and npm are required.
- The server acts with the credentials of the Firebase CLI (logged-in user or Application Default Credentials). Creating, updating, and deleting changes the project, so review those tool calls.
- Firebase agent skills alone do not contain the MCP server; the official Firebase plugin for Claude Code, Codex, or Cursor does.
- If the Crashlytics tools do not load, for example with Unity or unusual dependency managers, add the argument `--only crashlytics` to the server command.
- Firebase does not charge for the tools. Data use and model costs depend on your AI tool.
- Source: https://firebase.google.com/docs/crashlytics/ai-assistance-mcp (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [AI assistance overview](./ai-assistance.md)
- [Alerts](./alerts.md)
