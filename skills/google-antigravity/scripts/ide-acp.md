---
source: https://antigravity.google/docs/ide/extensions/acp
---

# Connect Editors via ACP

Commands and editor settings to run Antigravity CLI as an Agent Client Protocol (ACP) server in VS Code, Zed, JetBrains IDEs, and other ACP clients.

## Signature / Usage

### Prepare the CLI

Confirm the CLI version:

```bash
agy --version
```

Confirm your version includes ACP:

```bash
agy acp --help
```

Find the absolute path to `agy` (some editors launch agents without your shell's `PATH`):

```bash
which agy
```

### Start the ACP server

Editors launch this as a subprocess and talk to it with JSON-RPC over `stdin` and `stdout`; you do not normally run it yourself.

```bash
agy acp
```

Sign in once with an interactive `agy` session, or run:

```bash
agy acp --login
```

### Register Antigravity in VS Code (community ACP Client extension)

Add to your user `settings.json`:

```json
{
  "acp.agents": {
    "Antigravity": {
      "command": "agy",
      "args": ["acp"]
    }
  }
}
```

### Register Antigravity in Zed

Add to your Zed `settings.json` (**zed: open settings file**):

```json
{
  "agent_servers": {
    "Antigravity": {
      "type": "custom",
      "command": "agy",
      "args": ["acp"]
    }
  }
}
```

### Register Antigravity in JetBrains IDEs

Create `~/.jetbrains/acp.json` (or open it from **AI Chat** with **Add Custom Agent**). Use the absolute path from `which agy`:

```json
{
  "agent_servers": {
    "Antigravity": {
      "command": "/absolute/path/to/agy",
      "args": ["acp"]
    }
  }
}
```

## Notes

- Every client except Android Studio registers the same command: `agy` with the single argument `acp`. Xcode takes the absolute path from `which agy` as **Command** and `acp` as **Arguments**; it does not expand `~` or read your shell's `PATH`.
- The VS Code ACP Client extension is maintained by the community, not by Google.
- ACP here is Antigravity CLI's server. It is distinct from the ACP integrations of other products, such as Claude Code, OpenAI Codex, and OpenCode.
- Source: https://antigravity.google/docs/ide/extensions/acp (retrieved 2026-12-07); https://antigravity.google/docs/cli/acp (retrieved 2026-12-07)

## Related

- [ACP for the CLI](../references/cli/acp.md)
- [Other editors (ACP)](../references/ide/acp.md)
- [ACP authentication](../references/ide/acp-authentication.md)
- [ACP flags](../references/ide/acp-flags.md)
