---
source: https://geminicli.com/docs/reference/configuration
---

# Configuration layers

Gemini CLI offers several ways to configure its behavior, including environment variables, command-line arguments, and settings files. Configuration is applied in a fixed order of precedence.

## Signature / Usage

Configuration is applied in the following order of precedence (lower numbers are overridden by higher numbers):

1. **Default values:** Hardcoded defaults within the application.
2. **System defaults file:** System-wide default settings that can be overridden by other settings files.
3. **User settings file:** Global settings for the current user.
4. **Project settings file:** Project-specific settings.
5. **System settings file:** System-wide settings that override all other settings files.
6. **Environment variables:** System-wide or session-specific variables, potentially loaded from `.env` files.
7. **Command-line arguments:** Values passed when launching the CLI.

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`, first lines).

Adapted (not in the official docs): the excerpt is closed into a valid JSON object (trailing comma after `general` removed and the closing brace added).

```json
{
  "general": {
    "vimMode": true,
    "preferredEditor": "code",
    "sessionRetention": {
      "enabled": true,
      "maxAge": "30d",
      "maxCount": 100
    }
  }
}
```

## Notes

- Gemini CLI is a separate product from Claude Code, OpenAI Codex (openai-codex skill) and OpenCode (opencode-usage skill); its settings files and precedence rules do not apply to them.
- Adapted from the official docs: the first lines of the Example `settings.json` are closed into a valid JSON object; the full example is on the Example settings.json page.
- Source inconsistency: the Example `settings.json` sets `"preferredEditor": "code"`, but the settings table lists the allowed values of `general.preferredEditor` as `"vscode"`, `"vscodium"`, `"windsurf"`, `"cursor"`, `"zed"`, `"antigravity"`, `"sublimetext"`, `"lapce"`, `"nova"`, `"bbedit"`, `"vim"`, `"neovim"`, `"emacs"`, `"hx"`, `"emacsclient"` and `"micro"`. The example is reproduced as written in the source.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [Settings files](./settings-files.md)
- [Environment variables and .env files](./environment-variables.md)
- [Command-line arguments](./command-line-arguments.md)
- [Example settings.json](./example-settings-json.md)
