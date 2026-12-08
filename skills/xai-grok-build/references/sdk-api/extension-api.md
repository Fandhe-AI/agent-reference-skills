---
source: https://docs.grok.com/build/agents-window/extension-api
---

# Extension API (vscode.cursor)

Grok Build exposes extension APIs under `vscode.cursor` for programmatic configuration: register MCP servers and plugin paths from VS Code extensions without editing config files.

## Signature / Usage

Type definitions to copy into your extension project:

```typescript
declare module "vscode" {
  export namespace cursor {
    export namespace mcp {
      export interface StdioServerConfig {
        name: string;
        server: {
          command: string;
          args: string[];
          env: Record<string, string>;
        };
      }

      export interface RemoteServerConfig {
        name: string;
        server: {
          url: string;
          /**
           * Optional HTTP headers to include with every request to this server
           * (e.g. for authentication).
           */
          headers?: Record<string, string>;
        };
      }

      export type ExtMCPServerConfig = StdioServerConfig | RemoteServerConfig;

      /**
       * Register an MCP server that Grok Build can communicate with.
       * Supports HTTP(S) (SSE/streamable HTTP) and local stdio processes.
       */
      export const registerServer: (config: ExtMCPServerConfig) => void;
      export const unregisterServer: (serverName: string) => void;
    }

    export namespace plugins {
      /**
       * Register a directory as a plugin source. Grok Build discovers and loads
       * any valid plugins in this directory.
       */
      export const registerPath: (path: string) => void;
      export const unregisterPath: (path: string) => void;
    }
  }
}
```

### MCP servers

```typescript
vscode.cursor.mcp.registerServer(config: ExtMCPServerConfig): void
```

```typescript
vscode.cursor.mcp.unregisterServer(serverName: string): void
```

```typescript
vscode.cursor.mcp.registerServer({
  name: "my-remote-server",
  server: {
    url: "https://api.example.com/mcp",
    headers: {
      Authorization: "Bearer your-token-here",
      "X-API-Key": "your-api-key",
    },
  },
});
```

```typescript
vscode.cursor.mcp.registerServer({
  name: "my-local-server",
  server: {
    command: "python",
    args: ["-m", "my_mcp_server"],
    env: {
      API_KEY: "your-api-key",
      DEBUG: "true",
    },
  },
});
```

```typescript
vscode.cursor.mcp.registerServer({
  name: "nodejs-server",
  server: {
    command: "npx",
    args: ["-y", "@company/mcp-server"],
    env: {
      NODE_ENV: "production",
      CONFIG_PATH: "/path/to/config",
    },
  },
});
```

```typescript
vscode.cursor.mcp.unregisterServer("my-remote-server");
```

```typescript
if (!isServerRegistered("my-server")) {
  vscode.cursor.mcp.registerServer({
    name: "my-server",
    server: {
      url: "https://api.example.com/mcp",
    },
  });
}
```

### Plugin paths

```text
my-extension/cursor-plugins/team-tools/
├── skills/
│   └── deploy-helper/
│       └── SKILL.md
└── rules/
    └── coding-standards.mdc
```

```typescript
vscode.cursor.plugins.registerPath(path: string): void
```

```typescript
vscode.cursor.plugins.unregisterPath(path: string): void
```

```typescript
import * as vscode from "vscode";
import * as path from "path";

export function activate(context: vscode.ExtensionContext) {
  const pluginsDir = path.join(context.extensionPath, "cursor-plugins");
  vscode.cursor.plugins.registerPath(pluginsDir);

  context.subscriptions.push({
    dispose: () => vscode.cursor.plugins.unregisterPath(pluginsDir),
  });
}
```

```typescript
const workspaceRoot = vscode.workspace.workspaceFolders?.[0]?.uri.fsPath;
if (workspaceRoot) {
  vscode.cursor.plugins.registerPath(
    path.join(workspaceRoot, ".cursor-plugins")
  );
}
```

```typescript
vscode.cursor.plugins.unregisterPath("/path/to/plugins");
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `name` | `string` | Unique identifier for the server |
| `server.url` | `string` | The HTTP endpoint URL (`RemoteServerConfig`) |
| `server.headers` | `Record<string, string>` | Optional HTTP headers for authentication or other purposes (`RemoteServerConfig`) |
| `server.command` | `string` | The executable command (`StdioServerConfig`) |
| `server.args` | `string[]` | Command line arguments (`StdioServerConfig`) |
| `server.env` | `Record<string, string>` | Environment variables (`StdioServerConfig`) |
| `serverName` | `string` | `unregisterServer`: the name of the server to unregister |
| `path` | `string` | `registerPath`: absolute filesystem path to a directory containing plugins; `unregisterPath`: the path to unregister |

## Notes

- MCP registration is useful for enterprise environments, onboarding tools, and automated setup workflows where editing `mcp.json` isn't practical. It supports HTTP(S) (SSE/streamable HTTP) and local stdio processes.
- Plugin paths: extensions can tell Grok Build about plugin locations without requiring users to copy files to `~/.cursor/plugins/local/`. A `.cursor-plugin/plugin.json` manifest is optional; without one, Grok Build uses automatic folder-based discovery and picks up components from `rules/`, `skills/`, `agents/`, `commands/`, `mcp.json`, and `hooks/hooks.json`. For the full manifest schema see the Plugins guide (https://docs.grok.com/build/agents-window/plugins) and the plugins manifest reference page in this category.
- This is the Grok Build (VS Code-based editor) extension API under `vscode.cursor`. It is not related to MCP, plugins or extensions in Claude Code (anthropic-claude-code-extend skill), OpenAI Codex (openai-codex skill) or OpenCode (opencode-usage skill).
- Source: https://docs.grok.com/build/agents-window/extension-api (retrieved 2026-12-07)

## Related

- [Plugins manifest reference](./reference-plugins.md)
- [Overview](./overview.md)
