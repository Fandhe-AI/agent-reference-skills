---
source: https://geminicli.com/docs/cli/custom-commands
---

# Custom commands

Custom commands save and reuse favorite or frequently used prompts as personal shortcuts, either per project or globally across all projects.

## Signature / Usage

```toml
# In: ~/.gemini/commands/refactor/pure.toml
# This command will be invoked via: /refactor:pure

description = "Asks the model to refactor the current context into a pure function."

prompt = """
Please analyze the code I've provided in the current context.
Refactor it into a pure function.

Your response should include:
1. The refactored, pure function code block.
2. A brief explanation of the key changes you made and why they contribute to purity.
"""
```

## Options / Props

### File locations and precedence

| Scope | Location | Description |
| --- | --- | --- |
| User commands (global) | `~/.gemini/commands/` | Available in any project. |
| Project commands (local) | `<your-project-root>/.gemini/commands/` | Specific to the current project; can be checked into version control. |

If a command in the project directory has the same name as a command in the user directory, the project command is always used.

### TOML file format (v1)

Command definition files must be TOML with the `.toml` extension.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `prompt` | String | Yes | The prompt sent to the Gemini model when the command is executed. Single-line or multi-line. |
| `description` | String | No | A brief, one-line description shown next to the command in the `/help` menu. If omitted, a generic description is generated from the filename. |

## Notes

### Naming and namespacing

The command name is determined by its file path relative to its `commands` directory. Subdirectories create namespaced commands, with the path separator (`/` or `\`) converted to a colon (`:`).

- A file at `~/.gemini/commands/test.toml` becomes the command `/test`.
- A file at `<project>/.gemini/commands/git/commit.toml` becomes the namespaced command `/git:commit`.

After creating or modifying `.toml` command files, run `/commands reload` to pick up changes without restarting the CLI. To see all available command files, run `/commands list`.

### Creating a global command (walkthrough)

Create the user commands directory, a `refactor` subdirectory, and the TOML file (macOS/Linux):

```bash
mkdir -p ~/.gemini/commands/refactor
touch ~/.gemini/commands/refactor/pure.toml
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\commands\refactor"
New-Item -ItemType File -Force -Path "$env:USERPROFILE\.gemini\commands\refactor\pure.toml"
```

Add the content shown under Signature / Usage, then run the command in the CLI. First add a file to the context, then invoke the command:

```text
> @my-messy-function.js
> /refactor:pure
```

- Gemini CLI custom commands are TOML files and are not interchangeable with Claude Code slash commands (anthropic-claude-code-extend skill), OpenAI Codex custom prompts (openai-codex skill) or OpenCode commands (opencode-usage skill).
- Source: https://geminicli.com/docs/cli/custom-commands (v0.72.1)

## Related

- [Custom command arguments](./custom-command-arguments.md)
- [Custom command shell and file injection](./custom-command-injection.md)
- [Trusted folders](./trusted-folders.md)
