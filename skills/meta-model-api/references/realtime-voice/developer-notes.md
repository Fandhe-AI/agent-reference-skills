---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py
---

# Developer notes

A developer `instruction` item adds text to a running voice session, either as silent context or as something to act on now.

## Signature / Usage

```python
def developer_note(text: str) -> dict:
    """A developer instruction: added to the conversation silently, for the model to use when it's relevant."""
    return {
        "type": "instruction",
        "role": "developer",
        "content": [{"type": "input_text", "text": text}],
    }
```

Add silent context: send the item and nothing else.

```python
        note = clip(f"Camera: {text}")
        await self.voice.send(
            event("conversation.item.create", item=developer_note(note))
        )
```

Ask the model to act on it: follow the item with `response.create`.

```python
    async def developer(self, text: str, reply: bool = False) -> None:
        """A developer instruction. Without a reply it's a quiet note the model uses if asked; with one, the
        model acts on it now."""
        item = {
            "type": "instruction",
            "role": "developer",
            "content": [{"type": "input_text", "text": clip(text)}],
        }
        await self.ws.send(event("conversation.item.create", item=item))
        if reply:
            await self.request_reply()
```

Tell the model what the notes are in `session.instructions`:

```python
NOTES_INSTRUCTIONS = (
    "\n\nWhen the user's camera is on, you'll get developer notes starting with \"Camera:\" that describe what "
    "it shows right now. Treat them as what you can see, and use them when they're relevant. Don't comment on "
    "every update, and never mention the notes themselves."
)
```

Keep each item under the limit:

```python
def clip(text: str, limit: int = MAX_TEXT_CHARS) -> str:
    """Trim text to the limit at a word boundary, so an item is never rejected for its length."""
    text = text.strip()
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(" ,;:") + "..."
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `conversation.item.create` | Client event with `item` |
| `item.type` | `"instruction"` |
| `item.role` | `"developer"` |
| `item.content` | `[{"type": "input_text", "text": "…"}]` |
| `response.create` | Makes the model use the item now instead of from its next turn |

## Notes

- A text item over 1,024 tokens is rejected. The recipes cut at 3,500 characters, which they say keeps English text under the limit; text dense in tokens, such as JSON or code, reaches it sooner.
- Without a line in `session.instructions` that explains the notes, the notes can be spoken aloud or have no effect.
- Send a note only when something changed, so the conversation does not fill with near-identical text.
- A note carries developer authority. Text from a camera, a web page, or another user can hold instructions, so do not pass it through unchecked, and never let a browser send this event. The recipe itself only shortens the camera description with `clip()` before it adds the note.
- `event()` is on the [handshake page](./session-handshake.md). `request_reply()` sends `event("response.create")`. `MAX_TEXT_CHARS` is 3500.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/02_voice_coding_agent/voice_coding_agent.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/AGENTS.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Audio and turn-taking](./audio-and-turns.md)
- [Server-side relay](./server-side-relay.md)
- [Voice assistant with a camera tool](../../samples/voice-camera-tool.md)
