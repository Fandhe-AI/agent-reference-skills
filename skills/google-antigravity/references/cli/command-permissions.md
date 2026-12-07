---
source: https://antigravity.google/docs/cli/commands/permissions
---

# /permissions

Manage fine-grained agent permission rules interactively in the Permissions Manager TUI panel: view, add, edit, and delete rules live.

## Signature / Usage

```text
/permissions
```

Type `/permissions` in the prompt box and press Enter. Example rule typed in the Add Rule panel to let the agent run `git` commands without prompting:

```text
command(git)
```

Edit it to restrict the agent to `git diff`:

```text
command(git diff)
```

## Options / Props

The Permissions Manager operates in three panels.

Scope picker (use ↑/↓ or J/K to navigate, Enter to select, Esc to exit):

| Scope | Description |
| --- | --- |
| Project | Rules applying only to the active project (disabled if no project is open). |
| Shared | Rules shared across all Antigravity products. |
| Global | Global rules applying to all your sessions. |

Rule viewer keys:

| Key | Action |
| --- | --- |
| ←/→ (or Tab) | Switch between the **allowlist**, **denylist**, and **asklist** tabs. |
| ↑/↓ (or J/K) | Scroll through the rules. |
| A | Add a new rule. |
| E (or Ctrl + G) | Edit the highlighted rule. |
| D (or Backspace) | Delete the highlighted rule. |
| Esc | Return to the Scope Picker. |

Add or edit rule input:

| Key | Action |
| --- | --- |
| Enter | Validate and save the rule. |
| Esc | Cancel. |

## Notes

- Available on: Antigravity CLI.
- Rules must follow the `action(target)` format (for example, `command(git)`).
- Walkthrough: `/permissions` opens the Scope Picker with Project highlighted; select Global with ↑/↓ and press Enter for the Rule Viewer. To add, press A, type `command(git)`, press Enter; the rule appears in the allowlist. To edit, highlight it, press E (or Ctrl + G), the input is prefilled with `command(git)`, change it to `command(git diff)` and press Enter; the new rule replaces the old one. To delete, highlight it and press D (or Backspace); it is removed immediately and the agent reverts to prompting for those actions.
- You can also configure the same rules manually in your settings file. How the permission engine works, supported actions, and wildcard matching are in the Permissions guide (https://antigravity.google/docs/cli/permissions); the native OS container for running commands is in https://antigravity.google/docs/cli/sandbox.
- These are Antigravity CLI permission rules, a separate product from Claude Code (anthropic-claude-code-admin), OpenAI Codex (openai-codex), and OpenCode (opencode-usage) permissions.
- Source: https://antigravity.google/docs/cli/commands/permissions (retrieved 2026-12-07)

## Related

- [modes.md](./modes.md)
- [reference-settings.md](./reference-settings.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
