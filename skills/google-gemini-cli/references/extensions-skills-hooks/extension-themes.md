---
source: https://geminicli.com/docs/extensions/reference#themes
---

# Extension themes

Extensions can provide custom themes to personalize the CLI UI, defined in the `themes` array in `gemini-extension.json`.

## Signature / Usage

**Example**

```json
{
  "name": "my-green-extension",
  "version": "1.0.0",
  "themes": [
    {
      "name": "shades-of-green",
      "type": "custom",
      "background": {
        "primary": "#1a362a"
      },
      "text": {
        "primary": "#a6e3a1",
        "secondary": "#6e8e7a",
        "link": "#89e689"
      },
      "status": {
        "success": "#76c076",
        "warning": "#d9e689",
        "error": "#b34e4e"
      },
      "border": {
        "default": "#4a6c5a"
      },
      "ui": {
        "comment": "#6e8e7a"
      }
    }
  ]
}
```

## Notes

- Custom themes provided by extensions can be selected using the `/theme` command or by setting the `ui.theme` property in your `settings.json` file.
- When referring to a theme from an extension, the extension name is appended to the theme name in parentheses, for example, `shades-of-green (my-green-extension)`.
- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage).
- Source: https://geminicli.com/docs/extensions/reference (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-manifest.md](./extension-manifest.md)
