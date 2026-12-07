---
source: https://geminicli.com/docs/ide-integration/ide-companion-spec
---

# IDE companion plugin specification

Interface specification (last updated November 17, 2026 per the source) for building a companion plugin that enables Gemini CLI's IDE mode in editors other than VS Code (for example JetBrains IDEs, Sublime Text).

## Signature / Usage

The plugin writes a discovery file named `gemini-ide-server-${PID}-${PORT}.json` with this structure:

```json
{
  "port": 12345,
  "workspacePath": "/path/to/project1:/path/to/project2",
  "authToken": "a-very-secret-token",
  "ideInfo": {
    "name": "vscode",
    "displayName": "VS Code"
  }
}
```

The context payload sent in `ide/contextUpdate`:

```typescript
interface IdeContext {
  workspaceState?: {
    openFiles?: File[];
    isTrusted?: boolean;
  };
}

interface File {
  // Absolute path to the file
  path: string;
  // Last focused Unix timestamp (for ordering)
  timestamp: number;
  // True if this is the currently focused file
  isActive?: boolean;
  cursor?: {
    // 1-based line number
    line: number;
    // 1-based character number
    character: number;
  };
  // The text currently selected by the user
  selectedText?: string;
}
```

`openDiff` tool arguments:

```typescript
interface OpenDiffRequest {
  // The absolute path to the file to be diffed.
  filePath: string;
  // The proposed new content for the file.
  newContent: string;
}
```

`closeDiff` tool arguments:

```typescript
interface CloseDiffRequest {
  // The absolute path to the file whose diff view should be closed.
  filePath: string;
}
```

`ide/diffAccepted` notification payload:

```typescript
{
  // The absolute path to the file that was diffed.
  filePath: string;
  // The full content of the file after acceptance.
  content: string;
}
```

`ide/diffRejected` notification payload:

```typescript
{
  // The absolute path to the file that was diffed.
  filePath: string;
}
```

## Options / Props

### I. Communication interface

- Transport: the plugin MUST run a local HTTP server implementing the Model Context Protocol (MCP). Use an existing MCP SDK if available. Expose a single endpoint (for example, `/mcp`). The server MUST listen on a dynamically assigned port (port `0`).
- Discovery: the CLI determines the PID of the IDE it runs in by traversing the process tree, then looks for a discovery file containing this PID in its name.
- File location (POSIX): MUST be `os.tmpdir()/gemini-ide-${UID}/` (`${UID}` is the numeric user ID). MUST create the directory with `0700` permissions, verify with `lstat` that it is not a symbolic link and is owned by `${UID}`, and write the discovery file atomically with `0600` permissions (for example, a temporary file opened with exclusive creation `wx` and mode `0600`, then renamed into place). On Windows, create the file in `os.tmpdir()\gemini\ide\`.
- File naming: `gemini-ide-server-${PID}-${PORT}.json` where `${PID}` is the parent IDE process ID and `${PORT}` is the MCP server port.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `port` | number | yes | The port of the MCP server. |
| `workspacePath` | string | yes | All open workspace root paths delimited by the OS-specific path separator (`:` for Linux/macOS, `;` for Windows). If the CLI's working directory is not a sub-directory of `workspacePath`, the connection is rejected. |
| `authToken` | string | yes | Secret token; the CLI sends it as `Authorization: Bearer <token>` on all requests. |
| `ideInfo` | object | yes | Information about the IDE. |
| `ideInfo.name` | string | yes | Short, lowercase identifier (for example, `vscode`, `jetbrains`). |
| `ideInfo.displayName` | string | yes | User-friendly name (for example, `VS Code`, `JetBrains IDE`). |

- Authentication: the plugin MUST generate a unique, secret token, put it in the discovery file, and validate it on every request, rejecting unauthorized ones.
- Tie-breaking (recommended): the plugin SHOULD both create the discovery file and set the `GEMINI_CLI_IDE_SERVER_PORT` environment variable in the integrated terminal. With multiple IDE windows open for the same workspace, the CLI uses this variable to identify the correct window's server.

### II. Context interface

The plugin MAY send an `ide/contextUpdate` notification (recommended debounce 50ms) when a file is opened, closed, or focused, or when the cursor position or text selection changes in the active file. The payload MUST be an `IdeContext` object.

- `openFiles` should only include files that exist on disk; virtual files (unsaved files without a path, editor settings pages) MUST be excluded.
- File ordering: the CLI sorts `openFiles` by `timestamp`; the plugin MUST provide an accurate Unix timestamp of last focus.
- Active file: the CLI considers only the most recent file after sorting to be active; it ignores `isActive` on the others and clears their `cursor` and `selectedText`.
- Truncation: the CLI truncates the file list (to 10 files) and `selectedText` (to 16KB). The plugin is also recommended to limit context.

### III. Diffing interface

The plugin MAY expose a diffing interface.

- `openDiff` tool: the plugin MUST register it. It is invoked via `tools/call` with `arguments` as an `OpenDiffRequest`. It MUST immediately return a `CallToolResult`: on success, empty content (`content: []`); on failure, `isError: true` with a `TextContent` block describing the error. The outcome (accept or reject) is communicated asynchronously via notifications.
- `closeDiff` tool: the plugin MUST register it. Arguments are a `CloseDiffRequest`. On success, the response MUST include a single TextContent block containing the file's final content before closing; on failure, `isError: true` with a `TextContent` block.
- `ide/diffAccepted`: the plugin MUST send it when the user accepts the changes. The content may differ from the original `newContent` if the user made manual edits.
- `ide/diffRejected`: the plugin MUST send it when the user rejects the changes (for example, by closing the diff view without accepting).

### IV. Lifecycle interface

- On activation (IDE startup/plugin enabled): start the MCP server, then create the discovery file.
- On deactivation (IDE shutdown/plugin disabled): stop the MCP server, then delete the discovery file.

## Notes

- For VS Code, these features are provided by the official extension (https://marketplace.visualstudio.com/items?itemName=Google.gemini-cli-vscode-ide-companion). This specification is for contributors targeting other editors.
- This is the Gemini CLI companion contract; it is not the protocol of Claude Code, OpenAI Codex (openai-codex) or OpenCode (opencode-usage) IDE integrations, and not ACP.
- Source: https://geminicli.com/docs/ide-integration/ide-companion-spec (v0.72.1, retrieved 2026-12-07)

## Related

- [IDE integration](./ide-integration.md)
- [IDE integration troubleshooting](./ide-integration-troubleshooting.md)
