---
source: https://docs.grok.com/build/cli/headless-scripting
---

# Headless and scripting

Use headless mode for scripts, bots, or other machine-friendly tasks.

## Signature / Usage

```bash
grok -p "Your prompt here"
```

Output formats:

```bash
grok -p "List TODO comments" --output-format json
grok -p "Explain the architecture" --output-format streaming-json
```

## Options / Props

| Flag                    | What it does                                              |
| ----------------------- | --------------------------------------------------------- |
| `-p, --single <PROMPT>` | Send one prompt                                           |
| `-m, --model <MODEL>`   | Choose a model                                            |
| `-s, --session-id <ID>` | Start a new session with this UUID                        |
| `-r, --resume <ID>`     | Resume an existing session                                |
| `-c, --continue`        | Continue the most recent session in the current directory |
| `--cwd <PATH>`          | Set the working directory                                 |
| `--output-format <FMT>` | Choose `plain`, `json`, or `streaming-json`               |
| `--always-approve`      | Auto-approve tool executions                              |
| `--no-alt-screen`       | Run inline (no alternate screen / fullscreen TUI takeover) |

### Output formats

| Format | Output |
| --- | --- |
| `plain` | human-readable text |
| `json` | one JSON object at the end |
| `streaming-json` | newline-delimited JSON events |

## Notes

- Safety: the `--always-approve` example skips permission prompts (`deny` rules and hooks still apply); use it only in disposable or sandboxed environments such as an ephemeral CI runner, and keep `XAI_API_KEY` in the CI secret store rather than in the command line.
- Headless runs are saved as sessions (see the official Sessions page, `/build/features/sessions`).
- Suppressing updates in xai-grok-shell: when using headless mode (`-p`) or ACP (`grok agent stdio`) in scripts, CI, or other automated environments, pass `--no-auto-update` (e.g. `grok --no-auto-update -p "..."`) to skip background update checks. You can also persistently disable them by setting `auto_update = false` under the `[cli]` section in `~/.grok/config.toml`.
- Streaming JSON emits incremental events as they arrive.
- `xai-grok-shell` is quoted as written in the source, not a skill or a separate product: the Modes and commands page says the TUI has a smaller set of slash commands "provided by `xai-grok-shell`" and does not describe it further. The settings in that line are `grok` options (`grok --no-auto-update`, `[cli] auto_update` in `~/.grok/config.toml`).
- Source: https://docs.grok.com/build/cli/headless-scripting (retrieved 2026-12-07)

## Related

- [ACP (Agent Client Protocol)](./acp.md)
- [CLI reference](./cli-reference.md)
- [Enterprise authentication](./enterprise-authentication.md)
