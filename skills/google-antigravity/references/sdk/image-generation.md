---
source: https://antigravity.google/docs/sdk/streaming
---

# Image generation (BuiltinTools.GENERATE_IMAGE)

`BuiltinTools.GENERATE_IMAGE` (`"generate_image"`) lets the agent synthesize images and save them to disk (under `app_data_dir` by default).

## Signature / Usage

```python
from google.antigravity import (
    Agent,
    BuiltinTools,
    CapabilitiesConfig,
    GeminiAPIEndpoint,
    LocalAgentConfig,
    ModelTarget,
    ModelType,
)

config = LocalAgentConfig(
    models=[
        ModelTarget(
            name="gemini-3.1-flash-lite-image",
            types=[ModelType.IMAGE],
            # Or use VertexEndpoint(...) on Gemini Enterprise (see Authentication)
            endpoint=GeminiAPIEndpoint(),
        ),
    ],
    capabilities=CapabilitiesConfig(
        enabled_tools=[BuiltinTools.GENERATE_IMAGE],
    ),
)

async with Agent(config) as agent:
    response = await agent.chat(
        "Generate a 16:9 isometric diagram of an event-driven pipeline named "
        "'event_pipeline' and return the saved file path."
    )
    print(await response.text())
```

## Notes

- `GENERATE_IMAGE` is included in `BuiltinTools.default()`; when you restrict `enabled_tools`, include it explicitly.
- By default `LocalAgentConfig` routes image generation to `gemini-3.1-flash-lite-image` (`DEFAULT_IMAGE_GENERATION_MODEL` in `google.antigravity.models`). To customize the image model, pass a `ModelTarget` with `types=[ModelType.IMAGE]` and an explicit `endpoint` (required on every entry in `models`; shorthand endpoints are not auto-populated onto `models` items).
- Remove the tool with `disabled_tools=[BuiltinTools.GENERATE_IMAGE]`.
- Source: https://antigravity.google/docs/sdk/streaming (retrieved 2026-12-07)

## Related

- [models-and-targets.md](./models-and-targets.md)
- [builtin-tools.md](./builtin-tools.md)
- [multimodal-inputs.md](./multimodal-inputs.md)
