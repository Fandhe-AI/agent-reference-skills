---
source: https://geminicli.com/docs/cli/system-prompt
---

# System prompt override (GEMINI_SYSTEM_MD)

The core system instructions of Gemini CLI can be completely replaced with your own Markdown file via the `GEMINI_SYSTEM_MD` environment variable. This is a full replacement, not a merge: none of the original core instructions apply unless you include them yourself.

## Signature / Usage

```
GEMINI_SYSTEM_MD=1 gemini
```

## Options / Props

### `GEMINI_SYSTEM_MD` values

| Value | Behavior |
| --- | --- |
| `true` or `1` | The CLI reads `./.gemini/system.md` (relative to your current project directory). |
| `/absolute/path/to/my-system.md` | Custom file path. Relative paths are supported and resolved from the current working directory. Tilde expansion is supported (for example, `~/my-system.md`). |
| `false` or `0`, or unset | Disables the override (uses the built-in prompt). |

### Variable substitution

| Variable | Description |
| --- | --- |
| `${AgentSkills}` | Injects a complete section (including header) of all available agent skills. |
| `${SubAgents}` | Injects a complete section (including header) of available sub-agents. |
| `${AvailableTools}` | Injects a bulleted list of all currently enabled tool names. |
| `${toolName}_ToolName` | Injects the actual name of a tool (for example, `${write_file_ToolName}`, `${run_shell_command_ToolName}`). Generated dynamically for all available tools. |

## Notes

- The variable can be set temporarily in your shell, or persisted via a `.gemini/.env` file.
- If the override is enabled but the target file does not exist, the CLI errors with: `missing system prompt file '<path>'`.
- When `GEMINI_SYSTEM_MD` is active, the CLI shows a `|⌐■_■|` indicator in the UI.
- Quick examples:
  - One-off session using a project file: `GEMINI_SYSTEM_MD=1 gemini`
  - Persist for a project: create `.gemini/system.md`, then add `GEMINI_SYSTEM_MD=1` to `.gemini/.env`
  - Custom file under your home directory: `GEMINI_SYSTEM_MD=~/prompts/system.md gemini`
- Example custom system prompt using variables:

```markdown
# Custom System Prompt

You are a helpful assistant. ${AgentSkills}
${SubAgents}

## Tooling

The following tools are available to you: ${AvailableTools}

You can use ${write_file_ToolName} to save logs.
```

- Export the default prompt before overriding, to review required safety and workflow rules. Write the built-in prompt to the project default path with `GEMINI_WRITE_SYSTEM_MD=1 gemini`, or to a custom path with `GEMINI_WRITE_SYSTEM_MD=~/prompts/DEFAULT_SYSTEM.md gemini`.
- Best practices: `system.md` (firmware) holds non-negotiable operational rules (safety, tool-use protocols, approvals, mechanics) and stays stable across tasks; `GEMINI.md` (strategy) holds persona, goals, methodologies, and project/domain context. Keep `system.md` minimal but complete for safety and tool operation.
- Troubleshooting: for `missing system prompt file '…'`, ensure the path exists and is readable (for `GEMINI_SYSTEM_MD=1|true`, create `./.gemini/system.md`). If the override does not take effect, confirm the variable is loaded and try an absolute path. To restore defaults, unset `GEMINI_SYSTEM_MD` or set it to `0`/`false`.
- This replaces only Gemini CLI's own system prompt; it is not related to Claude Code, OpenAI Codex or OpenCode system prompt settings (anthropic-claude-code-* , openai-codex, opencode-usage skills).
- Source: https://geminicli.com/docs/cli/system-prompt (v0.72.1)

## Related

- [Project context (GEMINI.md)](./gemini-md.md)
- [Settings command (/settings)](./settings-command.md)
