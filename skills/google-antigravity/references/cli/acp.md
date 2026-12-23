---
source: https://antigravity.google/docs/cli/acp
---

# agy acp (Agent Client Protocol)

`agy acp` starts an Agent Client Protocol (ACP) server so editors such as Zed, JetBrains IDEs, Android Studio, and Xcode can run Antigravity CLI as the coding agent in their own chat panel.

## Signature / Usage

```bash
agy acp [flags]
```

Your editor launches `agy acp` as a subprocess and talks to it with JSON-RPC over `stdin` and `stdout`. You don't run the command yourself. The agent, its tools, your sign-in, and your settings come from Antigravity CLI.

### Quick start

1. Install Antigravity CLI and confirm that your version includes ACP:

   ```bash
   agy acp --help
   ```

2. Sign in once with an interactive `agy` session, or run `agy acp --login` for a personal Google Account. `agy acp` reuses the cached credentials.
3. Register `agy` with the argument `acp` as a custom agent in your editor. For example, in Zed's `settings.json`:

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

4. Start a new thread with **Antigravity** in your editor's agent panel.

## Notes

- Available on: Antigravity CLI.
- Per-editor setup, permissions, authentication methods, flags, and troubleshooting are in the full guide at https://antigravity.google/docs/ide/extensions/acp.
- ACP here means Agent Client Protocol (editor-to-agent). It is not related to Claude Code, OpenAI Codex (openai-codex), or OpenCode (opencode-usage) editor integrations, which are separate products.
- Source: https://antigravity.google/docs/cli/acp (retrieved 2026-12-23)

## Related

- [headless.md](./headless.md)
- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
