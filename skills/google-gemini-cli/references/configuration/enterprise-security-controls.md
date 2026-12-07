---
source: https://geminicli.com/docs/cli/enterprise
---

# Enterprise security controls: tools, MCP and sandbox

Settings-based patterns for restricting tool access, managing MCP server catalogs, and enforcing sandboxing in an enterprise deployment.

## Signature / Usage

Allowlisting tools with `tools.core` (the recommended approach). Example: allow only safe, read-only file operations and listing files.

```json
{
  "tools": {
    "core": ["ReadFileTool", "GlobTool", "ShellTool(ls)"]
  }
}
```

## Options / Props

| Setting | Description |
| --- | --- |
| `tools.core` | Allowlist of tools and commands users may execute; anything not on the list is blocked. Recommended. |
| `tools.exclude` | Blocklist of dangerous tools (for example, `ShellTool(rm -rf)`). Deprecated; use the Policy Engine. |
| `security.disableYoloMode` | Set to `true` to prevent bypassing the tool confirmation prompt. Highly recommended in an enterprise environment. |
| `mcp.allowed` | Allowlist of MCP server names. If omitted, Gemini CLI merges and runs any server defined by the user. |
| `mcpServers.<name>.includeTools` / `excludeTools` | Restrict which tools of an MCP server are exposed to the model. |
| `tools.sandbox` | Enforce sandboxing of all tool execution (for example, `docker`). |

## Notes

- `security.disableYoloMode` only disables YOLO mode (including when it is requested by a flag). It does not by itself make every tool call ask for confirmation: other auto-approval paths such as `general.defaultApprovalMode` set to `auto_edit`, MCP servers with `trust: true`, and tool names listed in `tools.allowed` (which bypass the confirmation dialog) still run without a prompt, so restrict those settings too when confirmations are required.
### Blocklisting with `excludeTools` (Deprecated)

Deprecated: use the Policy Engine for more robust control. Example: prevent the use of the shell tool for removing files.

```json
{
  "tools": {
    "exclude": ["ShellTool(rm -rf)"]
  }
}
```

Blocklisting is less secure than allowlisting with `tools.core`, as it relies on blocking known-bad commands, and clever users may find ways to bypass simple string-based blocks. Allowlisting is the recommended approach.

### Disabling YOLO mode

Disabling YOLO mode at the policy level ensures users cannot bypass the confirmation prompt for tool execution. Example: force all tool executions to require user confirmation.

```json
{
  "security": {
    "disableYoloMode": true
  }
}
```

### How MCP server configurations are merged

Gemini CLI loads `settings.json` files from three levels: System, Workspace, and User. The `mcpServers` objects are merged: the lists of servers from all levels are combined into a single list, and if a server with the same name is defined at multiple levels, the definition from the highest-precedence level is used. The order of precedence is System > Workspace > User. A user cannot override a server already defined in system-level settings, but can add new servers with unique names.

### Restricting tools within an MCP server

Use `includeTools` and `excludeTools` within a server's definition. Following least privilege, `includeTools` (an allowlist of only the necessary tools) is highly recommended. Example: only allow the `code-search` and `get-ticket-details` tools from a third-party MCP server, even if the server offers other tools like `delete-ticket`.

```json
{
  "mcp": {
    "allowed": ["third-party-analyzer"]
  },
  "mcpServers": {
    "third-party-analyzer": {
      "command": "/usr/local/bin/start-3p-analyzer.sh",
      "includeTools": ["code-search", "get-ticket-details"]
    }
  }
}
```

### More secure pattern: define and add to allowlist in system settings

To create a centrally-managed catalog of tools, complete all of these steps in the system-level `settings.json`:

1. Define the full configuration for every approved server in the `mcpServers` object, so that the system-level definition takes precedence even if a user defines a server with the same name.
2. Add the names of those servers to an allowlist using `mcp.allowed`. This prevents users from running any servers not on the list. If you omit this setting, Gemini CLI merges and runs any server defined by the user.
3. Lock down executable and directory permissions for every local command referenced in `mcpServers`. Each executable script or binary, its parent directories, and any scripts or dependencies it invokes must be owned by `root` (or `SYSTEM` or `Administrators` on Windows) and must not be writable by non-administrative users or shared user groups.

Example system `settings.json`:

```json
{
  "mcp": {
    "allowed": ["corp-data-api", "source-code-analyzer"]
  },
  "mcpServers": {
    "corp-data-api": {
      "command": "/usr/local/bin/start-corp-api.sh",
      "timeout": 5000
    },
    "source-code-analyzer": {
      "command": "/usr/local/bin/start-analyzer.sh"
    }
  }
}
```

Any server a user defines is either overridden by the system definition (same name) or blocked because its name is not in `mcp.allowed`.

Gemini CLI skips system-configured MCP servers whose local command or script path fails ownership or write-permission checks and logs a startup security warning. Ensure any secondary scripts, binaries, and dependencies invoked inside wrapper scripts are also locked down. Because `mcp.allowed` automatically approves tool calls from listed servers, restrict exposed tools with `includeTools`, pin absolute binary paths inside wrapper scripts, or enforce remote (`sse` or `http`) server allowlists with Enterprise Admin Controls.

### Less secure pattern: omitting the allowlist

If the administrator defines `mcpServers` but does not specify `mcp.allowed`, users may add their own servers in their local `settings.json`, since there is no list to filter the merged results.

```json
{
  "mcpServers": {
    "corp-data-api": {
      "command": "/usr/local/bin/start-corp-api.sh"
    }
  }
}
```

### Enforcing sandboxing

Sandboxing isolates tool execution in a containerized environment. Example: force all tool execution to happen within a Docker sandbox.

```json
{
  "tools": {
    "sandbox": "docker"
  }
}
```

A custom, hardened Docker image can be specified by building a custom `sandbox.Dockerfile` as described in the Sandboxing documentation.

- Gemini CLI's `mcpServers` and tool allowlists are its own settings; they are distinct from MCP and permission configuration in Claude Code (anthropic-claude-code-extend / anthropic-claude-code-admin skills), OpenAI Codex (openai-codex skill) and OpenCode (opencode-usage skill). For the protocol itself see the mcp-spec skill.
- Source: https://geminicli.com/docs/cli/enterprise (v0.72.1)

## Related

- [Enterprise configuration: system settings](./enterprise-configuration.md)
- [Enterprise admin controls](./enterprise-admin-controls.md)
- [Enterprise network, telemetry and authentication](./enterprise-network-auth.md)
