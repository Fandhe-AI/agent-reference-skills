---
source: https://geminicli.com/docs/tools/mcp-server
---

# MCP status and troubleshooting

Use the `/mcp` command to inspect server status, understand connection states, override extension-provided servers, and troubleshoot problems.

## Signature / Usage

The `/mcp` command provides comprehensive information about your MCP server setup:

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
/mcp
```

This displays:

- **Server list:** All configured MCP servers
- **Connection status:** `CONNECTED`, `CONNECTING`, or `DISCONNECTED`
- **Server details:** Configuration summary (excluding sensitive data)
- **Available tools:** List of tools from each server with descriptions
- **Discovery state:** Overall discovery process status

Example `/mcp` output:

```
MCP Servers Status:

📡 pythonTools (CONNECTED)
  Command: python -m my_mcp_server --port 8080
  Working Directory: ./mcp-servers/python
  Timeout: 15000ms
  Tools: calculate_sum, file_analyzer, data_processor

🔌 nodeServer (DISCONNECTED)
  Command: node dist/server.js --verbose
  Error: Connection refused

🐳 dockerizedServer (CONNECTED)
  Command: docker run -i --rm -e API_KEY my-mcp-server:latest
  Tools: mcp_dockerizedServer_docker_deploy, mcp_dockerizedServer_docker_status

Discovery State: COMPLETED
```

### Overriding extension configurations

If an MCP server is provided by an extension (for example, the `google-workspace` extension), you can still override its settings in your local `settings.json`. Gemini CLI merges your local configuration with the extension's defaults:

- **Tool lists:** Tool lists are merged securely to ensure the most restrictive policy wins:
  - **Exclusions (`excludeTools`):** Arrays are combined (unioned). If either source blocks a tool, it remains disabled.
  - **Inclusions (`includeTools`):** Arrays are intersected. If both sources provide an allowlist, only tools present in both lists are enabled. If only one source provides an allowlist, that list is respected.
  - **Precedence:** `excludeTools` always takes precedence over `includeTools`.
- **Environment variables:** The `env` objects are merged. If the same variable is defined in both places, your local value takes precedence.
- **Scalar properties:** Properties like `command`, `url`, and `timeout` are replaced by your local values if provided.

```json
{
  "mcpServers": {
    "google-workspace": {
      "excludeTools": ["gmail.send"]
    }
  }
}
```

### Silent-by-default diagnostics

To minimize noise during startup, MCP connection errors for background servers are "silent by default." If issues are detected during startup, a single informational hint will be shown: _"MCP issues detected. Run /mcp list for status."_

Detailed, actionable diagnostics for a specific server are automatically re-enabled when:

1. You run an interactive command like `/mcp list`, `/mcp auth`, etc.
2. The model attempts to execute a tool from that server.
3. You invoke an MCP prompt from that server.

You can also use `gemini mcp list` from your shell to see connection errors for all configured servers.

## Options / Props

### Server status (`MCPServerStatus`)

| Value | Description |
| --- | --- |
| `DISCONNECTED` | Server is not connected or has errors |
| `CONNECTING` | Connection attempt in progress |
| `CONNECTED` | Server is connected and ready |

### Discovery state (`MCPDiscoveryState`)

| Value | Description |
| --- | --- |
| `NOT_STARTED` | Discovery hasn't begun |
| `IN_PROGRESS` | Currently discovering servers |
| `COMPLETED` | Discovery finished (with or without errors) |

## Notes

### Common issues and solutions

- **Server won't connect** (status `DISCONNECTED`): check `command`, `args`, and `cwd`; test the server command manually; check dependencies; review error messages in the CLI output; verify the CLI can execute the server command.
- **No tools discovered** (server connects but no tools): verify your server actually registers tools; confirm it implements MCP tool listing correctly; check stderr output for server-side errors; manually test the tool discovery endpoint.
- **Tools not executing** (discovered but fail during execution): ensure the tool accepts the expected parameters; verify input schemas are valid JSON Schema; check for unhandled exceptions; consider increasing the `timeout` setting.
- **Sandbox compatibility** (servers fail when sandboxing is enabled): use Docker containers that include all dependencies; ensure server executables are available in the sandbox (the default container sandbox image includes Node.js 22 without global `npm`/`npx`; if your MCP server uses `npx`, build a custom image with them, see [Using npm or npx inside the container sandbox](../features/sandbox.md#using-npm-or-npx-inside-the-container-sandbox), or invoke the server entrypoint directly with `node`); configure the sandbox to allow necessary network connections; verify required environment variables are passed through.

### Debugging tips

1. Run the CLI with `--debug` for verbose output (use F12 to open the debug console in interactive mode).
2. MCP server stderr is captured and logged (INFO messages filtered).
3. Test your MCP server independently before integrating.
4. Start with simple tools before adding complex functionality.
5. Use `/mcp` frequently to monitor server status during development.

### Security and performance notes

- The `trust` option bypasses all confirmation dialogs. Use cautiously and only for servers you completely control.
- Be security-aware when configuring environment variables containing API keys or tokens.
- Using broadly scoped personal access tokens can lead to information leakage between repositories.
- The CLI maintains persistent connections to servers that successfully register tools and automatically closes connections to servers providing no tools. MCP servers run as separate processes and consume system resources.
- The `/mcp` display shows disabled servers as "Disabled" (see the MCP CLI management page).
- Distinct from MCP status commands in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/tools/mcp-server (v0.74.1, retrieved 2026-12-23)

## Related

- [MCP discovery and execution](./mcp-discovery-execution.md)
- [MCP CLI management](./mcp-cli-commands.md)
- [MCP OAuth and authentication](./mcp-oauth.md)
