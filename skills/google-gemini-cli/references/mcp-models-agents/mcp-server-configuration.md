---
source: https://geminicli.com/docs/tools/mcp-server
---

# MCP server configuration

Configure MCP servers in `settings.json` through the top-level `mcpServers` object (per-server definitions) and the `mcp` object (global discovery rules).

## Signature / Usage

### Global MCP settings (`mcp`)

The `mcp` object in your `settings.json` lets you define global rules for all MCP servers.

```json
{
  "mcp": {
    "allowed": ["my-trusted-server"],
    "excluded": ["experimental-server"]
  }
}
```

### Server-specific configuration (`mcpServers`)

The `mcpServers` object is where you define each individual MCP server you want the CLI to connect to.

Adapted (not in the official docs): the source opens this block with `{ ...file contains other config objects`, which is not valid JSON; the note moved out of the block, and the example shows only the `mcpServers` object (a `settings.json` normally contains other top-level objects as well).

```json
{
  "mcpServers": {
    "serverName": {
      "command": "path/to/server",
      "args": ["--arg1", "value1"],
      "env": {
        "API_KEY": "$MY_API_TOKEN"
      },
      "cwd": "./server-directory",
      "timeout": 30000,
      "trust": false
    }
  }
}
```

### Environment variable expansion

Gemini CLI automatically expands environment variables in the `env` block of your MCP server configuration. This lets you securely reference variables defined in your shell or environment without hardcoding sensitive information directly in your `settings.json` file.

The expansion utility supports:

- **POSIX/Bash syntax:** `$VARIABLE_NAME` or `${VARIABLE_NAME}` (supported on all platforms)
- **Windows syntax:** `%VARIABLE_NAME%` (supported only when running on Windows)

If a variable is not defined in the current environment, it resolves to an empty string.

```json
"env": {
  "API_KEY": "$MY_EXTERNAL_TOKEN",
  "LOG_LEVEL": "$LOG_LEVEL",
  "TEMP_DIR": "%TEMP%"
}
```

### Security and environment sanitization

To protect your credentials, Gemini CLI performs environment sanitization when spawning MCP server processes.

#### Automatic redaction

By default, the CLI redacts sensitive environment variables from the base environment (inherited from the host process). This prevents the accidental leakage of sensitive host environment variables (like AWS keys or GitHub tokens) to arbitrary third-party MCP servers that might execute malicious code or log your environment. This includes:

- Core project keys: `GEMINI_API_KEY`, `GOOGLE_API_KEY`, etc.
- Variables matching sensitive patterns: `*TOKEN*`, `*SECRET*`, `*PASSWORD*`, `*KEY*`, `*AUTH*`, `*CREDENTIAL*`.
- Certificates and private key patterns.

#### Explicit overrides

If an environment variable must be passed to an MCP server, you must explicitly state it in the `env` property of the server configuration in `settings.json` (or `mcp_config.json` if configuring standard MCP clients or remote skills). Explicitly defined variables (including those from extensions) are trusted and are **not** subjected to the automatic redaction process.

This follows the security principle that if a variable is explicitly configured by the user for a specific server, it constitutes informed consent to share that specific data with that server.

Example: passing a GitHub token to the official GitHub MCP server (https://github.com/github/github-mcp-server) via `mcp_config.json`:

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@github/github-mcp-server"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "$GITHUB_PERSONAL_ACCESS_TOKEN"
      }
    }
  }
}
```

### Example configurations

#### Python MCP server (stdio)

```json
{
  "mcpServers": {
    "pythonTools": {
      "command": "python",
      "args": ["-m", "my_mcp_server", "--port", "8080"],
      "cwd": "./mcp-servers/python",
      "env": {
        "DATABASE_URL": "$DB_CONNECTION_STRING",
        "API_KEY": "${EXTERNAL_API_KEY}"
      },
      "timeout": 15000
    }
  }
}
```

#### Node.js MCP server (stdio)

```json
{
  "mcpServers": {
    "nodeServer": {
      "command": "node",
      "args": ["dist/server.js", "--verbose"],
      "cwd": "./mcp-servers/node",
      "trust": true
    }
  }
}
```

#### Docker-based MCP server

```json
{
  "mcpServers": {
    "dockerizedServer": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "API_KEY",
        "-v",
        "${PWD}:/workspace",
        "my-mcp-server:latest"
      ],
      "env": {
        "API_KEY": "$EXTERNAL_SERVICE_TOKEN"
      }
    }
  }
}
```

#### HTTP-based MCP server

```json
{
  "mcpServers": {
    "httpServer": {
      "httpUrl": "http://localhost:3000/mcp",
      "timeout": 5000
    }
  }
}
```

#### HTTP-based MCP server with custom headers

```json
{
  "mcpServers": {
    "httpServerWithAuth": {
      "httpUrl": "http://localhost:3000/mcp",
      "headers": {
        "Authorization": "Bearer your-api-token",
        "X-Custom-Header": "custom-value",
        "Content-Type": "application/json"
      },
      "timeout": 5000
    }
  }
}
```

#### MCP server with tool filtering

Adapted (not in the official docs): the fence is labelled `jsonc` instead of `json` because the block keeps the source's `//` comment; Gemini CLI reads `settings.json` with comments stripped, so the block is valid as written.

```jsonc
{
  "mcpServers": {
    "filteredServer": {
      "command": "python",
      "args": ["-m", "my_mcp_server"],
      "includeTools": ["safe_tool", "file_reader", "data_processor"],
      // "excludeTools": ["dangerous_tool", "file_deleter"],
      "timeout": 30000
    }
  }
}
```

## Options / Props

### Global settings (`mcp`)

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `mcp.serverCommand` | string | — | A global command to start an MCP server. |
| `mcp.allowed` | string[] | — | A list of MCP server names to allow. If this is set, only servers from this list (matching the keys in the `mcpServers` object) will be connected to. |
| `mcp.excluded` | string[] | — | A list of MCP server names to exclude. Servers in this list will not be connected to. |

### Required (one of the following)

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `command` | string | — | Path to the executable for Stdio transport. |
| `url` | string | — | SSE endpoint URL (for example, `"http://localhost:8080/sse"`). |
| `httpUrl` | string | — | HTTP streaming endpoint URL. |

### Optional

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `args` | string[] | — | Command-line arguments for Stdio transport. |
| `headers` | object | — | Custom HTTP headers when using `url` or `httpUrl`. |
| `env` | object | — | Environment variables for the server process. Values can reference environment variables using `$VAR_NAME` or `${VAR_NAME}` syntax (all platforms), or `%VAR_NAME%` (Windows only). |
| `cwd` | string | — | Working directory for Stdio transport. |
| `timeout` | number | 600,000 ms (10 minutes) | Request timeout in milliseconds. |
| `trust` | boolean | `false` | When `true`, bypasses all tool call confirmations for this server. |
| `includeTools` | string[] | all tools | List of tool names to include from this MCP server. When specified, only the tools listed here will be available from this server (allowlist behavior). If not specified, all tools from the server are enabled by default. |
| `excludeTools` | string[] | — | List of tool names to exclude from this MCP server. Tools listed here will not be available to the model, even if they are exposed by the server. `excludeTools` takes precedence over `includeTools`. If a tool is in both lists, it will be excluded. |
| `targetAudience` | string | — | The OAuth Client ID allowlisted on the IAP-protected application you are trying to access. Used with `authProviderType: 'service_account_impersonation'`. |
| `targetServiceAccount` | string | — | The email address of the Google Cloud Service Account to impersonate. Used with `authProviderType: 'service_account_impersonation'`. |

## Notes

- Even when explicitly defined, you should avoid hardcoding secrets. Instead, use environment variable expansion (for example, `"MY_KEY": "$MY_KEY"`) to securely pull the value from your host environment at runtime.
- The `trust` option bypasses all confirmation dialogs. Use cautiously and only for servers you completely control.
- Adapted from the official docs: the tool filtering block is labelled `jsonc` because it keeps the source's `//` comment line; Gemini CLI v0.72.1 loads `settings.json` with `JSON.parse(stripJsonComments(content))` (`packages/cli/src/config/settings.ts`), so comments are accepted in that file. Remove the comment if another tool reads the file as strict JSON.
- OAuth and authentication properties are documented in the MCP OAuth page of this category.
- This is the Gemini CLI `settings.json` format; it is distinct from MCP configuration in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- This page says the CLI redacts sensitive variables from the MCP server environment "by default". The general environment variable redaction setting `security.environmentVariableRedaction.enabled` defaults to `false` in the configuration reference (https://geminicli.com/docs/reference/configuration); the docs do not state whether that setting governs MCP server sanitization (see [Environment variable redaction](../configuration-reference/environment-variable-redaction.md)).
- Adapted from the official docs: the source's `mcpServers` example starts with `{ ...file contains other config objects`, which is not valid JSON; the remark is moved out of the block into the Adapted line, and the block contains only the `mcpServers` object.
- Source: https://geminicli.com/docs/tools/mcp-server (v0.72.1, retrieved 2026-12-07)

## Related

- [MCP servers overview](./mcp-overview.md)
- [MCP OAuth and authentication](./mcp-oauth.md)
- [MCP CLI management](./mcp-cli-commands.md)
