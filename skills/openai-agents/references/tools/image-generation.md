# Image Generation

Hosted `image_generation` tool: generates or edits images from a text prompt (and optional image inputs) using GPT Image models: `gpt-image-2.5-sunburst` (precise editing), `gpt-image-2.5-flare` (fast, high-quality generation), `gpt-image-2`, `gpt-image-1.5`, and `gpt-image-1-mini`. The model automatically optimizes text inputs for improved performance. Set the `image_generation` tool's `model` to pick the GPT Image model; use a supported mainline model in the top-level Responses `model` field.

## Signature / Usage

```javascript
const response = await openai.responses.create({
  model: "gpt-6.3-astra",
  input:
    "Generate an image of gray tabby cat hugging an otter with an orange scarf",
  tools: [{ type: "image_generation", model: "gpt-image-2.5-sunburst" }],
});

const imageData = response.output
  .filter((output) => output.type === "image_generation_call")
  .map((output) => output.result);
```

Force the tool call with `tool_choice: {"type": "image_generation"}`.

Streaming partial images:

```javascript
const stream = await openai.responses.create({
  model: "gpt-6.3-astra",
  input: "Draw a river made of white owl feathers ...",
  stream: true,
  tools: [{ type: "image_generation", model: "gpt-image-2.5-sunburst", partial_images: 2 }],
});

for await (const event of stream) {
  if (event.type === "response.image_generation_call.partial_image") {
    // event.partial_image_index, event.partial_image_b64
  } else if (event.type === "response.completed") {
    // event.response.output filtered for image_generation_call
  }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `size` | e.g. `"1024x1024"`, `"1024x1536"`, `"auto"` | Image dimensions |
| `quality` | `"low" \| "medium" \| "high" \| "auto"` (also `"xhigh"` / `"max"`) | Rendering quality; `xhigh` and `max` are accepted only by `gpt-image-2.5-sunburst` and `gpt-image-2.5-flare`, not earlier GPT Image models. Default `auto` |
| `format` | string | Output file format |
| `compression` | `0`–`100` | Compression level for JPEG/WebP |
| `background` | `"transparent" \| "opaque" \| "auto"` | For `gpt-image-2`, transparent backgrounds are available in preview: set `background: "transparent"` and use `png` (the default) or `webp`; `jpeg` is not supported with transparent backgrounds |
| `action` | `"auto" \| "generate" \| "edit"` | Whether the model chooses, generates, or edits; default `auto` |
| `partial_images` | `1`–`3` | Number of streamed partial images |

## Notes

- Updated 2026-12-23: model IDs follow the current official guide https://developers.openai.com/api/docs/guides/tools-image-generation (`.md` twin retrieved 2026-12-23).
- The `image_generation_call` output includes a base64-encoded `result` and, when the mainline model revises the prompt, a `revised_prompt` field.
- Multi-turn editing: reference `previous_response_id` or pass back the prior `image_generation_call` item (by `id`) as input to iteratively refine an image.
- Prompting tip: use `draw` / `edit` verbs; to combine images say "edit the first image by adding this element from the second image" rather than "combine"/"merge".
- `gpt-image-1` was shut down on October 23, 2026 (see the official deprecations page, entry `2026-04-22-legacy-gpt-model-snapshots`).
- `size`, `quality`, and `background` support `auto`. `gpt-image-2` supports flexible `size` values that meet its resolution constraints.
- If the application serves individual end users, send a stable, privacy-preserving `safety_identifier` on each top-level Responses request, including later edits; it is a request parameter, not an `image_generation` tool option.
- Input images can be provided via file IDs or base64 data.
- Non-deprecated mainline models with documented support (use in the top-level `model` field): `chat-latest`, `gpt-5.2`, `gpt-5.2-pro`, `gpt-5.4`, `gpt-5.4-mini`, `gpt-5.4-pro`, `gpt-5.5`, `gpt-5.5-pro`, `gpt-5.6-cyber`, `gpt-5.6-luna`, `gpt-5.6-sol`, `gpt-5.6-terra`, `gpt-6-astra`, `gpt-6-cyber`, `gpt-6-luna`, `gpt-6-sol`, `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.3-astra`. The GPT Image model itself is not a valid top-level `model` value; check Deprecations for availability and shutdown dates.
- Source: https://developers.openai.com/api/docs/guides/tools-image-generation (fetched 2026-11-14).

## Related

- [Code Interpreter](./code-interpreter.md)
