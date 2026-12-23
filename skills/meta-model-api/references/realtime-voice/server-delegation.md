---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py
---

# Server-side delegation

With `"type": "RESPONSES"`, the voice model hands a request to a Muse model that the API runs; that model calls your function tools, and your server returns text.

## Signature / Usage

In the handshake:

```python
        session["delegation"] = {
            "type": "RESPONSES",
            "responses": {
                "model": DELEGATION_MODEL,
                "instructions": LOOK_BACKEND_INSTRUCTIONS,
                "reasoning": {"effort": "low"},
                "tools": [LOOK_TOOL],
            },
        }
```

```python
LOOK_TOOL = {
    "type": "function",
    "name": "look_at_camera",
    "description": (
        "Look through the user's camera right now and answer a question about what it shows. "
        "Call it for any question about what the user sees, holds or has around them."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "What to find out, in the user's words.",
            }
        },
        "required": ["question"],
    },
}
```

Record each call, run the tool, and send the outputs in the order the calls came:

```python
    async def on_tool_call(self, message: dict) -> None:
        delegation_id, call_id = message["delegation_id"], message["call_id"]
        name, arguments = message.get("name", ""), message.get("arguments") or "{}"
        state = self.pending.setdefault(
            delegation_id,
            # Adapted: "lock" is not in the source.
            {"calls": [], "outputs": {}, "sent": 0, "paused": False, "lock": asyncio.Lock()},
        )
        state["calls"].append(call_id)
        self.log(f"tool call {name}({arguments})")
        await self.to_page(
            "app.tool_call", call_id=call_id, name=name, arguments=arguments
        )
        if name == "look_at_camera":
            # It takes a moment, so it runs in a task; the output may arrive after the pause.
            self.spawn(self.look_at_camera(delegation_id, call_id, arguments))
        else:
            await self.tool_output(
                delegation_id, call_id, json.dumps({"error": f"unknown tool {name}"})
            )
```

```python
    async def tool_output(self, delegation_id: str, call_id: str, output: str) -> None:
        """Keep a finished tool's output, and send every output that's next in line.

        The server matches outputs to calls by the order they arrive, not by call_id, so outputs go out in
        the order the calls came, even when a later tool finishes first.
        """
        state = self.pending.get(delegation_id)
        if state is None:  # the delegation ended (cancelled, superseded or failed)
            self.log(f"dropped the output for {call_id}: its delegation has ended")
            return
        state["outputs"][call_id] = clip(output)
        # Adapted: one sender at a time, and stop if the delegation ended meanwhile.
        async with state["lock"]:
            while (
                self.pending.get(delegation_id) is state
                and state["sent"] < len(state["calls"])
                and state["calls"][state["sent"]] in state["outputs"]
            ):
                next_call = state["calls"][state["sent"]]
                await self.send_tool_output(next_call, state["outputs"][next_call])
                state["sent"] += 1
        await self.continue_if_ready(delegation_id)

    async def send_tool_output(self, call_id: str, output: str) -> None:
        # Tool outputs are text, wrapped as {"type": "text", "value": ...}.
        item = {
            "type": "function_call_output",
            "call_id": call_id,
            "output": {"type": "text", "value": output},
        }
        await self.voice.send(event("delegation.item.create", item=item))
        await self.to_page("app.tool_output", call_id=call_id, output=output)
```

When the step ends, let the model continue once every output is out:

```python
    async def on_delegation_done(self, message: dict) -> None:
        """A delegation step ended. With output_text, that's the answer, which the voice model speaks. A
        cancelled, superseded or failed delegation is over. Otherwise, if the step called tools, the model is
        waiting for their outputs: once every one has gone out, let it continue."""
        delegation_id = message.get("delegation_id", "")
        status = message.get("status")
        state = self.pending.get(delegation_id)
        if message.get("output_text") or status in (
            "cancelled",
            "superseded",
            "failed",
        ):
            self.pending.pop(delegation_id, None)
            if status in ("cancelled", "superseded", "failed"):
                self.log(f"delegation {status}")
            return
        if state is None:  # the step called no tools, so there's nothing to wait for
            return
        state["paused"] = True
        await self.continue_if_ready(delegation_id)

    async def continue_if_ready(self, delegation_id: str) -> None:
        state = self.pending.get(delegation_id)
        if (
            state is not None
            and state["paused"]
            and state["sent"] == len(state["calls"])
        ):
            del self.pending[delegation_id]
            # No ID needed: the server finds the delegation from the outputs' call_ids.
            await self.voice.send(event("delegation.response.create"))
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `delegation.type` | `"RESPONSES"` |
| `delegation.responses.model` | `"muse-ember-1.1"`; without it the server uses its default |
| `delegation.responses.instructions` | Instructions for the delegation model |
| `delegation.responses.reasoning` | `{"effort": "low"}` |
| `delegation.responses.tools` | Function tools and `web_search` only; other types fail the handshake |
| `conversation.delegation.created` | Event: the voice model has delegated |
| `delegation.tool_call` | Event with `delegation_id`, `call_id`, `name`, `arguments` (JSON string) |
| `delegation.item.create` | Client event; `item` is `{"type": "function_call_output", "call_id", "output": {"type": "text", "value"}}` |
| `delegation.item.created` | Event that acknowledges an output |
| `delegation.response.done` | Event at the end of a step: `output_text` with the answer, or `status` |
| `delegation.response.create` | Client event that continues the delegation; needs no id |

## Notes

- **Send outputs in call order.** The server matches them by arrival, not by `call_id`. A swapped pair attaches answers to the wrong calls without an error.
- Adapted: the source has no lock. Its `sent` count changes only after the awaited send, so two tools that finish close together can send the same output twice and shift every later match. The example adds an `asyncio.Lock` per delegation and rechecks that the delegation is still pending.
- A step that ends with neither `output_text` nor a final status is waiting for its tool outputs.
- After `cancelled`, `superseded`, or `failed`, forget the calls of that delegation and do not continue it.
- The limit to function tools and `web_search`, and the `delegation.item.created` acknowledgement, are stated in the recipe's `AGENTS.md` and do not appear in its code.
- Tool outputs must be text; images are not accepted. A text item over 1,024 tokens is rejected.
- Do not set `session.delegation_instructions` here. The server decides what to hand over from the tools, so say in each `description` when the tool is needed.
- The key also needs access to the delegation model, and its Responses API usage is separate from the voice session.
- `arguments` is model output. Parse it defensively and validate it before you act on it, and return an error text for an unknown tool.
- Keep `delegation.*` events on the server. `to_page()` sends the recipe's own `app.*` demo events; the source says a production relay would not send them.
- `on_tool_call` logs the arguments, which hold what the user said. Leave that out where such data must not be logged.
- `look_at_camera` runs as a task; its code is in [Voice assistant with a camera tool](../../samples/voice-camera-tool.md). `event()` is on the [handshake page](./session-handshake.md) and `clip()` on [Developer notes](./developer-notes.md).
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/relay.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/AGENTS.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/01_voice_relay_with_vision/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Client-side delegation](./client-delegation.md)
- [Voice assistant with a camera tool](../../samples/voice-camera-tool.md)
- [Function tools](../responses/function-tools.md)
