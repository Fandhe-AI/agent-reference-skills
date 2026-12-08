---
source: https://docs.grok.com/build/agents-window/reference/third-party-hooks
---

# Third Party Hooks

Grok Build loads hooks configured for Claude Code, so the same hook scripts work in both tools. This page covers the Agents Window; the Terminal UI uses the `[compat.claude]` section of `config.toml`.

## Signature / Usage

Claude Code `settings.json`:

Adapted (not in the official docs): the Claude Code `PreToolUse` matcher is `Bash` (Claude Code's shell tool name, which Grok Build maps to `Shell`) instead of `Shell`, so the hook also runs in Claude Code.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "./hooks/validate-shell.sh"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": ".*",
        "hooks": [
          {
            "type": "command",
            "command": "./hooks/audit.sh"
          }
        ]
      }
    ]
  }
}
```

Grok Build native equivalent (`.cursor/hooks.json`):

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      {
        "command": "./hooks/validate-shell.sh",
        "matcher": "Shell"
      }
    ],
    "postToolUse": [
      {
        "command": "./hooks/audit.sh"
      }
    ]
  }
}
```

Exit-code blocking:

Adapted (not in the official docs): the hook reads the command from the stdin JSON (`tool_input.command`) instead of an unset `$COMMAND` variable, and blocks with exit `2` when the input cannot be parsed.

```bash
#!/bin/bash
# Block dangerous commands
input=$(cat)
if ! command=$(printf '%s' "$input" | jq -er '.tool_input.command'); then
  echo '{"permission": "deny", "user_message": "Hook input could not be parsed"}'
  exit 2
fi
if [[ "$command" == *"rm -rf"* ]]; then
  echo '{"permission": "deny", "user_message": "Destructive command blocked"}'
  exit 2
fi
echo '{"permission": "allow"}'
exit 0
```

`PreToolUse` response, nested (Claude Code style) and flat (Grok Build native):

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Blocked by policy",
    "updatedInput": { "command": "npm ci" }
  }
}
```

```json
{
  "permission": "deny",
  "user_message": "Blocked by policy",
  "updated_input": { "command": "npm ci" }
}
```

`Stop` / `SubagentStop` response formats:

```json
{
  "hookSpecificOutput": {
    "decision": "block",
    "reason": "Tasks incomplete, continue working"
  }
}
```

```json
{
  "decision": "block",
  "reason": "Tasks incomplete, continue working"
}
```

```json
{
  "followup_message": "Tasks incomplete, continue working"
}
```

## Options / Props

### Configuration locations

| Location | Path | Description |
| --- | --- | --- |
| Project local | `.claude/settings.local.json` | Project-specific, gitignored overrides |
| Project | `.claude/settings.json` | Project-level hooks, checked into repo |
| User | `~/.claude/settings.json` | User-level hooks, apply globally |

### Hook name mapping

| Claude Code Hook | Grok Build Hook | Supported |
| --- | --- | --- |
| `PreToolUse` | `preToolUse` | Yes |
| `PostToolUse` | `postToolUse` | Yes |
| `UserPromptSubmit` | `beforeSubmitPrompt` | Yes |
| `Stop` | `stop` | Yes |
| `SubagentStop` | `subagentStop` | Yes |
| `SessionStart` | `sessionStart` | Yes |
| `SessionEnd` | `sessionEnd` | Yes |
| `PreCompact` | `preCompact` | Yes |
| `Notification` | - | No |
| `PermissionRequest` | - | No |

### Tool name mapping

| Claude Code Tool | Grok Build Tool | Supported |
| --- | --- | --- |
| `Bash` | `Shell` | Yes |
| `Read` | `Read` | Yes |
| `Write` | `Write` | Yes |
| `Edit` | `Write` | Yes |
| `Grep` | `Grep` | Yes |
| `Task` | `Task` | Yes |
| `WebFetch` | `WebFetch` | Yes |
| `WebSearch` | `WebSearch` | Yes |
| `Glob` | - | No |

### Other supported features

| Feature | Supported |
| --- | --- |
| Command-based hooks (`type: "command"`) | Yes |
| Prompt-based hooks (`type: "prompt"`) | Yes |
| Nested `hookSpecificOutput` responses | Yes |
| Exit code 2 blocking | Yes |
| Tool matchers (regex patterns) | Yes |
| Timeout configuration | Yes |

## Notes

- Requirement: Claude Code hooks load when "Include Third-Party Plugins, Skills, and Other Configs" is enabled in Grok Build Settings, Agents, Third-Party Imports (on by default).
- Priority (highest to lowest): enterprise hooks, team hooks (dashboard), project hooks (`.cursor/hooks.json`), user hooks (`~/.cursor/hooks.json`), Claude project local, Claude project, Claude user. All matching hooks from every source run; on conflicting responses higher-priority sources win during merge. Enterprise-managed hooks and dashboard distribution require an Enterprise plan.
- Response mapping: nested `permissionDecision` maps to `permission`, `permissionDecisionReason` to `user_message`, `updatedInput` to `updated_input`. For `Stop` / `SubagentStop`, `decision: "block"` with a `reason` is an automatic follow-up, equivalent to `followup_message`.
- Exit codes: `0` succeeded (use the JSON output); `2` blocks the action (equivalent to `permission: "deny"`); other codes mean the hook failed and the action proceeds (fail-open).
- Migration: either keep `.claude/settings.json` hooks with the third-party import enabled, or copy them to `.cursor/hooks.json` in the native format for full feature support.
- Limitations: only the native format supports the `subagentStart` hook, loop limit configuration (`loop_limit`), and team/enterprise hook distribution via the dashboard.
- Troubleshooting: if hooks do not load, verify the setting, that `.claude/settings.json` is valid JSON (config files are watched and reloaded; otherwise restart Grok Build); if they run but do not block, ensure exit code `2`, check the JSON schema, and view the Hooks output channel; some behavior may differ between the tools, so test in both.
- These are Grok Build's own hooks and its Claude Code import layer; they are distinct from Claude Code hooks themselves (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex) and OpenCode plugins (opencode-usage).
- Adapted from the official docs: the exit-code example tests `$COMMAND`, which Grok Build does not set; hooks receive their input as JSON on stdin (the hooks page shows `preToolUse` input with `tool_input.command` for `Shell`, https://docs.grok.com/build/agents-window/hooks), so the source script allows every command. The example reads `tool_input.command` with `jq -e` and denies with exit `2` when the field is missing or the input is not JSON.
- Adapted from the official docs: the source's Claude Code `settings.json` uses `"matcher": "Shell"`. Claude Code names its shell tool `Bash`, and the tool name mapping table on the same page maps Claude Code `Bash` to Grok Build `Shell`, so a `Shell` matcher in Claude Code never matches and the validation hook does not run there. The Claude Code example uses `Bash`; the native `.cursor/hooks.json` example keeps `Shell`.
- Source: https://docs.grok.com/build/agents-window/reference/third-party-hooks (retrieved 2026-12-07)

## Related

- [Plugins reference](./reference-plugins.md)
- [permissions.json reference](./reference-permissions.md)
