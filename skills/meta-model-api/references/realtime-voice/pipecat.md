---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/pipecat_bot.py
---

# Pipecat

`MetaRealtimeLLMService` puts `muse-realtime-voice-1.0` in a Pipecat pipeline, with a hosted Muse model or your own worker for delegated requests.

## Signature / Usage

Choose the delegation mode and create the service:

```python
def create_llm_and_context() -> tuple[MetaRealtimeLLMService, LLMContext]:
    """Put the weather tool in the context of the model that calls it."""
    api_key = os.environ["MODEL_API_KEY"]
    messages = [{"role": "developer", "content": GREETING}]
    if CLIENT_DELEGATION:
        # The worker receives the transcript since the previous delegation.
        backend = BackendLLMWorker(
            llm=OpenAILLMService(
                api_key=api_key,
                base_url="https://api.meta.ai/v1",
                settings=OpenAILLMService.Settings(
                    model=MODEL,
                    system_instruction=(
                        "Each message is a transcript of the recent conversation. "
                        + BACKEND_INSTRUCTIONS
                    ),
                ),
            ),
            context=LLMContext(tools=[get_weather]),
        )
        delegation = MetaRealtimeLLMService.ClientDelegation(backend=backend)
        context = LLMContext(messages=messages)
    else:
        delegation = MetaRealtimeLLMService.ResponsesDelegation(
            model=MODEL, instructions=BACKEND_INSTRUCTIONS
        )
        context = LLMContext(messages=messages, tools=[get_weather])

    llm = MetaRealtimeLLMService(
        api_key=api_key,
        settings=MetaRealtimeLLMService.Settings(
            system_instruction=INSTRUCTIONS,
            voice="rain",
            delegation_instructions=DELEGATION_INSTRUCTIONS
            if CLIENT_DELEGATION
            else None,
        ),
        delegation=delegation,
    )
    return llm, context
```

```python
async def get_weather(params: FunctionCallParams, city: str) -> None:
    """Get the weather in a city.

    Args:
        city: The city name, such as Paris.
    """
    conditions = WEATHER.get(city.strip().lower(), "no weather data for this city")
    await params.result_callback(f"{city}: {conditions}")
```

Build the pipeline:

```python
    user_aggregator, assistant_aggregator = LLMContextAggregatorPair(context)

    pipeline = Pipeline(
        [
            transport.input(),  # audio from the user
            user_aggregator,
            llm,  # Muse Realtime Voice
            transport.output(),  # audio to the user
            assistant_aggregator,
        ]
    )
    worker = PipelineWorker(
        pipeline,
        idle_timeout_secs=runner_args.pipeline_idle_timeout_secs,
        # End the session if the server refuses it (a bad key, say), instead of keeping
        # the user connected to a silent bot.
        processor_unusable_policy=ProcessorUnusablePolicy.END,
    )
```

Open the session when a client connects:

```python
    @transport.event_handler("on_client_connected")
    async def on_client_connected(transport, client):
        # The first context frame opens the session. Earlier audio is dropped.
        await worker.queue_frames([LLMRunFrame()])

    @transport.event_handler("on_client_disconnected")
    async def on_client_disconnected(transport, client):
        await runner.cancel()
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `api_key` | The Model API key, passed explicitly |
| `delegation` | `ResponsesDelegation(...)`, `ClientDelegation(backend=backend)`, or `None` |
| `ResponsesDelegation` | `model`, `instructions`, `reasoning_effort`, `web_search` |
| `Settings.system_instruction` | Instructions for the voice model |
| `Settings.voice` | Voice id, `"rain"` in the recipe |
| `Settings.delegation_instructions` | When to delegate, for client-side delegation |
| `Settings.endpointing_delay_ms` | 200, 400, 600, 800, or 1000 |
| `turn_detection` | `"native_vad"` by default; `"manual_endpointing"` needs a VAD in the user aggregator |

## Notes

- If `delegation` is omitted, functions in the voice context turn on server-side delegation whatever their names are. Without functions, delegation is off.
- For client-side delegation, put the tools in the worker's context, not in the voice context, and describe them in `delegation_instructions`.
- `LLMRunFrame()` opens the session. Audio that arrives before the first context frame is dropped.
- The bot speaks first because the context ends with a developer message. Start with an empty message list to let the user speak first.
- The worker calls Chat Completions on your key, in addition to the voice session. After an interruption it can go on working on a delegated request.
- The service sends silence when input pauses, and connected time is billed. End the session when the call ends.
- Python 3.11 or later. The recipe installs Pipecat from a source checkout and names no released version, so the interface can change. The commands are in [Realtime voice commands](../../scripts/realtime-voice.md).
- The development runner serves a page at `http://localhost:7860/client`. The recipe adds no sign-in, so do not expose it.
- `run_bot()` around the excerpts, the runner, the constants, and the imports are omitted. The handlers use the `worker` and `runner` of `run_bot()`.
- Pipecat is a separate project with its own license and documentation. Only what this recipe uses is described here.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/pipecat_bot.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [LiveKit Agents](./livekit.md)
- [Server-side delegation](./server-delegation.md)
- [Client-side delegation](./client-delegation.md)
