---
source: https://geminicli.com/docs/cli/cli-reference/
---

# CLI Commands and Flags

Commands for starting sessions, resuming and managing sessions, worktrees, and ACP mode.

## Signature / Usage

### Start and query

- Interactive REPL: `gemini`
- Non-interactive query: `gemini -p "summarize README.md"`
- Query and continue interactively: `gemini "explain this project"`
- Execute and continue interactively: `gemini -i "What is the purpose of this project?"`
- Update to latest version: `gemini update`

```bash
cat error.log | gemini -p "Explain why this failed"
```

### Resume sessions

- Continue most recent session: `gemini -r "latest"`
- Continue with a new prompt: `gemini -r "latest" "Check for type errors"`
- Resume by ID: `gemini -r "abc123" "Finish this PR"`

```bash
gemini --resume
```

```bash
gemini --resume 1
```

```bash
gemini --resume a1b2c3d4-e5f6-7890-abcd-ef1234567890
```

### List and delete sessions

```bash
gemini --list-sessions
```

> **Warning**: Deleting a session is irreversible.

```bash
gemini --delete-session 2
```

### Git worktree sessions

Requires `experimental.worktrees: true` in settings.

```bash
gemini --worktree feature-search
```

```bash
gemini --worktree
```

```bash
cd .gemini/worktrees/feature-search
gemini --resume <session_id>
```

### Approval mode, sandbox, and output format

- `--approval-mode` choices: `default`, `auto_edit`, `yolo`, `plan`
- Plan mode headless example:

```bash
gemini --approval-mode plan -p "Analyze telemetry and suggest improvements"
```

> **Warning**: `--yolo` (deprecated; use `--approval-mode=yolo`) auto-approves all actions. Use it only in disposable environments.

### Show version and ACP mode

```bash
gemini --version
```

```bash
gemini --acp
```

```bash
gemini --acp --debug
```

### Interactive slash commands

- `/skills reload`, `/agents reload`, `/commands list`, `/commands reload`
- `/memory reload`, `/mcp reload`, `/extensions reload`
- `/help`, `/quit`

```text
/resume
```

```text
/resume save decision-point
/resume list
/resume resume decision-point
```

## Notes

- Positional `query` defaults to interactive mode in a TTY; use `-p/--prompt` for non-interactive execution.
- `--experimental-acp` is listed in the cheatsheet; the ACP mode page uses `--acp`.
- Source inconsistency: the docs expand ACP as "Agent Code Pilot" (cheatsheet), "Agent Communication Protocol" (configuration reference) and "Agent Client Protocol" (ACP mode page). Each is reproduced as written in the source.
- This CLI is Google's Gemini CLI; its sessions, ACP mode, and plan mode are distinct from Claude Code, OpenAI Codex, and OpenCode.
- Source: https://geminicli.com/docs/cli/cli-reference/ (v0.72.1); https://geminicli.com/docs/cli/session-management/ (v0.72.1); https://geminicli.com/docs/cli/git-worktrees/ (v0.72.1); https://geminicli.com/docs/cli/acp-mode/ (v0.72.1); https://geminicli.com/docs/cli/plan-mode/ (v0.72.1)

## Related

- [headless.md](./headless.md)
- [sandbox.md](./sandbox.md)
- [mcp.md](./mcp.md)
