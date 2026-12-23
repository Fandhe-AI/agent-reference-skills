---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py
---

# Voice assistant with a camera tool

The voice model delegates a question about the camera; the relay asks the page for one fresh frame, and `muse-ember-1.1` answers from it.

## Signature / Usage

What the delegation model is told:

```python
LOOK_BACKEND_INSTRUCTIONS = (
    "You see through the user's camera for a voice assistant. Use look_at_camera for anything about what the "
    "user sees, holds or has around them, and never guess what the camera shows. Answer in one or two plain "
    "sentences: the voice assistant reads your answer aloud."
)
```

Run the tool: request a frame, wait for it, ask the vision model, and always return text.

```python
    async def look_at_camera(
        self, delegation_id: str, call_id: str, arguments: str
    ) -> None:
        """Ask the page for a fresh frame, then have Muse Ember answer the question about it."""
        try:
            question = str(json.loads(arguments).get("question") or "")
        except (ValueError, AttributeError):
            question = ""
        frame = asyncio.get_running_loop().create_future()
        self.frames[call_id] = frame
        await self.to_page("app.capture", call_id=call_id)
        try:
            image = await asyncio.wait_for(frame, LOOK_FRAME_TIMEOUT)
            if image is None:
                raise TimeoutError
            output, _ = await vision.answer(image, question)
        except TimeoutError:
            output = "The camera is off, so nothing can be seen right now."
        except vision.VisionError as e:
            output = f"The camera couldn't be read: {e}"
        finally:
            self.frames.pop(call_id, None)
        await self.tool_output(delegation_id, call_id, output)
```

Validate the frame that the page sends:

```python
    def on_frame(self, frame: dict) -> None:
        image = frame.get("image")
        valid = (
            isinstance(image, str)
            and image.startswith("data:image/jpeg;base64,")
            and len(image) <= MAX_FRAME_CHARS
        )
        call_id = frame.get("call_id")
        # Adapted: ignore a call_id that is not a string.
        waiting = self.frames.get(call_id) if isinstance(call_id, str) else None
        if (
            waiting is not None
        ):  # a fresh frame for look_at_camera; no image means the camera is off
            if not waiting.done():
                waiting.set_result(image if valid else None)
```

Ask `muse-ember-1.1` about the frame through Chat Completions:

```python
ANSWER_PROMPT = (
    "You are the eyes of a voice assistant. Answer the question about this camera frame in one or two short "
    "sentences, from what's visible only. If the frame can't answer it, say briefly what you can see instead. "
    "Don't describe people's faces, expressions or identity.\n\nQuestion: {question}"
)
```

```python
def _client() -> AsyncOpenAI:
    global client
    if client is None:
        # The OpenAI SDK does not auto-read MODEL_API_KEY, so pass it explicitly.
        client = AsyncOpenAI(
            base_url="https://api.meta.ai/v1", api_key=os.environ["MODEL_API_KEY"]
        )
    return client


def _image(data_url: str) -> dict:
    return {"type": "image_url", "image_url": {"url": data_url}}


async def _ask(content: list[dict]) -> str:
    try:
        response = await _client().chat.completions.create(
            model=VISION_MODEL,
            messages=[{"role": "user", "content": content}],
            # Minimal reasoning keeps each description quick, and descriptions don't need more.
            reasoning_effort="minimal",
            max_completion_tokens=1000,
        )
    except APIError as e:
        raise VisionError(f"{VISION_MODEL} request failed: {e}") from None
    text = (response.choices[0].message.content or "").strip()
    if not text:
        raise VisionError(f"{VISION_MODEL} returned no text")
    return text
```

```python
async def answer(image: str, question: str) -> tuple[str, float]:
    """Return (answer, seconds): the look_at_camera tool's answer about one fresh frame."""
    start = time.monotonic()
    prompt = ANSWER_PROMPT.format(question=question.strip() or "What can you see?")
    text = await _ask([{"type": "text", "text": prompt}, _image(image)])
    return text, time.monotonic() - start
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `"muse-ember-1.1"` (`VISION_MODEL`) |
| `reasoning_effort` | `"minimal"`, to answer quickly |
| `max_completion_tokens` | `1000`; the source notes that a tight cap can return nothing |
| `image_url.url` | JPEG data URL from the page |
| `LOOK_FRAME_TIMEOUT` | `5` seconds to wait for the frame |
| `MAX_FRAME_CHARS` | `2_000_000`, the largest frame accepted |

## Notes

- Tool outputs cannot hold images, so the relay returns the vision model's words about the frame.
- A camera that is off, a timeout, and a vision error each return an output. Without one the delegation model keeps waiting.
- Adapted: the source looks up `self.frames.get(frame.get("call_id") or "")`. A `call_id` that is a list or an object raises `TypeError` there and ends the session, so the example checks the type first.
- `on_frame` checks the prefix and the length of the data URL, not that it decodes to a valid JPEG.
- The prompt tells the model not to describe faces, expressions, or identity. Camera frames show people and private spaces, so get consent before you send them.
- Text in a frame reaches the model as input and can try to steer it.
- The tool definition and the order of outputs are in [Server-side delegation](../references/realtime-voice/server-delegation.md), and the handshake in [Realtime Voice session and handshake](../references/realtime-voice/session-handshake.md).
- The other mode of the recipe describes frames continuously and adds changes as [developer notes](../references/realtime-voice/developer-notes.md).
- The `on_frame` excerpt stops before the branch for that mode. `client` starts as `None` at module level; `VisionError`, `VISION_MODEL`, and the imports are omitted.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/vision.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/AGENTS.md (commit a734562; retrieved 2026-12-23)

## Related

- [Server-side delegation](../references/realtime-voice/server-delegation.md)
- [Server-side relay](../references/realtime-voice/server-side-relay.md)
- [Vision input](../references/chat-completions/vision-input.md)
