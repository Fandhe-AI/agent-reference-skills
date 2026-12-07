---
source: https://antigravity.google/docs/sdk/models
---

# Models and ModelTarget

Select which models power the agent, how `model` / `models` merge with defaults, and how to route text and image modalities.

## Signature / Usage

```python
from google.antigravity import LocalAgentConfig

config = LocalAgentConfig(
    model="gemini-4-hydrogen",
)
```

```python
config = LocalAgentConfig(
    model=ModelTarget(
        name="gemini-4-hydrogen",
        endpoint=GeminiAPIEndpoint(
            options=GeminiModelOptions(thinking_level=ThinkingLevel.HIGH),
        ),
    ),
)
```

```python
config = LocalAgentConfig(
    models=[
        ModelTarget(
            name="gemini-4-hydrogen",
            types=[ModelType.TEXT],
            endpoint=GeminiAPIEndpoint(
                options=GeminiModelOptions(thinking_level=ThinkingLevel.HIGH),
            ),
        ),
        ModelTarget(
            name="gemini-3.1-flash-lite-image",
            types=[ModelType.IMAGE],
            endpoint=GeminiAPIEndpoint(),
        ),
    ],
)
```

## Options / Props

### Default models

| Constant | Default model ID | `ModelType` | Purpose |
| --- | --- | --- | --- |
| `DEFAULT_MODEL` | `"gemini-4-hydrogen"` | `ModelType.TEXT` (`"text"`) | Primary agent reasoning, conversation, and tool orchestration. |
| `DEFAULT_IMAGE_GENERATION_MODEL` | `"gemini-3.1-flash-lite-image"` | `ModelType.IMAGE` (`"image"`) | Image generation when `BuiltinTools.GENERATE_IMAGE` is called. |

## Notes

- Merge priority when `LocalAgentConfig` resolves its target list: (1) explicit `models` (`list[ModelTarget]`) added first as configured; (2) shorthand `model` (`str` or `ModelTarget`) appended after `models` (a `ModelTarget` without `endpoint` inherits the shorthand endpoint built from `vertex`, `api_key`, `project`, and `location`); (3) defaults per missing `ModelType`: `DEFAULT_MODEL` only if no earlier entry covers `ModelType.TEXT`, `DEFAULT_IMAGE_GENERATION_MODEL` only if none covers `ModelType.IMAGE`. When multiple entries declare the same `ModelType`, the first match wins.
- Passing a model ID string to `model` replaces the default text model, inherits top-level auth settings, and keeps the default image model.
- `ModelTarget.types` defaults to `[ModelType.TEXT]`, and every `ModelTarget` in `models` must specify a valid `endpoint` (`GeminiAPIEndpoint` or `VertexEndpoint`). On local sessions the runtime builds its API client from the first `ModelType.TEXT` target's endpoint (sharing backend, credentials, `base_url`, headers, and options across image generation requests) while using the first `ModelType.IMAGE` target's `name`.
- To assign a different model ID to a subagent (running on the parent agent's endpoint), set `model` on `SubagentConfig`.
- Both constants can be imported from `google.antigravity.models`.
- Source: https://antigravity.google/docs/sdk/models (retrieved 2026-12-07)

## Related

- [gemini-model-options.md](./gemini-model-options.md)
- [authentication.md](./authentication.md)
- [local-agent-config-fields.md](./local-agent-config-fields.md)
- [static-subagents.md](./static-subagents.md)
