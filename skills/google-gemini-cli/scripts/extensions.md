---
source: https://geminicli.com/docs/extensions/reference/
---

# Extensions

Commands for installing, updating, enabling, creating, and linking extensions with `gemini extensions`.

## Signature / Usage

### List and install

```bash
gemini extensions list
```

> **Warning**: Extensions can add hooks, MCP servers, and commands. Install only from sources you trust. `--consent` skips the confirmation prompt and the details of what the extension adds.

```bash
gemini extensions install https://github.com/gemini-cli-extensions/workspace
```

```bash
gemini extensions install <source> [--ref <ref>] [--auto-update] [--pre-release] [--consent] [--skip-settings]
```

```bash
gemini extensions install github.com/user/repo --ref dev
```

### Uninstall

```bash
gemini extensions uninstall <name...>
```

### Enable and disable

```bash
gemini extensions disable <name> [--scope <scope>]
```

```bash
gemini extensions enable <name> [--scope <scope>]
```

### Update

```bash
gemini extensions update <name>
```

```bash
gemini extensions update --all
```

### Configure settings

```bash
gemini extensions config <name> [setting] [--scope <scope>]
```

### Create and link for development

```bash
gemini extensions new <path> [template]
```

```bash
gemini extensions new my-first-extension mcp-server
```

```bash
gemini extensions link <path>
```

```bash
cd my-extension
gemini extensions link .
```

### Install a released version by ref

```bash
gemini extensions install <your-repo-uri> --ref=stable
```

## Notes

- Management commands are not supported inside interactive mode; use `/extensions list` there. Changes take effect after restarting the session.
- Gemini CLI copies the extension at install time; run `gemini extensions update` to pull changes.
- Templates include `mcp-server`, `context`, `custom-commands`. `gemini extensions validate <path>` appears in the CLI cheatsheet.
- Gemini CLI extensions are unrelated to Claude Code plugins, OpenAI Codex plugins, and OpenCode plugins.
- Source: https://geminicli.com/docs/extensions/reference/ (v0.72.1); https://geminicli.com/docs/extensions/ (v0.72.1); https://geminicli.com/docs/extensions/releasing/ (v0.72.1)

## Related

- [skills.md](./skills.md)
- [mcp.md](./mcp.md)
