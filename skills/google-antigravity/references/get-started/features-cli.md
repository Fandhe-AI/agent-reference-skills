---
source: https://antigravity.google/docs/features#antigravity-cli-features
---

# Features: Antigravity CLI

Features specific to the Antigravity CLI: terminal UI and session commands, `/diff` review, headless mode, and `settings.json` customization.

## Signature / Usage

Configure the CLI in `~/.gemini/antigravity-cli/settings.json`. For example, in addition to your permission mode, you can define specific commands that the agent is allowed or denied to run:

```json
{
  "permissions": {
    "allow": ["command(git)", "command(npm test)"],
    "deny": ["command(rm -rf)"]
  }
}
```

### Terminal UI and commands

Run `agy` to work with the agent in an interactive terminal UI. Besides the shared slash commands, the CLI has commands for managing your session, such as `/resume`, `/rewind`, `/model`, `/context`, `/tasks`, and `/usage`.

- **Keyboard shortcuts**: Customize shortcuts with `/keybindings`, or edit prompts with modal Vim keybindings in Vim editor mode.
- **Execution modes**: Choose an execution mode to control whether the CLI pauses to ask before it modifies files or runs commands.

### Review changes with `/diff`

Run `/diff` to open the interactive diff viewer, where you can inspect workspace changes, commit history, and the changes from each agent turn, and add line-by-line comments to steer the agent's next steps.

### Agent View and shared local server

Run `agy agentview` (or press Option + \[ on macOS or Alt + \[ on Windows and Linux) to monitor, search, and triage parallel conversations in a split terminal workspace (`v1.6.0+`). Conversations group automatically by urgency (**Pinned**, **Needs you**, **Working**, **Unread**, **Recent**, and **Older**), and you can preview the latest turn or approve pending requests inline without leaving your active chat.

A persistent shared local CLI server (`agy server`) backs Agent View so multiple terminals share live state. Run `/detach` to leave active turns running in the background, then reattach later with `agy agentview` or `agy --server -c`.

### Headless mode

Run the CLI non-interactively to script agent tasks, integrate with CI pipelines, and capture machine-readable output. Pass a prompt with `-p` (or its aliases `--print` and `--prompt`) to run it once and exit.

### Status line and window title

You can also pipe live agent metadata (JSON that contains the current working directory, active model, token usage, state, and more) into your own shell scripts to generate a custom status line or terminal window title.

## Notes

- Antigravity CLI (`agy`) is a separate product from Gemini CLI (`gemini`, google-gemini-cli skill), Claude Code, OpenAI Codex and OpenCode.
- Source: https://antigravity.google/docs/features#antigravity-cli-features (retrieved 2026-12-07; only the statements changed by later releases were re-checked on 2026-12-23)

## Related

- [Features shared by the App and CLI](./features-shared.md)
- [Features: Antigravity App](./features-app.md)
- [Cheat sheet: CLI](./cheatsheet-cli.md)
- [Agent View](../cli/agent-view.md)
