---
source: https://geminicli.com/docs/hooks#configuration
---

# Hooks configuration, environment, and management

Hooks are configured in `settings.json`; Gemini CLI merges configuration from multiple layers.

## Signature / Usage

Adapted (not in the official docs): `$GEMINI_PROJECT_DIR` is wrapped in escaped double quotes so the command still runs when the project path contains spaces.

```json
{
  "hooks": {
    "BeforeTool": [
      {
        "matcher": "write_file|replace",
        "hooks": [
          {
            "name": "security-check",
            "type": "command",
            "command": "\"$GEMINI_PROJECT_DIR\"/.gemini/hooks/security.sh",
            "timeout": 5000
          }
        ]
      }
    ]
  }
}
```

Managing hooks (interactive):

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
/hooks panel
```

## Options / Props

Precedence of settings layers (highest to lowest):

| # | Layer |
| --- | --- |
| 1 | Project settings: `.gemini/settings.json` in the current directory. |
| 2 | User settings: `~/.gemini/settings.json`. |
| 3 | System settings: `/etc/gemini-cli/settings.json`. |
| 4 | Extensions: Hooks defined by installed extensions. |

Hook configuration fields:

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | The execution engine. Currently only `"command"` is supported. |
| `command` | string | Yes\* | The shell command to execute. (Required when `type` is `"command"`). |
| `name` | string | No | A friendly name for identifying the hook in logs and CLI commands. |
| `timeout` | number | No | Execution timeout in milliseconds (default: 60000). |
| `description` | string | No | A brief explanation of the hook's purpose. |

Environment variables (hooks run with a sanitized environment):

| Variable | Description |
| --- | --- |
| `GEMINI_PROJECT_DIR` | The absolute path to the project root. |
| `GEMINI_PLANS_DIR` | The absolute path to the plans directory. |
| `GEMINI_SESSION_ID` | The unique ID for the current session. |
| `GEMINI_CWD` | The current working directory. |
| `CLAUDE_PROJECT_DIR` | (Alias) Provided for compatibility. |

Management commands:

| Command | Purpose |
| --- | --- |
| `/hooks panel` | View hooks. |
| `/hooks enable-all` or `/hooks disable-all` | Enable/Disable all. |
| `/hooks enable <name>` or `/hooks disable <name>` | Toggle individual. |

## Notes

- Adapted from the official docs: the source writes `"command": "$GEMINI_PROJECT_DIR/.gemini/hooks/..."`; the command string is run by a shell, so the example quotes `$GEMINI_PROJECT_DIR` (`\"$GEMINI_PROJECT_DIR\"/...`) to keep project paths with spaces as one argument.
- `CLAUDE_PROJECT_DIR` is only a compatibility alias; Gemini CLI hooks are not Claude Code hooks (anthropic-claude-code-extend), and are also distinct from OpenAI Codex (openai-codex) and OpenCode (opencode-usage) hooks.
- Extensions define hooks in `hooks/hooks.json` rather than `gemini-extension.json`.
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/hooks (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-overview.md](./hooks-overview.md)
- [hooks-reference-schema.md](./hooks-reference-schema.md)
- [hooks-security.md](./hooks-security.md)
