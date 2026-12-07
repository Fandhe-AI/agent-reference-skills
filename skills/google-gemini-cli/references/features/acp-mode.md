---
source: https://geminicli.com/docs/cli/acp-mode
---

# ACP mode

ACP (Agent Client Protocol) mode is an operational mode of Gemini CLI for programmatic control, primarily for IDE and developer tool integrations. It uses a JSON-RPC protocol over stdio between Gemini CLI and a client.

## Signature / Usage

Start Gemini CLI in ACP mode with the `--acp` flag:

```bash
gemini --acp
```

Enable debugging logs:

```bash
gemini --acp --debug
```

## Options / Props

### Supported methods

| Method | Description |
| --- | --- |
| `initialize` | Establishes the initial connection and lets the client register its MCP server. |
| `authenticate` | Authenticates the user. |
| `newSession` | Starts a new chat session. |
| `loadSession` | Loads a previous session. |
| `prompt` | Sends a prompt to the agent. |
| `cancel` | Cancels an ongoing prompt. |
| `setSessionMode` | Changes the approval level for tool calls (for example, to `auto-approve`). |
| `unstable_setSessionModel` | Changes the model for the current session. |

### Telemetry environment variables

To capture telemetry data to a file:

| Variable | Value |
| --- | --- |
| `GEMINI_TELEMETRY_ENABLED` | `true` |
| `GEMINI_TELEMETRY_TARGET` | `local` |
| `GEMINI_TELEMETRY_OUTFILE` | `/path/to/your/log.json` |

## Notes

- Architecture: the client (your tool) sends requests (for example, prompts) and handles responses and notifications; Gemini CLI is the server, listening for JSON-RPC 2.0 requests over standard input/output. The core of the implementation is in `packages/cli/src/acp/acpClient.ts`.
- Extending with MCP: the client implements an MCP server advertising its tools; during the ACP `initialize` handshake it provides the connection details; Gemini CLI connects, discovers the tools, and exposes them to the model; tool calls are sent to the MCP server. The MCP client logic is in `packages/core/src/tools/mcp-client.ts`.
- When Gemini CLI asks the client for permission to run an MCP tool via `session/request_permission`, the request's `toolCall._meta['gemini-cli'].mcp` contains `server_name` (the configured name under which the MCP server was registered) and `tool_name` (the tool's own name as declared by that server). These fields identify the server; they are not a trust grant.
- File system proxy: when the agent reads or writes files it does so through the ACP client, so the agent only has access to files the client (and the user) explicitly allows.
- Telemetry written to the log file contains detailed information about all events in the agent, including ACP requests and responses. The integration test `integration-tests/acp-telemetry.test.ts` provides a working example.
- Gemini CLI is an ACP-compatible agent found in the ACP Agent Registry (https://agentclientprotocol.com/get-started/registry); this is the Agent Client Protocol, distinct from other products' protocols (Claude Code anthropic-claude-code-surfaces, OpenAI Codex openai-codex, OpenCode opencode-usage).
- Source inconsistency: this page expands ACP as "Agent Client Protocol" and starts it with `--acp`, while the CLI cheatsheet (https://geminicli.com/docs/cli/cli-reference) lists `--experimental-acp` as "Start in ACP (Agent Code Pilot) mode" and the configuration reference (https://geminicli.com/docs/reference/configuration) describes `--acp` as "Agent Communication Protocol (ACP) mode". Each is reproduced as written in the source.
- Source: https://geminicli.com/docs/cli/acp-mode (v0.72.1, retrieved 2026-12-07)

## Related

- [IDE integration](./ide-integration.md)
- [Telemetry](./telemetry.md)
- [Headless mode](./headless-mode.md)
