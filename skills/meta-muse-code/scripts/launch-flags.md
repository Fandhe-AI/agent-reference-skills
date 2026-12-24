---
source: https://dev.meta.ai/docs/muse-code/configuration#launch-flags
---

# Launch flags

Model, reasoning effort, workspace, and session flags for `muse` and `muse exec`.

## Signature / Usage

### Select a model

```bash
muse --model muse-spark-1.2
```

Switch mid-session with the `/models` slash command.

### Set reasoning effort

```bash
muse --reasoning-effort medium
```

Values: `none`, `minimal`, `low`, `medium`, `high` (default), `xhigh`, `max`, `ultra`. Change mid-session with `/effort`.

### Common flags (interactive and headless)

`--model <id>`

`--reasoning-effort <level>`

`--workspace <path>`

`--no-session-log`

`--contributor-mode <on|off>`

`--subagent-worktree-isolation`

### Headless-only flags

`--json`

`--prompt-file <path>`

`--max-model-steps <n>`

### Override a setting for one run

`-c session_retention_days=N`

### Run in a managed Git worktree

```bash
muse -w
```

### Debug provider calls

`MUSE_TRANSPORT_TRACE=1`

Prints raw provider request and response lines to stderr; credentials are scrubbed.

## Notes

- The interactive TUI (`muse ...`) and headless (`muse exec ...`) have separate flag sets; some flags exist on only one.
- The Meta provider does not accept reasoning effort `none`.
- The official pages differ on the default reasoning effort; see [Model and reasoning effort](../references/configuration/model-and-reasoning-effort.md).
- `--subagent-worktree-isolation` is a compatibility flag; isolation is requested per subagent.
- `--no-session-log` disables resume and other retained-session features.
- Permission and sandbox flags are in [permissions.md](./permissions.md).
- These flags belong to Muse Code, not Claude Code, OpenAI Codex or OpenCode.
- The bare `-w` option creates a Muse Code-managed worktree from `HEAD` for that session.
- Source: https://dev.meta.ai/docs/muse-code/configuration (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/session-messaging (retrieved 2026-12-24)

## Related

- [permissions.md](./permissions.md)
- [headless-ci.md](./headless-ci.md)
- [../references/configuration/launch-flags.md](../references/configuration/launch-flags.md)
