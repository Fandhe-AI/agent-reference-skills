---
source: https://geminicli.com/docs/extensions/reference#variables
---

# Extension variables

Gemini CLI supports variable substitution in `gemini-extension.json` and `hooks/hooks.json`.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/extensions/writing-extensions

```json
{
  "name": "mcp-server-example",
  "version": "1.0.0",
  "mcpServers": {
    "nodeServer": {
      "command": "node",
      "args": ["${extensionPath}${/}example.js"],
      "cwd": "${extensionPath}"
    }
  }
}
```

## Options / Props

| Variable | Description |
| --- | --- |
| `${extensionPath}` | The absolute path to the extension's directory. |
| `${workspacePath}` | The absolute path to the current workspace. |
| `${/}` | The platform-specific path separator. |

## Notes

- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage).
- Source: https://geminicli.com/docs/extensions/reference (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-manifest.md](./extension-manifest.md)
