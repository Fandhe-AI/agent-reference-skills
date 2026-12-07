---
source: https://dev.meta.ai/docs/muse-code/configuration
---

# Select a model and set reasoning effort

The default model is `muse-spark-1.2`. Override it per run with `--model`, or switch mid-session with the `/models` slash command. `--reasoning-effort` trades latency for depth; change it mid-session with `/effort`.

## Signature / Usage

```bash
muse --model muse-spark-1.2
muse --reasoning-effort medium
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `--model <id>` | — | `muse-spark-1.2` | Model for this run |
| `--reasoning-effort <level>` | `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`, `ultra` | `high` | Latency vs. depth |

## Notes

- `xhigh` is an optional premium-precision level, and `max` is the deepest reasoning level — extended reasoning beyond `xhigh`. Muse Code offers `max` in both Standard and Contributor mode.
- `ultra` is a client-side setting that maps to each provider's highest supported reasoning level and can make Muse Code delegate more aggressively; where a provider doesn't support it, a request for `ultra` runs at `xhigh`.
- The Meta provider does not accept `none`; other providers can support it.
- Source: https://dev.meta.ai/docs/muse-code/configuration (retrieved 2026-12-07)

## Related

- [Launch flags](./launch-flags.md)
