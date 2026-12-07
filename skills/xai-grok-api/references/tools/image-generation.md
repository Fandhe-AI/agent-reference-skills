---
source: https://docs.grok.com/developers/tools/image-generation
---

# Image Generation Tool

The image generation tool lets Grok create and edit images as part of a conversation, using the latest image models (`grok-imagine-image-2.0`).

## Signature / Usage

```python
import base64
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input="Generate an image of a corgi surfing a big wave, in the style of a Japanese woodblock print",
    tools=[{"type": "image_generation"}],
)

image_data = [
    output.result
    for output in response.output
    if output.type == "image_generation_call"
]

if image_data:
    with open("corgi_surfing.jpg", "wb") as f:
        f.write(base64.b64decode(image_data[0]))
```

xAI SDK:

```python
import os

from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import image_generation

client = Client(api_key=os.getenv("XAI_API_KEY"))

chat = client.chat.create(
    model="grok-4.7",
    tools=[image_generation()],
)
chat.append(user("Generate an image of a corgi surfing a big wave, in the style of a Japanese woodblock print"))
response = chat.sample()

print(response.content)
with open("image.jpeg", "wb") as f:
    f.write(response.image_outputs[0].image)
```

A completed output item:

```json
{
  "type": "image_generation_call",
  "id": "ig_d817cfd0-4f39-9cb3-bda2-44e538841ef2_call-a1b4dd05",
  "status": "completed",
  "prompt": "A corgi surfing a big wave, Japanese woodblock print style",
  "result": "/9j/4AAQSkZJRgABAQAAAQABAAD..."
}
```

Editing an input image:

```python
chat = client.chat.create(
    model="grok-4.7",
    tools=[image_generation(action="edit")],
)
```

## Options / Props

| Action | Behavior |
| --- | --- |
| `auto` | Default. The model can generate and edit images |
| `generate` | Text-to-image generation only |
| `edit` | Image editing only |

| SDK/API | Tool Name |
| --- | --- |
| xAI SDK | `image_generation` |
| OpenAI Responses API | `image_generation` |

## Notes

- The tool takes no size or format parameters; the model picks an aspect ratio per call. Ask in the request (for example "in a 9:16 vertical aspect ratio") to control it.
- In the xAI SDK, images are on `response.image_outputs` as decoded bytes. In the Responses API each image is an `image_generation_call` item whose `result` is base64 with no data-URL prefix. The `prompt` field shows the prompt the model wrote. Item IDs are prefixed `ig_` for generations and `ie_` for edits.
- Edit works on images you attach as input and on images generated earlier. For multi-turn editing, append the previous response (xAI SDK) or pass `previous_response_id` (Responses API); if you manage state yourself, pass previous output items including `image_generation_call` items back verbatim in `input`.
- Streaming: each call emits `in_progress`, `generating`, `completed` events, then a `response.output_item.done` event whose item carries the base64 result. Partial image previews are not emitted. In the xAI SDK use `include=["verbose_streaming"]`; decoded images are on `response.image_outputs` after the stream ends; `get_tool_call_type(tool_call) == "image_generation_tool"` identifies the call.
- Composes with other server-side tools such as web search in a single request. The Vercel AI SDK does not yet expose this tool.
- To control aspect ratio and resolution directly with an exact prompt, the official docs point to the image generation and image editing endpoints (`/developers/model-capabilities/images/generation`, `/developers/model-capabilities/images/editing`).
- Source: https://docs.grok.com/developers/tools/image-generation (retrieved 2026-12-07)

## Related

- [Tool combinations](./tool-combinations.md)
- [Streaming and sync](./streaming-and-sync.md)
