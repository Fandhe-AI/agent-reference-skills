---
source: https://geminicli.com/docs/extensions/reference#extension-settings
---

# Extension settings and environment sanitization

Extensions can define settings (such as API keys or URLs) that users provide during installation; values are stored in a `.env` file within the extension directory.

## Signature / Usage

```json
{
  "name": "my-api-extension",
  "version": "1.0.0",
  "settings": [
    {
      "name": "API Key",
      "description": "Your API key for the service.",
      "envVar": "MY_API_KEY",
      "sensitive": true
    }
  ]
}
```

To update an extension's settings:

```bash
gemini extensions config <name> [setting] [--scope <scope>]
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `name` | — | The setting's display name. |
| `description` | — | A clear explanation of the setting. |
| `envVar` | — | The environment variable name where the value is stored. |
| `sensitive` | — | If `true`, the value is stored in the system keychain and obfuscated in the UI. |

## Notes

- Environment variable sanitization: sensitive environment variables are filtered out and not passed to extensions or MCP servers by default. Extensions do not inherit the user's full shell environment. They only have access to (1) standard safe variables (e.g., `HOME`, `PATH`, `TMPDIR`) and (2) variables explicitly declared in the manifest `settings` array via `envVar`.
- If your extension requires specific environment variables (API key, custom host, config path), you must declare them in the `settings` array so the CLI can allowlist them.
- When a user installs an extension with settings, Gemini CLI prompts for each value; `--skip-settings` skips this on install.
- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage).
- Source: https://geminicli.com/docs/extensions/reference (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-manifest.md](./extension-manifest.md)
- [writing-extensions.md](https://geminicli.com/docs/extensions/writing-extensions)
