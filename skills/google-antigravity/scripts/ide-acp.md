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

- JetBrains IDEs, Android Studio, and Zed offer one-click installation from the ACP Registry, which downloads and manages `agy acp --process-per-session` with no local CLI install. Use the configurations above only to run a local `agy` binary or customize its flags; every custom setup registers the same command, `agy` with the argument `acp`.
- `agy acp --login` signs in with a personal Google Account. For a manual Xcode setup, enter the absolute path from `which agy` as **Command** and `acp` as **Arguments**; Xcode does not expand `~` or read your shell's `PATH`.
- The VS Code ACP Client extension is maintained by the community, not by Google.
- ACP here is Antigravity CLI's server. It is distinct from the ACP integrations of other products, such as Claude Code, OpenAI Codex, and OpenCode.
- Source: https://antigravity.google/docs/ide/extensions/acp, https://antigravity.google/docs/cli/acp (retrieved 2026-12-23)

## Related

- [ACP for the CLI](../references/cli/acp.md)
- [Agent Client Protocol (ACP)](../references/ide/acp.md)
- [ACP authentication](../references/ide/acp-authentication.md)
- [ACP flags](../references/ide/acp-flags.md)
