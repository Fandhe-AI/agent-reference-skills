---
source: https://opencode.ai/docs/config/#experimental
---

# Config: Experimental

All experimental settings live under the `experimental` key.

## Signature / Usage

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "experimental": {
    "todo": true,
    "subagent_depth": 2,
    "image_generate": { "model": "openai/gpt-image-2" },
    "location_idle_timeout": "4 hours",
  },
}
```

### Todos

Set `todo` to `true` to give agents a `todowrite` tool for tracking multi-step work. Defaults to `false`.

### Subagent depth

`subagent_depth` sets how deeply subagents can start their own subagents. Defaults to `2`, so a subagent can start its own
subagents, but those cannot start any more.
The built-in `general` subagent can start subagents up to this limit, but `explore` can't.

### Image generation

`image_generate` sets the default model for the [`generate_image`](https://opencode.ai/docs/tools/#image-generate) tool, as
`providerID/modelID`, optionally with `#variant`. When that model isn't available or can't handle a request, OpenCode
picks another image model automatically.

```jsonc
{
  "experimental": {
    "image_generate": {
      "model": "openai/gpt-image-2",
    },
  },
}
```

### Video generation

`video_generate` sets the default model for the `generate_video` tool, as
`providerID/modelID`, optionally with `#variant`. When that model isn't available, OpenCode picks another video model
automatically.

`duration` sets a default length in seconds, sent only when the configured model is used and the agent doesn't set a
length. Other models keep their own default, since many only accept short clips.

```jsonc
{
  "experimental": {
    "video_generate": {
      "model": "google-vertex/veo-3.1-generate-001",
      "duration": 8,
    },
  },
}
```

### Location idle timeout

`location_idle_timeout` controls how long a project location can go without session activity before OpenCode unloads
its services. It takes a duration such as `"2 hours"` and defaults to `"60 minutes"`. Running sessions and background
jobs keep a location loaded. Set it to `false` to never unload idle locations. Project config can override the global
value.

```jsonc
{
  "experimental": {
    "location_idle_timeout": false,
  },
}
```

### Deprecated policies

`experimental.policies` is deprecated. Use top-level [`policies`](https://opencode.ai/docs/policies/) instead. The old key still works and
merges into `policies`.

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `todo` | boolean | Gives agents a `todowrite` tool; default `false` |
| `subagent_depth` | — | Nesting depth for subagents; default `2` |
| `image_generate` | object | Default model for `generate_image` |
| `video_generate` | object | Default `model` and `duration` (seconds) for `generate_video` |
| `location_idle_timeout` | duration or `false` | Idle unload timeout; default `"60 minutes"` |

## Notes

- Source: https://opencode.ai/docs/config/#experimental (tag v2.6.7, commit e78283a, retrieved 2026-12-23)
- Changed since v2.5.1: the default of `subagent_depth` is `2` (v2.5.1 documented `1`).
- Experimental settings may change, break, or be removed in any release without notice. Don't rely on them for stable workflows.
- Other experimental flags are documented on the page of their feature:
  - `bifrost` and `portkey` (`true` to turn the provider on in releases): [provider-ai-gateways.md](../agents-models/provider-ai-gateways.md)
  - `litellm_gateways` (`true` to use several LiteLLM proxies in one session): [provider-copilot-local-gateways.md](../agents-models/provider-copilot-local-gateways.md)
  - `terminal-results` (set in `cli.json`, not `opencode.json`): [CLI config](../cli/config.md)

## Related

- [config-compaction-warming.md](./config-compaction-warming.md)
- [config-access-control.md](./config-access-control.md)
