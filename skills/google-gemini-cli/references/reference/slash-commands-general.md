---
source: https://geminicli.com/docs/reference/commands
---

# Slash commands: general, UI and configuration

Built-in `/` commands for version info, authentication, workspace directories, models, plan mode, settings, IDE integration, vim mode and custom commands.

## Signature / Usage

```text
/directory add <path1>,<path2>
/directory show
/model set <model-name> [--persist]
```

## Options / Props

| Command | Description |
| --- | --- |
| `/about` | Show version info. Share this information when filing issues. |
| `/auth` | Open a dialog that lets you change the authentication method. |
| `/bug` | File an issue about Gemini CLI. By default, the issue is filed within the GitHub repository for Gemini CLI. The string you enter after `/bug` will become the headline for the bug being filed. The default `/bug` behavior can be modified using the `advanced.bugCommand` setting in your `.gemini/settings.json` files. |
| `/directory` (or `/dir`) | Manage workspace directories for multi-directory support. `add`: add a directory to the workspace (absolute, relative to the current working directory, or from home directory); disabled in restrictive sandbox profiles, so use `--include-directories` when starting the session instead. `show`: display all directories added by `/directory add` and `--include-directories`. |
| `/docs` | Open Gemini CLI documentation in your browser. |
| `/editor` | Open a dialog for selecting supported editors. |
| `/help` (or `/?`) | Display help information about Gemini CLI, including available commands and their usage. |
| `/ide` | Manage IDE integration. Sub-commands: `disable`, `enable`, `install` (install required IDE companion), `status`. |
| `/init` | Analyzes the current directory and generates a tailored `GEMINI.md` context file, making it simpler to provide project-specific instructions to the Gemini agent. |
| `/model` | Manage model configuration. `manage`: opens a dialog to configure the model. `set`: set the model to use. |
| `/plan` | Switch to Plan Mode (read-only) and view the current plan if one has been generated. Sub-command `copy`: copy the currently approved plan to your clipboard. |
| `/privacy` | Display the Privacy Notice and allow users to select whether they consent to the collection of their data for service improvement purposes. |
| `/settings` | Open the settings editor to view and modify Gemini CLI settings. Equivalent to manually editing the `.gemini/settings.json` file, but with validation and guidance. Changes to some settings are applied immediately, while others require a restart. |
| `/shells` (or `/bashes`) | Toggle the background shells view. This lets you view and manage long-running processes that you've sent to the background. |
| `/setup-github` | Set up GitHub Actions to triage issues and review PRs with Gemini. |
| `/terminal-setup` | Configure terminal keybindings for multiline input (VS Code, Cursor, Windsurf). |
| `/theme` | Open a dialog that lets you change the visual theme of Gemini CLI. |
| `/upgrade` | Open the Gemini Code Assist upgrade page in your browser. This lets you upgrade your tier for higher usage limits. Only available when logged in with Google. |
| `/vim` | Toggle vim mode on or off. When vim mode is enabled, the input area supports vim-style navigation and editing commands in both NORMAL and INSERT modes. |

### /vim features

- **Count support:** Prefix commands with numbers (for example, `3h`, `5w`, `10G`)
- **Editing commands:** Delete with `x`, change with `c`, insert with `i`, `a`, `o`, `O`; complex operations like `dd`, `cc`, `dw`, `cw`
- **INSERT mode:** Standard text input with escape to return to NORMAL mode
- **NORMAL mode:** Navigate with `h`, `j`, `k`, `l`; jump by words with `w`, `b`, `e`; go to line start/end with `0`, `$`, `^`; go to specific lines with `G` (or `gg` for first line)
- **Persistent setting:** Vim mode preference is saved to `~/.gemini/settings.json` and restored between sessions
- **Repeat last command:** Use `.` to repeat the last editing operation
- **Status indicator:** When enabled, shows `[NORMAL]` or `[INSERT]` in the footer

### Custom commands

Custom commands allow you to create personalized shortcuts for your most-used prompts. For detailed instructions on how to create, manage, and use them, see the dedicated Custom Commands documentation.

### Input prompt shortcuts (undo / redo)

- **Undo:** Press **Ctrl+z** (Windows), **Cmd+z** (macOS), or **Alt+z** (Linux/WSL) to undo the last action in the input prompt.
- **Redo:** Press **Shift+Cmd+Z** (macOS), or **Shift+Alt+Z** (Linux/WSL) to redo the last undone action in the input prompt.

## Notes

- `/plan` is enabled by default. It can be disabled via the `general.plan.enabled` setting in your configuration.
- `/settings`: see the settings documentation for a full list of available settings.
- Gemini CLI slash commands are distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) commands of the same names; `/init`, `/model`, `/plan`, `/compress` do not behave identically across products.
- Source: https://geminicli.com/docs/reference/commands (v0.72.1, retrieved 2026-12-07)

## Related

- [slash-commands-session.md](./slash-commands-session.md)
- [slash-commands-management.md](./slash-commands-management.md)
- [keyboard-vi-mode.md](./keyboard-vi-mode.md)
