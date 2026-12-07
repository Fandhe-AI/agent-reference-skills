---
source: https://geminicli.com/docs/cli/settings
---

# Settings command (/settings)

The `/settings` command opens a dialog to view and edit all Gemini CLI settings, including UI experience, keybindings, and accessibility features. Settings are stored in a `settings.json` file.

## Signature / Usage

```
/settings
```

Besides the dialog, settings can be edited directly in one of these locations:

```
~/.gemini/settings.json
your-project/.gemini/settings.json
```

- **User settings**: `~/.gemini/settings.json`
- **Workspace settings**: `your-project/.gemini/settings.json`

## Notes

- Workspace settings override user settings.
- The full list of settings, grouped by category and ordered as they appear in the UI, is in [Settings reference tables](./settings-reference.md).
- The complete `settings.json` key listing is covered by the configuration reference page of this skill.
- Gemini CLI is a separate product from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex skill) and OpenCode (opencode-usage skill); its `settings.json` is unrelated to theirs.
- Source: https://geminicli.com/docs/cli/settings (v0.72.1)

## Related

- [Settings reference tables](./settings-reference.md)
- [Enterprise configuration](./enterprise-configuration.md)
- [Trusted folders](./trusted-folders.md)
