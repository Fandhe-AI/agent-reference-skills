---
source: https://dev.meta.ai/docs/muse-code
---

# SDK and protocol

Drive Muse Code from your own program, and inspect or attach to running sessions.

## Signature / Usage

### Run the session protocol and print its schema

`muse serve`

`muse schema`

### Install the TypeScript SDK

```bash
npm install @muse-code/sdk
```

### Serve each connection from its own host

`muse serve --per-session`

### Listen for clients

`muse serve --listen`

### List and attach to sessions

`muse sessions`

`muse sessions --json`

`muse sessions --watch --json`

`muse attach <session-ref>`

`muse attach --stdio <SESSION_ID> [-- <serve flags>]`

### Editor integration (Agent Client Protocol)

`muse acp`

### Inspect a session log

`muse trace inspect`

### Windows sandbox setup

`muse sandbox windows setup`

### Plugins

`muse plugins validate`

`muse plugins install`

`muse plugins inspect`

`muse plugins reject`

## Notes

- Only `muse serve`, `muse schema` and `npm install @muse-code/sdk` appear in the main overview; the SDK docs are at https://meta-models.github.io/muse-code-sdk.
- The other subcommands are mentioned in the changelog only; their arguments are not documented in the fetched pages, so none are invented here. `muse attach --stdio` exits 4 when a TUI, `muse exec` or an older muse already holds the session.
- `muse acp` is experimental and may change.
- This protocol and its plugins are Muse Code's own, separate from Claude Code plugins, OpenAI Codex, OpenCode and the Agent SDK of Anthropic.
- Source: https://dev.meta.ai/docs/muse-code (retrieved 2026-12-07)

## Related

- [headless-ci.md](./headless-ci.md)
- [../references/extending/overview.md](../references/extending/overview.md)
