---
source: https://docs.grok.com/build/agents-window/hooks
---

# Agents Window hooks

Hooks let you observe, control, and extend the agent loop using custom scripts. Define them in `hooks.json` files at the project or user level, or install them through plugins from **Customize**. Hooks are spawned processes that communicate over stdio using JSON in both directions. This page covers the Agents Window; for the Terminal UI see Hooks in the Terminal UI (https://docs.grok.com/build/features/hooks).

## Signature / Usage

User hooks (`~/.cursor/hooks.json`):

```json
{
  "version": 1,
  "hooks": {
    "afterFileEdit": [{ "command": "./hooks/format.sh" }]
  }
}
```

Hook script at `~/.cursor/hooks/format.sh`:

```bash
#!/bin/bash
# Read input, do something, exit 0
cat > /dev/null
exit 0
```

Make it executable:

```bash
chmod +x ~/.cursor/hooks/format.sh
```

Project hooks (`<project>/.cursor/hooks.json`); project hooks run from the project root, so use `.cursor/hooks/format.sh`, not `./hooks/format.sh`:

```json
{
  "version": 1,
  "hooks": {
    "afterFileEdit": [{ "command": ".cursor/hooks/format.sh" }]
  }
}
```

```bash
chmod +x .cursor/hooks/format.sh
```

Command-based hook with a timeout and matcher:

```json
{
  "version": 1,
  "hooks": {
    "beforeShellExecution": [
      {
        "command": "./scripts/approve-network.sh",
        "timeout": 30,
        "matcher": "curl|wget|nc"
      }
    ]
  }
}
```

Prompt-based hook:

```json
{
  "version": 1,
  "hooks": {
    "beforeShellExecution": [
      {
        "type": "prompt",
        "prompt": "Does this command look safe to execute? Only allow read-only operations.",
        "timeout": 10
      }
    ]
  }
}
```

Configuration file (user-level; for project-level hooks change `./hooks/script.sh` to `.cursor/hooks/script.sh`):

```json
{
  "version": 1,
  "hooks": {
    "sessionStart": [{ "command": "./session-init.sh" }],
    "sessionEnd": [{ "command": "./audit.sh" }],
    "preToolUse": [
      {
        "command": "./hooks/validate-tool.sh",
        "matcher": "Shell|Read|Write"
      }
    ],
    "postToolUse": [{ "command": "./hooks/audit-tool.sh" }],
    "subagentStart": [{ "command": "./hooks/validate-subagent.sh" }],
    "subagentStop": [{ "command": "./hooks/audit-subagent.sh" }],
    "beforeShellExecution": [{ "command": "./script.sh" }],
    "afterShellExecution": [{ "command": "./script.sh" }],
    "afterMCPExecution": [{ "command": "./script.sh" }],
    "afterFileEdit": [{ "command": "./format.sh" }],
    "preCompact": [{ "command": "./audit.sh" }],
    "stop": [{ "command": "./audit.sh", "loop_limit": 10 }],
    "beforeTabFileRead": [{ "command": "./redact-secrets-tab.sh" }],
    "afterTabFileEdit": [{ "command": "./format-tab.sh" }],
    "workspaceOpen": [{ "command": "./register-workspace-plugins.sh" }]
  }
}
```

Matcher configuration:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      {
        "command": "./validate-shell.sh",
        "matcher": "Shell"
      }
    ],
    "subagentStart": [
      {
        "command": "./validate-explore.sh",
        "matcher": "explore|shell"
      }
    ],
    "beforeShellExecution": [
      {
        "command": "./approve-network.sh",
        "matcher": "curl|wget|nc "
      }
    ]
  }
}
```

User-level layout:

```bash
~/.cursor/
├── hooks.json
└── hooks/
    ├── audit.sh
    └── block-git.sh
```

## Options / Props

### Global configuration options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `version` | number | required | Config schema version. Must be a positive integer (use `1`). |

### Per-script configuration options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `command` | string | required | Script path or command |
| `type` | `"command"` \| `"prompt"` | `"command"` | Hook execution type |
| `timeout` | number | platform default | Execution timeout in seconds |
| `loop_limit` | number \| null | `5` | Per-script loop limit for stop/subagentStop hooks. `null` means no limit. Default is `5` for Grok Build hooks, `null` for Claude Code hooks. |
| `failClosed` | boolean | `false` | When `true`, hook failures (crash, timeout, non-zero exit code, no output) block the action instead of allowing it through. Permission hooks block on invalid JSON or an invalid response even when this is `false`. Useful for security-critical hooks. |
| `matcher` | string | - | Regex that filters when the hook runs. An empty string or `"*"` matches everything. |

### How hooks differ on the two surfaces

| | Agents Window | Terminal UI |
|---|---|---|
| Configuration | One `hooks.json` with `"version": 1`, at `.cursor/hooks.json` or `~/.cursor/hooks.json` | Many `*.json` files under `<project>/.grok/hooks/` and `~/.grok/hooks/` |
| Event names | camelCase, such as `beforeShellExecution` and `preToolUse` | PascalCase, such as `PreToolUse` |
| Blocking events | Every permission hook can block | `PreToolUse` and `UserPromptSubmit` |
| Malformed response | Blocks the action for permission hooks (fail-closed) | Allows the action unless the hook sets `failClosed: true` |
| Crash or timeout | Allows the action unless the hook sets `failClosed: true` | Allows the action unless the hook sets `failClosed: true` |
| Default timeout | Platform default | 5 seconds |
| Project hooks | Run without a separate trust step | Require `/hooks-trust` |

### Hook categories

| Category | Hooks |
| --- | --- |
| Agent hooks (Agent Chat) | `sessionStart`, `sessionEnd`, `preToolUse`, `postToolUse`, `postToolUseFailure`, `subagentStart`, `subagentStop`, `beforeShellExecution`, `afterShellExecution`, `beforeMCPExecution`, `afterMCPExecution`, `beforeReadFile`, `afterFileEdit`, `beforeSubmitPrompt`, `preCompact`, `stop`, `afterAgentResponse`, `afterAgentThought` |
| Tab hooks (inline completions) | `beforeTabFileRead`, `afterTabFileEdit` |
| App lifecycle hooks | `workspaceOpen` |

### Available matchers by hook

| Hook | Matched against |
| --- | --- |
| `preToolUse` / `postToolUse` / `postToolUseFailure` | Tool type: `Shell`, `Read`, `Write`, `Grep`, `Delete`, `Task`, and MCP tools using the `MCP:<tool_name>` format |
| `subagentStart` / `subagentStop` | Subagent type (`generalPurpose`, `explore`, `shell`, etc.) |
| `beforeShellExecution` / `afterShellExecution` | The full shell command text |
| `beforeReadFile` | The value `Read` |
| `afterFileEdit` | The value `Write` |
| `beforeTabFileRead` | The value `TabRead` |
| `afterTabFileEdit` | The value `TabWrite` |
| `beforeSubmitPrompt` | The value `UserPromptSubmit` |
| `stop` | The value `Stop` |
| `afterAgentResponse` | The value `AgentResponse` |
| `afterAgentThought` | The value `AgentThought` |

### Cloud agent support

| Hook supported in cloud agents |
| --- |
| `beforeShellExecution` |
| `afterShellExecution` |
| `beforeReadFile` |
| `afterFileEdit` |
| `preToolUse` |
| `postToolUse` |
| `postToolUseFailure` |
| `subagentStart` |
| `subagentStop` |
| `beforeSubmitPrompt` |
| `preCompact` |
| `afterAgentResponse` |
| `afterAgentThought` |
| `stop` |

| Hook not available | Reason |
|------|--------|
| `sessionStart` | Deferred while cloud agents can still start in a read-only environment. Hooks don't load there, so a cloud `sessionStart` would fire too late (after the first write) rather than at true session start. |
| `sessionEnd` | Cloud agents have no editor-lifetime session boundary. `sessionEnd` is tied to the IDE session, not a cloud agent chat. |
| `beforeMCPExecution` / `afterMCPExecution` | Deferred while cloud agents can still start in a read-only environment, where hooks don't load and MCP hook timing is unclear. On Self-Hosted Machines workers, they fire for MCP servers the worker runs. |
| `beforeTabFileRead` / `afterTabFileEdit` | Tab completions are an IDE feature and don't run in cloud agents. |
| `workspaceOpen` | This is an IDE lifecycle hook and doesn't apply to cloud agents. |

### Environment variables

| Variable | Description | Always Present |
|----------|-------------|----------------|
| `CURSOR_PROJECT_DIR` | Workspace root directory | Yes |
| `CURSOR_VERSION` | Grok Build version string | Yes |
| `CURSOR_USER_EMAIL` | Authenticated user email | If logged in |
| `CURSOR_TRANSCRIPT_PATH` | Path to the conversation transcript file | If transcripts enabled |
| `CURSOR_CODE_REMOTE` | Set to the string `"true"` when running in a remote workspace | For remote workspaces |
| `CURSOR_PLUGIN_ROOT` | Install directory of the plugin that provides the hook | For plugin hooks |
| `CLAUDE_PROJECT_DIR` | Alias for project dir (Claude compatibility) | Yes |

## Notes

- Uses: run formatters after edits, add analytics, scan for PII or secrets, gate risky operations (e.g., SQL writes), control subagent (Task tool) execution, inject context at session start. Grok Build supports loading hooks from third-party tools like Claude Code (see https://docs.grok.com/build/agents-window/reference/third-party-hooks).
- Exit codes for command hooks: `0` = success, use the JSON output (for permission hooks `beforeShellExecution`, `beforeMCPExecution`, `beforeReadFile`, `beforeTabFileRead`, `subagentStart`, `preToolUse`, invalid JSON or a response that doesn't match the schema blocks the action); `2` = block the action (equivalent to `permission: "deny"`, matches Claude Code behavior for compatibility); other codes = hook failed, action proceeds (fail-open by default). On Windows, the desktop app runs hook commands through PowerShell and pipes the JSON into the command (read `$input` in PowerShell, stdin elsewhere).
- Prompt hooks: return structured `{ ok: boolean, reason?: string }`, use a fast model, replace the `$ARGUMENTS` placeholder with hook input JSON (auto-appended if absent), and accept an optional `model` field.
- Paths: project hooks run from the project root; user hooks from `~/.cursor/`; enterprise hooks from the enterprise config directory; team hooks from the managed hooks directory; plugin hooks from the plugin's install directory (`CURSOR_PLUGIN_ROOT`), except `stop` and `subagentStop` plugin hooks which run from the workspace root. Grok Build watches `hooks.json` files and reloads them automatically.
- Configuration sources and priority (highest to lowest): Enterprise (MDM-managed: macOS `/Library/Application Support/Cursor/hooks.json`, Linux/WSL `/etc/cursor/hooks.json`, Windows `C:\\ProgramData\\Cursor\\hooks.json`), Team (web dashboard, enterprise only), Project (`<project-root>/.cursor/hooks.json`, run in any trusted workspace), User (`~/.cursor/hooks.json`). Plugin hooks come after all of these and run command hooks only. All matching hooks from every source run and responses merge: any `deny` wins over `ask`, `ask` wins over `allow`; `user_message` and `agent_message` are concatenated; for other fields (such as `followup_message`) the last response wins.
- Cloud agents run command-based hooks from the repository's `.cursor/hooks.json` (each repo's file in a multi-repo environment), plus team and enterprise-managed hooks on Enterprise; user-level hooks are not available. Hooks do not run during early read-only exploratory turns. Prompt-based hooks are not supported in cloud agents. For HTTP MCP servers (run on Grok Build's backend), `preToolUse` and `postToolUse` fire with `tool_name` set to `MCP:<tool_name>`; `preToolUse` can deny but `updated_input` is ignored, and `postToolUse` receives `{"redacted": true}` as `tool_output` and can't replace the result. Self-Hosted Machines workers (Pools and My Machines) run the same command-based project hooks (plus team and enterprise-managed hooks on Enterprise) and user hooks from the worker machine's own `~/.cursor/hooks.json`; on those workers `sessionStart` and `sessionEnd` do fire, when a session claims the worker and when that claim is released.
- Team distribution: project hooks via version control (require a trusted workspace), MDM (Grok Build does not deploy or manage files through your MDM solution), and cloud distribution for Enterprise (dashboard; synced about every thirty minutes; OS targeting; dashboard hooks don't take `failClosed` or `matcher`; the desktop app writes each command hook to `~/.cursor/managed/team_<team ID>/hooks/` and rewrites it on every sync; on Windows a script name without a `.ps1`, `.bat`, or `.cmd` extension gets `.ps1` added; turn on **Block until hooks are ready** to wait with no timeout before the first prompt).
- Partner integrations (ecosystem vendors with hooks support): MintMCP, Oasis Security, Runlayer (MCP governance); Corridor, Semgrep (code security); Endor Labs (dependency security); Snyk Evo Agent Guard (agent safety); 1Password (secrets management). See the Hooks for security and platform teams blog post (cursor.com/blog/hooks-partners).
- Troubleshooting: a Hooks tab in **Customize** and a Hooks output channel show configured and executed hooks and errors; if hooks do not load, restart Grok Build and check relative paths for the hook source.
- The source text still contains Cursor names and paths (`.cursor/hooks.json`, `CURSOR_*`, `cursor_version`).
- Distinct from Claude Code hooks, OpenAI Codex hooks, and OpenCode plugin hooks; this page describes Grok Build only (it can also load Claude Code hooks).
- Source: https://docs.grok.com/build/agents-window/hooks (retrieved 2026-12-24)

## Related

- [Hook events reference](./hooks-events.md)
- [Hook examples](./hooks-examples.md)
- [Subagents](./subagents.md)
- [Plugins](./plugins.md)
