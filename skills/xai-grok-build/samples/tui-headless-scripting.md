---
source: https://docs.grok.com/build/cli/headless-scripting
---

# Terminal UI headless scripting (grok -p)

Run the Grok Build Terminal UI agent non-interactively with `grok -p` for scripts, bots, and CI.

## Signature / Usage

```bash
grok -p "Your prompt here"
```

Pick an output format for machine consumption:

```bash
grok -p "List TODO comments" --output-format json
grok -p "Explain the architecture" --output-format streaming-json
```

Skip background update checks in CI or other automated environments:

```bash
grok --no-auto-update -p "..."
```

## Options / Props

| Flag | What it does |
| --- | --- |
| `-p, --single <PROMPT>` | Send one prompt |
| `-m, --model <MODEL>` | Choose a model |
| `-s, --session-id <ID>` | Start a new session with this UUID |
| `-r, --resume <ID>` | Resume an existing session |
| `-c, --continue` | Continue the most recent session in the current directory |
| `--cwd <PATH>` | Set the working directory |
| `--output-format <FMT>` | Choose `plain`, `json`, or `streaming-json` |
| `--always-approve` | Auto-approve tool executions |
| `--no-alt-screen` | Run inline (no alternate screen / fullscreen TUI takeover) |

## Notes

- `plain` is human-readable text, `json` is one JSON object at the end, and `streaming-json` is newline-delimited JSON events emitted incrementally.
- `--always-approve` (aliased `--yolo`) auto-approves tool executions (`deny` rules and hooks still apply); use it only in a disposable CI environment with a scoped key.
- Headless runs are saved as sessions.
- `--no-auto-update` can be replaced by setting `auto_update = false` under the `[cli]` section in `~/.grok/config.toml`.
- This is the Grok Build `grok` command, a separate product from Claude Code (`claude -p`), OpenAI Codex, and OpenCode; flags are not interchangeable.
- Source: https://docs.grok.com/build/cli/headless-scripting (retrieved 2026-12-24)

## Related

- [ACP client over stdio](./acp-client.md)
- [headless-scripting reference](../references/terminal-ui/headless-scripting.md)
