---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities
---

# Configure Gemini capabilities in Live API

Configure tool use (function calling, Model Context Protocol tools, Grounding with Google Search) and live audio capabilities (affective dialog, proactive audio) for Gemini Live API sessions.

## Signature / Usage

The examples assume application default credentials (ADC), set up as in [start-manage-session.md](./start-manage-session.md).

### Function calling

All functions must be declared at the start of the session by sending tool definitions as part of the `LiveConnectConfig` message. With Gemini 3.8 Live, function declarations can also be added later in a context update (start-manage-session.md; not in the official docs for this page). Gemini Live API supports asynchronous function calling (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/asynchronous-function-calling).

Adapted (not in the official docs): removed a stray `)` after `await session.send_realtime_input(text=text_input)` that made the sample a syntax error, the loop also collects the model's audio answer (`message.data`), and each call is validated before the tool runs, with an `error` response under the same `id` for a bad name or arguments; only the function name is printed (Notes).

```python
import asyncio

from google import genai
from google.genai.types import (
    Content,
    LiveConnectConfig,
    Part,
)

# Initialize the client.
client = genai.Client(
    enterprise=True,
    project="GOOGLE_CLOUD_PROJECT",  # Replace with your project ID
    location="LOCATION",  # Replace with your location
)

MODEL_ID = "gemini-3.8-live"


def get_current_weather(location: str) -> str:
    """Example method. Returns the current weather.

    Args:
        location: The city and state, e.g. San Francisco, CA
    """
    weather_map: dict[str, str] = {
        "Boston, MA": "snowing",
        "San Francisco, CA": "foggy",
        "Seattle, WA": "raining",
        "Austin, TX": "hot",
        "Chicago, IL": "windy",
    }
    return weather_map.get(location, "unknown")


async def main():
    config = LiveConnectConfig(
        response_modalities=["AUDIO"],
        tools=[get_current_weather],
    )

    async with client.aio.live.connect(
        model=MODEL_ID,
        config=config,
    ) as session:
        text_input = "Get the current weather in Boston."
        print(f"Input: {text_input}")

        await session.send_realtime_input(text=text_input)

        audio = bytearray()
        async for message in session.receive():
            if message.tool_call:
                function_responses = []
                for function_call in message.tool_call.function_calls:
                    print(f"FunctionCall > {function_call.name}")
                    args = function_call.args or {}
                    location = args.get("location")
                    if function_call.name != "get_current_weather":
                        response = {"error": f"Unknown function: {function_call.name}"}
                    elif set(args) != {"location"} or not isinstance(location, str) or not location.strip():
                        response = {"error": "Expected exactly one non-empty string argument: location"}
                    else:
                        # Execute the tool and send the response back to the model.
                        response = {"result": get_current_weather(location)}
                    function_responses.append(
                        {
                            "name": function_call.name,
                            "response": response,
                            "id": function_call.id,
                        }
                    )
                if function_responses:
                    await session.send_tool_response(function_responses=function_responses)
            elif message.data:
                audio.extend(message.data)
        print(f"Answer: {len(audio)} bytes of audio")


if __name__ == "__main__":
    asyncio.run(main())
```

### Grounding with Google Search

Include `google_search` in the `tools` list. "Unlike function calling, the server-side integration handles the retrieval of information automatically."

Adapted (not in the official docs): the receive loop body was `pass`, so a successful run showed nothing; it now counts the audio bytes and prints the total when `receive()` ends (Notes).

```python
import asyncio

from google import genai
from google.genai.types import (
    Content,
    LiveConnectConfig,
    Part,
)

# Initialize the client.
client = genai.Client(
    enterprise=True,
    project="GOOGLE_CLOUD_PROJECT",  # Replace with your project ID
    location="LOCATION",  # Replace with your location
)

MODEL_ID = "gemini-3.8-live"


async def main():
    config = LiveConnectConfig(
        response_modalities=["AUDIO"],
        tools=[{"google_search": {}}],
    )

    async with client.aio.live.connect(
        model=MODEL_ID,
        config=config,
    ) as session:
        text_input = "What is the current weather in Toronto, Canada?"
        print(f"Input: {text_input}")

        await session.send_realtime_input(text=text_input)

        audio_bytes = 0
        async for message in session.receive():
            # Consume the messages from the model.
            # In native audio, the model response is in audio format.
            if message.data:
                audio_bytes += len(message.data)
        print(f"Answer: {audio_bytes} bytes of audio")


if __name__ == "__main__":
    asyncio.run(main())
```

### MCP tools with the Agent Development Kit (ADK)

Install ADK with the `mcp` extra:

```bash
pip install "google-adk[mcp]"
```

Replace `PROJECT_ID` with your Google Cloud project ID and `MCP_SERVER_URL` with your Streamable HTTP MCP server URL (for example, `http://127.0.0.1:8765/mcp`). ADK runs whatever tools that server exposes when the model calls them, so expose only tools you trust the model to call and use a server you control.

The sample uses `os.environ.setdefault`, which keeps values already in the environment, so an existing `GOOGLE_GENAI_USE_ENTERPRISE`, `GOOGLE_CLOUD_PROJECT` or `GOOGLE_CLOUD_LOCATION` takes precedence over the values in the sample. Check or unset them before running.

Adapted (not in the official docs): the loop tracks unanswered tool calls by `id` and ends on the first `turn_complete` with none pending, whether or not a transcription arrived, unless its status is `IN_PROGRESS`; `asyncio.timeout(120)` (Python 3.11 or later) bounds it, and `live_request_queue.close()` runs in `finally`; tool calls and responses are logged by name only, not with their arguments or results, and the transcript by length (Notes).

```python
import asyncio
import contextlib
import os

from google.adk.agents import Agent, LiveRequestQueue, RunConfig
from google.adk.agents.run_config import StreamingMode
from google.adk.runners import InMemoryRunner
from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams
from google.genai import types

os.environ.setdefault("GOOGLE_GENAI_USE_ENTERPRISE", "TRUE")
os.environ.setdefault("GOOGLE_CLOUD_PROJECT", "PROJECT_ID")
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "us-central1")

async def main() -> None:
  # 1. Connect to the Streamable HTTP MCP service
  mcp_toolset = McpToolset(
      connection_params=StreamableHTTPConnectionParams(
          url="MCP_SERVER_URL",
      )
  )

  # 2. Create the ADK Agent with a Gemini Live model and the MCP toolset
  agent = Agent(
      name="mcp_live_agent",
      model="gemini-3.8-live",
      instruction="You are a helpful assistant. Use the provided MCP tools when needed.",
      tools=[mcp_toolset],
  )

  runner = InMemoryRunner(agent=agent, app_name="mcp_live_demo")
  session = await runner.session_service.create_session(
      app_name="mcp_live_demo",
      user_id="user_1",
  )

  # 3. Configure bidirectional streaming and send a prompt
  live_request_queue = LiveRequestQueue()
  run_config = RunConfig(
      streaming_mode=StreamingMode.BIDI,
      response_modalities=[types.Modality.AUDIO],
      output_audio_transcription=types.AudioTranscriptionConfig(),
  )

  live_request_queue.send_content(
      types.Content(
          role="user",
          parts=[types.Part.from_text(text="What is the weather in Paris?")],
      )
  )

  # 4. Stream Live events (ADK automatically executes MCP tools)
  pending_call_ids = set()

  try:
    async with asyncio.timeout(120), contextlib.aclosing(
        runner.run_live(
            user_id="user_1",
            session_id=session.id,
            live_request_queue=live_request_queue,
            run_config=run_config,
        )
    ) as live_events:
      async for event in live_events:
        for call in event.get_function_calls():
          print(f"[MCP Tool Call] {call.name}")
          pending_call_ids.add(call.id)

        for resp in event.get_function_responses():
          print(f"[MCP Tool Response] {resp.name}: received")
          pending_call_ids.discard(resp.id)

        if event.output_transcription and event.output_transcription.finished:
          print(f"[Transcript] {len(event.output_transcription.text or '')} characters")

        # Wait for the final response turn after tool execution completes
        if event.turn_complete:
          if pending_call_ids:
            continue
          if event.interaction_status == types.InteractionStatus.IN_PROGRESS:
            continue
          break
  except TimeoutError:
    print("No final turn within 120 seconds.")
  finally:
    live_request_queue.close()
    await mcp_toolset.close()
    await runner.close()

if __name__ == "__main__":
  asyncio.run(main())
```

### Affective dialog

Affective dialog configuration is only required for `gemini-live-2.5-flash-native-audio`. This section doesn't apply to `gemini-3.8-live`.

Adapted (not in the official docs): added the import; `LiveConnectConfig` is in `google.genai.types` (google-genai 3.6.1).

```python
from google.genai.types import LiveConnectConfig

config = LiveConnectConfig(
    response_modalities=["AUDIO"],
    enable_affective_dialog=True,
)
```

### Proactive audio

Proactive audio configuration is only required for `gemini-live-2.5-flash-native-audio`. Proactive audio is included in `gemini-3.8-live`.

Adapted (not in the official docs): added the import; `ProactivityConfig` and `LiveConnectConfig` are in `google.genai.types` (google-genai 3.6.1).

```python
from google.genai.types import LiveConnectConfig, ProactivityConfig

config = LiveConnectConfig(
    response_modalities=["AUDIO"],
    proactivity=ProactivityConfig(proactive_audio=True),
)
```

Example conversation from the source:

```text
Prompt: "You are an AI assistant in Italian cooking; only chime in when the topic is about Italian cooking."

Speaker A: "I really love cooking!" (No response from Gemini.)

Speaker B: "Oh yes, me too! My favorite is French cuisine." (No response from
Gemini.)

Speaker A: "I really like Italian food; do you know how to make a pizza?"

(Italian cooking topic triggers response from Gemini.)
Gemini Live API: "I'd be happy to help! Here's a recipe for a pizza."
```

## Notes

- Function calling: "To enable function calling, include `function_declarations` in the `tools` list in the setup message". The model generates a function call; your application executes the code and sends the results back to the model.
- MCP tools: "The Google Gen AI SDK doesn't automatically execute Model Context Protocol (MCP) tool calls in Gemini Live API sessions." Either manage MCP tool calls directly (your application manages the MCP client session, executes tool calls and returns results with `send_tool_response`) or use the ADK `McpToolset` class, which discovers tools from your MCP server, converts their schemas into function declarations, runs MCP tool calls during the bidirectional stream, and sends the tool responses back to the model. The ADK sample's `live_request_queue.send_content(...)` is the ADK `LiveRequestQueue` method (google-adk 2.15.0 `google/adk/live/live_request_queue.py`), not the Gen AI SDK session method `send_client_content`.
- Affective dialog: when enabled, the model attempts to understand and respond based on the tone of voice and emotional expressions of the user.
- Proactive audio: configure the `proactivity` field in the setup message and set `proactive_audio` to `true`.
- The Gemini API does not support combining search tools (such as `googleSearch`) with non-search tools (such as function calling or the Agent Platform RAG Engine `retrieval` tool) in the same setup request. Multiple tools are supported only when they are all search tools.
- Risk: tool calls are chosen by the model. The function-calling sample runs a local lookup only; the MCP sample's risk is stated above its fence (the source example uses plain `http://` on localhost).
- Affective Dialog "can produce unexpected results".
- Proactive audio billing: input audio tokens are charged while Gemini listens; output audio tokens are charged only when Gemini responds. Pricing: https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing
- Proactive audio behaviors: responds with minimal latency after the user finishes, avoids interruptions from background noise or external chatter, handles back-channel interruptions, and can co-listen to an audio file and answer questions about it later.
- Corrected from the official docs: removed a stray `)` line (`        )`) after `await session.send_realtime_input(text=text_input)` in the function-calling sample.
- The source also shows several Colab notebook links.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/configure-gemini-capabilities (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the affective dialog and proactive audio snippets use `LiveConnectConfig` (and `ProactivityConfig`) without importing them, so each now imports them from `google.genai.types`.
- Adapted from the official docs: the ADK example ended only on a `turn_complete` after a non-empty output transcription (`has_model_output`), so a final turn without one never reached `live_request_queue.close()`. The example tracks unanswered calls by `id` (google-adk 2.15.0 gives a live call an `id` if it has none and copies it to the response) and ends on the first `turn_complete` with none pending, except with `interaction_status` `IN_PROGRESS` (google-adk 2.15.0 `Event`: "more turns will follow"), stops after 120 seconds (also if a call never gets a response), and closes the queue in `finally`. The source printed `call.args` and `resp.response`, which can put user input or tool data in logs; only the names are printed, and the transcript as its length. The proactive audio sample used `ProactivityConfig` without importing it.
- Adapted from the official docs: the Google Search sample's receive loop was `pass`; it now adds `len(message.data)` (google-genai 3.6.1 `LiveServerMessage.data`) and prints the total after `receive()` ends.
- Adapted from the official docs: the function-calling sample called `get_current_weather(**function_call.args)` for any tool name and arguments, so a bad call raised `TypeError` before a tool response was sent. It now checks the name and that `args` is exactly a non-empty string `location`, and otherwise returns an `error` in `response` with the call's `id` (the google-genai 3.6.1 `FunctionResponse.response` field describes an "error" key for error details). Only the function name is printed, because `function_call` includes the arguments.
- Adapted from the official docs: the function-calling loop handled only `message.tool_call`, so the model's spoken answer after the tool response was dropped; it now appends `message.data` (google-genai 3.6.1 `LiveServerMessage.data`: "Returns the concatenation of all inline data parts in the response.") until `receive()` ends at the turn's end.

## Related

- [start-manage-session.md](./start-manage-session.md)
- [live-api-reference.md](./live-api-reference.md)
- [configure-language-voice.md](./configure-language-voice.md)
