---
source: https://geminicli.com/docs/cli/tutorials/shell-commands
---

# Execute shell commands

Run commands directly with the `!` prefix, let the agent run builds and tests, manage background processes with `/shells`, and apply safety features such as confirmation prompts and sandboxing.

## Signature / Usage

Run a command directly:

```text
!ls -la
```

Enable sandboxing at startup:

```text
gemini --sandbox
```

View active background shells:

```text
/shells
```

## Options / Props

### Confirmation choices

| Choice | Description |
|--------|-------------|
| Allow once | Runs the command one time. |
| Allow always | Trusts this specific command for the rest of the session. |
| Deny | Stops the agent. |

## Notes

- Prerequisites: Gemini CLI installed and authenticated; basic familiarity with your shell (Bash, Zsh, PowerShell, and so on).
- `!` runs the command immediately and prints output to the terminal. The command and its output are also recorded in the session context so the model can reference them later. Very large outputs may be truncated.
- Shell Mode: type `!` and press **Enter**; everything typed is then sent to the shell until you exit (usually **Esc** or `exit`).
- Run tests and fix failures: prompt `Run the unit tests. If any fail, analyze the error and try to fix the code.` Workflow: Gemini calls `run_shell_command('npm test')`; a confirmation prompt `Allow command 'npm test'? [y/N]` appears; press `y`; on failure Gemini reads the error output, uses `read_file` to inspect the failing test, uses `replace` to fix the bug, and runs `npm test` again.
- Background processes: prompt `Start the React dev server in the background.`; Gemini runs the command (for example `npm run dev`) and detaches it. `/shells` opens a dashboard to view logs or kill runaway processes.
- Interactive commands (like `git add -p` or confirmation prompts) are handled by streaming output; for highly interactive tools (like `vim` or `top`) run them yourself in a separate terminal or with the `!` prefix.
- By default every shell command requested by the agent requires explicit approval.
- Sandboxing runs all shell commands inside a secure Docker container and is strongly recommended for untrusted code or new projects. Source inconsistency: this tutorial names only Docker, while the sandboxing page ([sandbox.md](../features/sandbox.md)) also defines macOS Seatbelt, Podman, and other backends, and the isolation depends on the backend in use; `gemini --sandbox` alone does not guarantee a Docker container. This is Gemini CLI's own sandbox, distinct from Claude Code sandboxing (anthropic-claude-code-admin) and OpenAI Codex sandbox (openai-codex).
- Source: https://geminicli.com/docs/cli/tutorials/shell-commands (v0.72.1)

## Related

- [task-planning.md](./task-planning.md)
- [file-management.md](./file-management.md)
