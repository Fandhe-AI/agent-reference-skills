---
source: https://geminicli.com/docs/tools/shell
---

# Shell tool (`run_shell_command`)

The `run_shell_command` tool allows the Gemini model to execute commands directly on your system's shell. It is the primary mechanism for the agent to interact with your environment beyond simple file edits.

## Signature / Usage

Enabling interactive commands in `settings.json`:

```json
{
  "tools": {
    "shell": {
      "enableInteractiveShell": true
    }
  }
}
```

Showing color in output:

```json
{
  "tools": {
    "shell": {
      "showColor": true
    }
  }
}
```

Setting the pager:

```json
{
  "tools": {
    "shell": {
      "pager": "less"
    }
  }
}
```

Allow only specific command prefixes (`git status`: Allowed; `npm install`: Allowed; `ls -l`: Blocked):

```json
{
  "tools": {
    "core": ["run_shell_command(git)", "run_shell_command(npm)"]
  }
}
```

Block specific command prefixes (`rm -rf /`: Blocked; `git status`: Allowed; `npm install`: Allowed):

```json
{
  "tools": {
    "core": ["run_shell_command"],
    "exclude": ["run_shell_command(rm)"]
  }
}
```

## Options / Props

### Arguments

| Name | Type | Description |
| --- | --- | --- |
| `command` | string, required | The exact shell command to execute. |
| `description` | string, optional | A brief description shown to the user for confirmation. |
| `dir_path` | string, optional | The absolute path or relative path from workspace root where the command runs. |
| `is_background` | boolean, optional | Whether to move the process to the background immediately after starting. |

### Return values

The tool returns a JSON object containing: `Command` (the executed string), `Directory` (the execution path), `Stdout` / `Stderr` (the output streams), `Exit Code` (the process return code), `Background PIDs` (PIDs of any started background processes).

### Settings

| Setting | Type | Description |
| --- | --- | --- |
| `tools.shell.enableInteractiveShell` | boolean | Uses `node-pty` for real-time interaction. |
| `tools.shell.showColor` | boolean | Preserves ANSI colors in output. Only applies when `tools.shell.enableInteractiveShell` is enabled. |
| `tools.shell.pager` | string | Custom pager for the shell output. The default pager is `cat`. Only applies when `tools.shell.enableInteractiveShell` is enabled. |
| `tools.shell.inactivityTimeout` | number | Seconds to wait for output before killing the process. |
| `tools.core` | array | Allowlist. To restrict `run_shell_command` to specific commands, add entries in the format `run_shell_command(<command>)`. Including the generic `run_shell_command` acts as a wildcard, allowing any command not explicitly blocked. |
| `tools.exclude` | array | **[DEPRECATED]** Blocklist in the format `run_shell_command(<command>)`; use the Policy Engine instead. |

## Notes

- On Windows, commands execute with `powershell.exe -NoProfile -Command`. On other platforms, they execute with `bash -c`.
- Policy engine shorthands: `commandPrefix` (matches if the `command` argument starts with a given string) and `commandRegex` (matches if the `command` argument matches a given regular expression, RE2 syntax) are syntactic sugar for combining `toolName = "run_shell_command"` with an `argsPattern` in a policy TOML file. They are NOT arguments of `run_shell_command` itself.
- Interactive commands: the tool supports interactive commands by integrating a pseudo-terminal (pty), so you can run text editors (`vim`, `nano`), terminal-based UIs (`htop`), and interactive version control operations (`git rebase -i`). To focus on the interactive shell, press `Tab`. If `node-pty` is not available, it falls back to the `child_process` implementation, which does not support interactive commands.
- Environment: the tool sets `GEMINI_CLI=1` in the subprocess's environment so scripts can detect they run from within Gemini CLI.
- Background processes: when a command is run in the background with `&`, the tool returns immediately and the process continues to run in the background; `Background PIDs` contains the process ID.
- Security: be cautious when executing commands, especially those constructed from user input. Check the `Stderr`, `Error`, and `Exit Code` fields to determine if a command executed successfully.
- The `tools.core` setting is an allowlist for ALL built-in tools, not just shell commands. When you set `tools.core` to any value, only the tools explicitly listed will be enabled (including `read_file`, `write_file`, `glob`, `grep_search`, `list_directory`, `replace`, etc.).
- Validation logic: (1) command chaining is disabled: commands chained with `&&`, `||`, or `;` are split and each part is validated separately; if any part is disallowed, the entire command is blocked. (2) Prefix matching: if you allow `git`, you can run `git status` or `git log`. (3) Blocklist precedence: the `tools.exclude` list is always checked first; if a command prefix is in both `tools.core` and `tools.exclude`, it is blocked.
- Use cases: running build scripts and test suites; initializing or managing version control systems; installing project dependencies; starting development servers or background watchers.
- See the Shell commands tutorial and the Sandboxing guide to isolate command execution.
- This is Gemini CLI's shell tool; it is distinct from the Bash tools of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/tools/shell (v0.72.1, retrieved 2026-12-07)

## Related

- [shell-mode.md](./shell-mode.md)
- [policy-toml-schema.md](./policy-toml-schema.md)
- [tools-reference.md](./tools-reference.md)
