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

`muse attach <session>`

Opens this terminal attached to a session that is already running.

`muse attach --stdio <SESSION_ID> [-- <serve flags>]`

Connects your own program's stdin and stdout to a session (macOS and Linux).

### Editor integration (Agent Client Protocol)

`muse acp`

### Inspect a session log

```bash
muse trace inspect --session-log "$F" --render-mode compact
```

`$F` is the path of a `session.jsonl` log. See [Deterministic replay in CI](../samples/deterministic-replay.md) for how to set it and for the `--fixture` and `--format json` forms.

### Windows sandbox setup

`muse sandbox windows setup`

### Plugins

`muse plugins validate`

`muse plugins install`

`muse plugins inspect`

`muse plugins reject`

## Notes

- `muse serve` runs the versioned session protocol and `muse schema` prints its JSON schema. The TypeScript SDK wraps the protocol; its quickstart, recipes and API reference are in the SDK docs.
- Only `muse serve`, `muse schema` and `npm install @muse-code/sdk` appear in the main overview; the SDK docs are at https://meta-models.github.io/muse-code-sdk.
- `muse trace inspect` is documented in the deterministic replay recipe (https://dev.meta.ai/docs/cookbook/deterministic-replay). The other subcommands are mentioned in the changelog only; their arguments are not documented in the fetched pages, so none are invented here.
- Since 1.5.5 the terminal UI runs on the session protocol, so another terminal can attach to a running session with `muse attach <session>` and your own programs can join it with `muse attach --stdio` (macOS and Linux). This is stated in the 1.5.5 changelog entry; the overview page does not mention `muse attach`.
- The 1.4.15 changelog spells the argument `<session-ref>` and says unknown, ambiguous, not-running and not-attachable references are refused with the reason. It also says `muse attach --stdio` exits 4 when a TUI, `muse exec` or an older muse already holds the session, and that a host it starts does not take `--trust-workspace`; the 1.5.5 entry, which describes joining a session run by the terminal UI, does not say whether exit 4 still applies.
- `muse acp` is experimental and may change.
- This protocol and its plugins are Muse Code's own, separate from Claude Code plugins, OpenAI Codex, OpenCode and the Agent SDK of Anthropic.
- Source: https://dev.meta.ai/docs/muse-code (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [headless-ci.md](./headless-ci.md)
- [../references/extending/overview.md](../references/extending/overview.md)
