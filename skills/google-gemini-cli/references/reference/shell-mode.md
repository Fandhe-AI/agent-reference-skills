---
source: https://geminicli.com/docs/reference/commands
---

# Shell mode and passthrough commands (!)

The `!` prefix lets you interact with your system's shell directly from within Gemini CLI.

## Signature / Usage

```text
!ls -la
!git status
```

## Options / Props

| Form | Description |
| --- | --- |
| `!<shell_command>` | Execute the given `<shell_command>` using `bash` on Linux/macOS or `powershell.exe -NoProfile -Command` on Windows (unless you override `ComSpec`). Any output or errors from the command are displayed in the terminal. |
| `!` (toggle shell mode) | Typing `!` on its own toggles shell mode. When active, shell mode uses a different coloring and a "Shell Mode Indicator"; text you type is interpreted directly as a shell command. When exited, the UI reverts to its standard appearance and normal Gemini CLI behavior resumes. |

## Notes

- Commands you execute in shell mode have the same permissions and impact as if you ran them directly in your terminal.
- When a command is executed via `!` or in shell mode, the `GEMINI_CLI=1` environment variable is set in the subprocess's environment, so scripts or tools can detect that they are being run from within Gemini CLI.
- Examples from the source: `!ls -la` executes `ls -la` and returns to Gemini CLI; `!git status` executes `git status` and returns to Gemini CLI.
- Distinct from the `!` shell prefixes of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/reference/commands (v0.72.1, retrieved 2026-12-07)

## Related

- [run-shell-command.md](./run-shell-command.md)
- [at-commands.md](./at-commands.md)
