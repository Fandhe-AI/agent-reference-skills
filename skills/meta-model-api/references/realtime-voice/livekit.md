---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/livekit_agent.py
---

# LiveKit Agents

`RealtimeModel` from the LiveKit Meta plugin puts `muse-realtime-voice-1.0` in an `AgentSession`, with no separate speech-to-text, text-to-speech, or VAD.

## Signature / Usage

Server-side delegation: expose a function tool.

```python
class ServerSideAgent(VoiceAgent):
    """Server-side delegation: a Muse model decides when to call get_weather."""

    @function_tool
    async def get_weather(self, context: RunContext, city: str) -> str:
        """Get the current weather in a city.

        Args:
            city: The city name, such as Paris.
        """
        conditions = WEATHER.get(city.strip().lower(), "no weather data for this city")
        return f"{city}: {conditions}"
```

Client-side delegation: expose a single function named `delegate`.

```python
class ClientSideAgent(VoiceAgent):
    """Client-side delegation: the voice model hands each request to `delegate`."""

    @function_tool
    async def delegate(self, context: RunContext, request: str) -> str:
        """Look up the current weather in Paris, London or Tokyo.

        Args:
            request: What the user asked, in the voice model's transcript.
        """
        return answer(request)
```

Start the session:

```python
server = AgentServer()


@server.rtc_session()
async def entrypoint(ctx: JobContext) -> None:
    # RealtimeModel reads your key from MODEL_API_KEY. The tool's name and
    # docstring describe what can be delegated.
    session = AgentSession(llm=RealtimeModel(voice="rain", responses_model="muse-ember-1.1"))
    await session.start(agent=create_agent(), room=ctx.room)
```

The agent speaks first:

```python
    async def on_enter(self) -> None:
        # The agent speaks first. The greeting goes in as a developer instruction.
        self.session.generate_reply(instructions=GREETING)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `voice` | Voice id, `"rain"` in the recipe |
| `responses_model` | Delegation model, `"muse-ember-1.1"` |
| `delegation` | `"auto"` (default), `"responses"`, `"client"`, or `None` |
| `delegation_instructions` | When to delegate |
| `turn_detection` | `"native_vad"` by default |
| `endpointing_delay_ms` | 200, 400, 600, 800, or 1000 |
| `reasoning_effort` | Such as `"low"` |
| `web_search` | `True` adds web search |
| `api_key` | Without it, the plugin reads `MODEL_API_KEY`, then `META_API_KEY` |

## Notes

- With `"auto"`, a sole `delegate` function selects client-side delegation. Any other function, or web search, selects server-side. With neither, delegation is off.
- Adding a second function next to `delegate` switches `"auto"` to server-side delegation.
- Python 3.10 or later. The recipe installs the framework and the plugin from one source checkout of LiveKit Agents and names no released version, so the interface can change. The commands are in [Realtime voice commands](../../scripts/realtime-voice.md).
- The plugin sends silence when input pauses, and connected time is billed. End the session when the call ends.
- A change of instructions or tools can open a new session with recent turns as history. A restored request does not trigger delegation.
- A typed user message that asks for a reply produces an error.
- `WEATHER`, `GREETING`, `INSTRUCTIONS`, `answer()`, `create_agent()`, `VoiceAgent`, and the imports are omitted. `WEATHER` holds canned sample values.
- LiveKit Agents is a separate project with its own license and documentation. Only what this recipe uses is described here.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/livekit_agent.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Pipecat](./pipecat.md)
- [Server-side delegation](./server-delegation.md)
- [Client-side delegation](./client-delegation.md)
