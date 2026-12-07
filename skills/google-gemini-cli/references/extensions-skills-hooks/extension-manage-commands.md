---
source: https://geminicli.com/docs/extensions/reference#manage-extensions
---

# gemini extensions commands

The `gemini extensions` command group installs, updates, enables, disables, scaffolds, and links extensions from the terminal.

## Signature / Usage

```bash
gemini extensions install <source> [--ref <ref>] [--auto-update] [--pre-release] [--consent] [--skip-settings]
```

```bash
gemini extensions uninstall <name...>
```

```bash
gemini extensions disable <name> [--scope <scope>]
```

```bash
gemini extensions enable <name> [--scope <scope>]
```

```bash
gemini extensions update <name>
```

```bash
gemini extensions update --all
```

```bash
gemini extensions new <path> [template]
```

```bash
gemini extensions link <path>
```

## Options / Props

| Command / Option | Type | Description |
| --- | --- | --- |
| `install <source>` | — | The GitHub URL or local path of the extension. |
| `--ref` | — | The git ref (branch, tag, or commit) to install. |
| `--auto-update` | — | Enable automatic updates for this extension. |
| `--pre-release` | — | Enable installation of pre-release versions. |
| `--consent` | — | Acknowledge security risks and skip the confirmation prompt. |
| `--skip-settings` | — | Skip the configuration on install process. |
| `uninstall <name...>` | — | Uninstall one or more extensions. |
| `disable <name>` / `enable <name>` | — | The name of the extension to disable / enable. |
| `--scope` | `user` or `workspace` | The scope to disable / enable the extension in. |
| `new <path> [template]` | — | `<path>`: the directory to create. `[template]`: the template to use (for example, `mcp-server`, `context`, `custom-commands`). |
| `link <path>` | — | Create a symbolic link between your development directory and Gemini CLI extensions directory, to test changes without reinstalling. |

## Notes

- Commands like `gemini extensions install` are not supported within the CLI's interactive mode. You can use `/extensions list` to view installed extensions. All management operations, including updates to slash commands, take effect only after you restart the CLI session.
- Gemini CLI creates a copy of the extension during installation. You must run `gemini extensions update` to pull changes from the source. To install from GitHub, you must have `git` installed.
- If you use `--consent`, Gemini CLI skips the confirmation prompt and doesn't show the details of what the extension adds.
- Extensions are enabled globally by default. You can disable an extension entirely or for a specific workspace.
- `update` updates an extension to the version specified in its `gemini-extension.json`.
- When an update changes what the extension adds, Gemini CLI asks for consent again. It asks again when any of these change: hooks; context files such as `GEMINI.md` and the files they import; agent skills; sub-agents; custom commands; policy files; MCP server entries; settings and the plan directory in `gemini-extension.json`; any other file in the extension folder, such as a script or a module that a hook or MCP server loads.
- It doesn't ask again when an update only changes the `version`. It ignores `.git` folders and the files it writes in the extension folder: `.gemini-extension-install.json` and `.env`.
- The prompt names what changed since the installed version. If you decline, the installed version stays as it is.
- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage).
- Source: https://geminicli.com/docs/extensions/reference (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-manifest.md](./extension-manifest.md)
- [extension-releasing.md](./extension-releasing.md)
