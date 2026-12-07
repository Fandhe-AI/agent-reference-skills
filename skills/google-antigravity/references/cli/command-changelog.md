---
source: https://antigravity.google/docs/cli/commands/changelog
---

# /changelog

Browse versioned Antigravity CLI release notes and recent changes directly in your terminal.

## Signature / Usage

Open the interactive changelog viewer during a CLI session:

```text
/changelog
```

The viewer renders the release notes organized by version heading, with the most recent version first:

```text
## 1.3.2

- Added `/plugin`, an interactive manager for the official Antigravity plugin
  marketplace: browse and install plugins that bundle skills, MCP servers,
  subagents, rules, and hooks...
```

Print the Markdown changelog in headless mode:

```bash
agy -p "/changelog"
```

Structured JSON output:

```bash
agy -p "/changelog" --output-format json
```

Standalone subcommand, which doesn’t require a prompt:

```bash
agy changelog
```

## Options / Props

Navigation controls in the viewer:

| Key | Action |
| --- | --- |
| ↑ / ↓ (or k / j) | Scroll up or down by one line. |
| PgUp / PgDn | Scroll up or down by one page. |
| Ctrl + U / Ctrl + D | Scroll up or down by half a page. |
| g / Shift + G | Jump to the top or bottom of the changelog. |
| Esc | Close the changelog viewer and return to the prompt. |

## Notes

- Available on: Antigravity CLI.
- When you run `/changelog`, the CLI fetches the latest published release notes and caches them locally at `~/.gemini/antigravity-cli/cache/CHANGELOG.md`. If you’re working offline or behind a restricted network, the CLI automatically falls back to your cached copy or the release notes embedded in your installed `agy` binary.
- In headless mode (`-p` or `--print`), `/changelog` outputs the release notes to `stdout` without starting an interactive session or consuming model quota.
- Update the CLI binary with `agy update` (see https://antigravity.google/docs/cli/install). The full web changelog is at https://antigravity.google/docs/changelog.
- Source: https://antigravity.google/docs/cli/commands/changelog (retrieved 2026-12-07)

## Related

- [reference-slash-commands.md](./reference-slash-commands.md)
- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
- [headless.md](./headless.md)
