---
source: https://geminicli.com/docs/extensions/reference#extension-format
---

# gemini-extension.json manifest

Gemini CLI loads extensions from `<home>/.gemini/extensions`; each extension must have a `gemini-extension.json` file in its root directory.

## Signature / Usage

```json
{
  "name": "my-extension",
  "version": "1.0.0",
  "description": "My awesome extension",
  "mcpServers": {
    "my-server": {
      "command": "node",
      "args": ["${extensionPath}/my-server.js"],
      "cwd": "${extensionPath}"
    }
  },
  "contextFileName": "GEMINI.md",
  "excludeTools": ["run_shell_command"],
  "migratedTo": "https://github.com/new-owner/new-extension-repo",
  "plan": {
    "directory": ".gemini/plans"
  }
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `name` | — | The name of the extension. Used to uniquely identify the extension and for conflict resolution when extension commands have the same name as user or project commands. Lowercase or numbers, dashes instead of underscores or spaces. This is how users refer to the extension in the CLI. Expected to match the extension directory name. |
| `version` | — | The version of the extension. |
| `description` | — | A short description of the extension. Displayed on geminicli.com/extensions. |
| `migratedTo` | — | The URL of the new repository source for the extension. If set, the CLI checks this new source for updates and migrates the installation to it if an update is found. |
| `mcpServers` | — | A map of MCP servers to settings. The key is the server name, the value is the server configuration. Loaded on startup like MCP servers in `settings.json`. If both define a server with the same name, the `settings.json` one takes precedence. |
| `contextFileName` | — | The name of the file that contains the context for the extension, loaded from the extension directory. If not used but a `GEMINI.md` file is present in the extension directory, that file is loaded. |
| `excludeTools` | — | An array of tool names to exclude from the model. Command-specific restrictions are possible for tools that support it, like `run_shell_command`. For example, `"excludeTools": ["run_shell_command(rm -rf)"]` blocks the `rm -rf` command. Differs from the MCP server `excludeTools` functionality, which can be listed in the MCP server config. |
| `plan` | — | Planning features configuration. |
| `plan.directory` | — | The directory where planning artifacts are stored. Fallback if the user hasn't specified a plan directory in their settings. If not specified by either, the default is `~/.gemini/tmp/<project>/<session-id>/plans/`. |

## Notes

- All MCP server configuration options are supported except for `trust`.
- For portability, use `${extensionPath}` to refer to files within your extension directory.
- Separate your executable and its arguments using `command` and `args` instead of putting them both in `command`.
- When Gemini CLI starts, it loads all the extensions and merges their configurations. If there are any conflicts, the workspace configuration takes precedence.
- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage).
- Source: https://geminicli.com/docs/extensions/reference (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-settings.md](./extension-settings.md)
- [extension-contents.md](./extension-contents.md)
- [extension-variables.md](https://geminicli.com/docs/extensions/reference#variables)
