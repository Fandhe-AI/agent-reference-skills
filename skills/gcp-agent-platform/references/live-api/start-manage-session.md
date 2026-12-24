---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session
---

# Start and manage Gemini Live API sessions

A session is a continuous stream of audio or text exchanged with a Gemini Live model. Session lifecycle, from handshake to graceful termination, is controlled by the developer. This page covers starting a session (Agent Studio, Google Gen AI SDK, or WebSockets), extending and resuming sessions, updating system instructions and tools, context window compression, transcription and CMEK.

## Signature / Usage

### Start a session (Gen AI SDK)

This sample authenticates with application default credentials (ADC):

```bash
gcloud auth application-default login
```

Adapted (not in the official docs): the source prints `Session established. Sending audio...`, but this sample sends nothing and closes the connection, so it prints only `Session established.` (Notes).

```python
import asyncio
from google import genai

# Replace the PROJECT_ID and LOCATION with your Project ID and location.
client = genai.Client(vertexai=True, project="PROJECT_ID", location="LOCATION")

# Configuration
MODEL = "gemini-3.8-live"
config = {
   "response_modalities": ["audio"],
}

async def main():
   # Establish WebSocket session
   async with client.aio.live.connect(model=MODEL, config=config) as session:
       print("Session established.")

if __name__ == "__main__":
    asyncio.run(main())
```

### Detect an impending termination (goAway)

This snippet runs inside the `async with client.aio.live.connect(...) as session:` block of an `async` function, as in the session example above.

Adapted (not in the official docs): in google-genai 3.6.1 `session.receive()` ends at `IDLE` (with no status, at `turn_complete`), so the loop calls it again until the connection closes, re-raises any other `errors.APIError` (the check relies on google-genai 3.6.1 internals), and prints `Turn complete` each time `receive()` ends, not at a `turn_complete` with `IN_PROGRESS` (Notes).

```python
from google.genai import errors
from websockets.exceptions import ConnectionClosed

try:
    while True:
        async for response in session.receive():
            if response.go_away is not None:
                # The connection will soon be terminated
                print(response.go_away.time_left)
        print("Turn complete")
except (ConnectionClosed, errors.APIError) as e:
    if isinstance(e, errors.APIError) and not isinstance(e.__context__, ConnectionClosed):
        raise
    print(f"Connection closed: {e}")
```

### Resume a previous session

Important (from the source): "If you need to ensure zero data retention in your application, don't enable session resumption." To encrypt resumption data with CMEK, create the serving profile first (Notes): "Data stored before you create the serving profile isn't retroactively re-encrypted with your key."

Adapted (not in the official docs): `await session.send_content(content=...)` became `await session.send_client_content(turns=...)` in both places; google-genai 3.6.1 `AsyncSession` has no `send_content` method, and `send_client_content` takes the content as `turns`. The three `print` calls no longer print the handle, and the first session waits up to 30 seconds for a handle received after the turn completes. On a timeout or a closed connection it uses the latest handle it holds, with a warning, if the turn completed; otherwise it skips the reconnect. Any other `errors.APIError` is printed and ends the example. Received content is printed as a byte count, and the resumed loop's `break` on `turn_complete` is removed because it drops output after `IN_PROGRESS`; the receive waits at most 30 seconds (Notes).

```python
import asyncio
from google import genai
from google.genai import errors, types
import websockets

# Replace the PROJECT_ID and LOCATION with your Project ID and location.
client = genai.Client(vertexai=True, project="PROJECT_ID", location="LOCATION")

# Configuration
MODEL = "gemini-3.8-live"

async def resumable_session_example():
    """Demonstrates session resumption by connecting, disconnecting, and reconnecting."""
    session_handle = None

    print("Starting a new session...")
    try:
        async with client.aio.live.connect(
            model=MODEL,
            config=types.LiveConnectConfig(
                response_modalities=["audio"],
                session_resumption=types.SessionResumptionConfig(handle=None),
            ),
        ) as session:
            await session.send_client_content(
                turns=types.Content(role="user", parts=[types.Part(text="Hello!")])
            )
            latest_handle = None
            turn_done = False

            async def wait_for_handle():
                nonlocal latest_handle, turn_done
                while True:
                    async for message in session.receive():
                        update = message.session_resumption_update
                        if update and not update.resumable:
                            latest_handle = None
                        elif update and update.new_handle:
                            latest_handle = update.new_handle
                            if turn_done:
                                return latest_handle
                    turn_done = True

            try:
                session_handle = await asyncio.wait_for(wait_for_handle(), timeout=30)
                print("Received a session handle.")
            except (asyncio.TimeoutError, websockets.exceptions.ConnectionClosed, errors.APIError) as e:
                if isinstance(e, errors.APIError) and not isinstance(
                    e.__context__, websockets.exceptions.ConnectionClosed
                ):
                    print(f"Live API error: {e}")
                    return
                if turn_done and latest_handle:
                    session_handle = latest_handle
                    print("Using a handle received before the turn completed; it may not include the whole turn.")
                else:
                    print("No usable session handle before the timeout or connection close.")
    except (websockets.exceptions.WebSocketException, errors.APIError) as e:
        print(f"Initial connection failed: {e}")
        return

    if not session_handle:
        print("Did not receive a session handle. Cannot demonstrate resumption.")
        return

    print("\nSimulating disconnect and reconnecting with the saved handle...")

    try:
        async with client.aio.live.connect(
            model=MODEL,
            config=types.LiveConnectConfig(
                response_modalities=["audio"],
                session_resumption=types.SessionResumptionConfig(handle=session_handle),
            ),
        ) as session:
            print("Successfully resumed session.")
            await session.send_client_content(
                turns=types.Content(role="user", parts=[types.Part(text="I am back!")])
            )
            async def drain():
                nonlocal session_handle
                async for message in session.receive():
                    if message.session_resumption_update:
                        update = message.session_resumption_update
                        if update.resumable and update.new_handle:
                            session_handle = update.new_handle
                            print("Received an updated session handle.")
                    if message.server_content:
                        print(f"Received server content: {len(message.data or b'')} bytes of audio")

            try:
                await asyncio.wait_for(drain(), timeout=30)
                print("Resumed session finished.")
            except asyncio.TimeoutError:
                print("Could not confirm the response completed.")
    except (websockets.exceptions.WebSocketException, errors.APIError) as e:
        print(f"Failed to resume session: {e}")

if __name__ == "__main__":
    asyncio.run(resumable_session_example())
```

Transparent mode returns the index of the client message that corresponds with the context snapshot, so you know which client message to send again:

Adapted (not in the official docs): the config key `"session_resumption_config"` became `"session_resumption"`, the `LiveConnectConfig` field name in google-genai 3.6.1 (a dict config is validated as `LiveConnectConfig(**config)`, which forbids unknown keys).

```python
config = {
   "response_modalities": ["audio"],
   "session_resumption": {
    "transparent": True,
   }
}
```

### Update system instructions during a session

Gemini 2.5 Flash Live API Native Audio (`gemini-live-2.5-flash-native-audio`): send text content with the `system` role. Don't send client content with the `system` role to Gemini 3.8 Live; use the `send_context_update` example below.

This and the next snippet run inside the `async with client.aio.live.connect(...) as session:` block of an `async` function, as in the session example above.

Adapted (not in the official docs): the call is awaited and its keyword is `turns` instead of `content`; in google-genai 3.6.1 `send_client_content` is a coroutine (`async def`) whose content parameter is `turns`. Added the `types` import.

```python
from google.genai import types

await session.send_client_content(
      turns=types.Content(
          role="system", parts=[types.Part(text="new system instruction")]
      ),
      turn_complete=False
  )
```

Gemini 3.8 Live (`gemini-3.8-live`): send a `BidiGenerateContentContextUpdate` message (Gen AI SDK `send_context_update`; WebSockets `context_update` field; see Notes).

```python
from google.genai import types

# Replace the system instruction.
await session.send_context_update(
    system_instruction="Respond only in Spanish."
)

# Replace the tool list.
get_current_weather = types.FunctionDeclaration(
    name="get_current_weather",
    description="Get the current weather in a given location",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={"location": types.Schema(type=types.Type.STRING)},
    ),
)
await session.send_context_update(
    tools=[types.Tool(function_declarations=[get_current_weather])]
)

# Remove all tools.
await session.send_context_update(tools=[])
```

### Context window compression

```python
config = {
   "response_modalities": ["audio"],
   # Configures compression
   "context_window_compression" : {
    "trigger_tokens": 10000,
    "sliding_window": {"target_tokens" : 512}
   }
}
```

### Audio transcription

Add `input_audio_transcription` and `output_audio_transcription`; transcriptions arrive in `server_content`. `language_codes` accepts BCP-47 codes as hints (recommended, especially for short prompts).

Adapted (not in the official docs): `response_modalities` is `["audio"]`, not `["audio", "text"]` (Notes).

```python
config = {
    "response_modalities": ["audio"],
    "input_audio_transcription": {
        "language_codes": ["en-US"]
    },
    "output_audio_transcription": {},
}
```

## Options / Props

### Context window compression ranges

| Setting (API flag) | Minimum value | Maximum value |
|---|---|---|
| Maximum context length (`trigger_tokens`) | 5,000 | 128,000 |
| Target context size (`target_tokens`) | 0 | 128,000 |

## Notes

- Session lifetime (from the source): "Without context window compression, audio-only sessions are limited to 15 minutes, and audio-video sessions are limited to 2 minutes due to token limits." Context window compression can extend sessions to an unlimited amount of time. "The lifetime of a connection is limited to around 10 minutes due to WebSocket connection constraints"; a `GoAway` message arrives before the connection ends ("60 seconds before the session ends", per the extend section).
- Concurrent sessions: "For `gemini-live-2.5-flash-native-audio`, you can have up to 1,000 concurrent sessions per project by default." For `gemini-robotics-er-2-streaming-preview`, most projects can have up to 5 concurrent sessions. For `gemini-3.8-live`, concurrent session quotas apply to both Gemini Live API sessions and Live Avatar sessions; see the Quotas and System Limits page filtered for `gemini-3.8-live` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-8-live#concurrent-session-quotas).
- Session resumption: the source says both "You can resume a previous session within 24 hours." and "The resumption window is finite (typically around 10 minutes). If the client does not reconnect within this timeframe, the session state is discarded to free up server resources." It names no model or condition for either, so which applies is not settled; reconnect within about 10 minutes, and treat 24 hours as how long cached data is kept ("stores cached session data at rest for up to 24 hours").
- Context window: real-time streamed data uses 25 tokens per second (TPS) for audio and 258 TPS for video; all Gemini Live API models have a context window limit of 128k tokens.
- WebSockets (from the source): the connection uses a standard WebSocket handshake; "The endpoint is regional and uses OAuth 2.0 bearer tokens for authentication", typically passed in the WebSocket headers (`Authorization: Bearer [TOKEN]`). The source's example connects to `wss://{LOCATION}-aiplatform.googleapis.com/ws/google.cloud.aiplatform.v1.LlmBidiService/BidiGenerateContent` with the model `projects/{PROJECT_ID}/locations/{LOCATION}/publishers/google/models/{MODEL_ID}` and sends `{"setup": {"model": MODEL, "generation_config": config}}` first.
- Gemini 3.8 Live context update fields: `system_instruction` "Replaces the system instruction from the setup message for the rest of the session."; `tools` "Replaces the session's entire list of tools. Include every tool that the model should still be able to use. To remove all tools, send an empty list."
- `genai.Client(vertexai=True, ...)` as written in the source: google-genai 3.6.1 documents `vertexai` as "Legacy flag for `enterprise`" (`google/genai/client.py`), so both `vertexai=True` and `enterprise=True` select Agent Platform.
- Authentication: the source says "you must authenticate to Gemini Enterprise Agent Platform using an API key or application default credentials (ADC)", but shows only the ADC command and this `project` / `location` client. The Python samples here use ADC and do not configure an API key; with `project` and `location` set, google-genai 3.6.1 ignores `GOOGLE_API_KEY` from the environment (`_api_client.py`).
- Source inconsistency (not settled): this page says "You need to add the `input_audio_transcription` and `output_audio_transcription` objects and ensure `text` is included in `response_modalities`." and sets `["audio", "text"]`, while the Gemini Developer API says "The native audio models only support `AUDIO` response modality. If you need the model response as text, use the output audio transcription feature." (https://aistudio.google.com/docs/live-api/capabilities, Limitations). The session examples use `gemini-3.8-live` ("audio-to-audio" in the Gemini API docs index), so the example sends `["audio"]` with both transcription objects.
- Session extension is only available with the Google Gen AI SDK, not Agent Studio.
- Session resumption is disabled by default. Enable it with the `sessionResumption` field of `BidiGenerateContentSetup`; the server then sends periodic `SessionResumptionUpdate` messages.
- The model and most parameters are immutable once the setup message is processed; system instructions can be adjusted mid-session.
- Updating system instruction or tools invalidates the prompt cache and can increase latency of the next response. Fields not set keep their values; updates are processed in order.
- Source inconsistency: the source says "set the `context_update` field of the client message"; the API reference lists `"contextUpdate"`. `send_context_update` is the Python SDK method.
- A tools update that includes server-side tools: declare `google_search` in the setup message to use Grounding with Google Search after a tools update. Web Grounding for Enterprise, Agent Search and RAG Engine tools can only be declared in the setup message; a `context_update` including them returns `INVALID_ARGUMENT`. Function declarations can be added in any tools update.
- Concurrent session quotas are checked at session start and apply to both Standard pay-as-you-go and Provisioned Throughput.
- CMEK: session resumption data can be encrypted with a serving profile (supported in the `us` and `eu` multi-regions; `global` is not supported). Steps: enable the Cloud KMS API and Agent Platform API; create a Cloud KMS key in `us` or `eu`; grant the Gemini Enterprise Agent Platform service agent `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the key; create a serving profile with `scope` set to `GEMINI_LIVE` and `cmekConfig.encryptionSpec.kmsKeyName` set to your key. Details: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek
- The source also shows Console (Agent Studio > Stream realtime), a WebSocket Python handshake example (omitted: it uses IPython `!gcloud` syntax and does not import `json`, so it is not runnable as written) and a response-processing loop for transcriptions. The WebSocket details are in the Notes above.
- Corrected from the official docs: the resumption example called `await session.send_content(content=types.Content(...))` twice; google-genai 3.6.1 (`google/genai/live.py`) defines `send_client_content(*, turns=..., turn_complete=True)`, `send_realtime_input`, `send_tool_response` and `send_context_update` on `AsyncSession` but no `send_content`. (ADK's `LiveRequestQueue.send_content`, used in configure-gemini-capabilities.md, is a different class.)
- Corrected from the official docs: the transparent-mode config used `"session_resumption_config": {"transparent": True}`; the google-genai 3.6.1 `LiveConnectConfig` field is `session_resumption` (`SessionResumptionConfig` has `handle` and `transparent`).
- Corrected from the official docs: the system-instruction update was `session.send_client_content(content=types.Content(...), turn_complete=False)`, which is neither awaited nor uses the `turns` parameter, and `types` was not imported in it or in the session example it goes into.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/live-api/start-manage-session (retrieved 2026-11-21; concurrent sessions rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the first session example printed `Session established. Sending audio...`, but it sends no audio and leaves the `async with` block, which closes the connection, so it prints only `Session established.`
- Adapted from the official docs: the resumption example printed the handle itself (`Received session handle: {session_handle}`, `reconnecting with handle {session_handle}`, `Received updated session handle: {session_handle}`); a handle reconnects to the session state, so the examples print only that one was received.
- Adapted from the official docs: the source's goAway snippet is a single `async for response in session.receive():`, which in google-genai 3.6.1 stops at the first `IDLE`, or `turn_complete` with no status (`receive()` breaks when `_is_interaction_complete`), so a later `go_away` would not be read; the example repeats `receive()` in `while True` and ends when `_receive` raises `errors.APIError` on `ConnectionClosed`. `Turn complete` prints only after `receive()` ends normally, because `turn_complete` can arrive with `IN_PROGRESS`. Any other `errors.APIError`, such as a server error frame that carries a `code`, is re-raised; only the close has the `ConnectionClosed` as its `__context__`. With a websocket whose `recv` has no `decode` argument, a close is raised as `ConnectionClosed` itself, so the example catches that too. This relies on the google-genai 3.6.1 implementation and is not a documented API.
- Adapted from the official docs: the first session stopped receiving at `turn_complete`, which can come before the `session_resumption_update` with a handle. In google-genai 3.6.1, `AsyncSession.receive()` ends at `IDLE` (with no status, at `turn_complete`) and a closed connection raises `errors.APIError` (`_receive`), so the example tracks the latest handle (`resumable=True` with a `new_handle` sets it, `resumable=False` clears it), calls `receive()` again after the turn, and returns a newer handle as soon as one arrives. If 30 seconds pass (`asyncio.wait_for`) or the connection closes after the turn completed with no newer update, it uses the held handle and prints that it may not include the whole turn. If the turn did not complete or no handle is held, it does not reconnect; a close during `receive()` raises instead of ending the iteration, so it is not counted as a completed turn. Only a close has the `ConnectionClosed` as its `__context__`; any other `errors.APIError` is printed, with no reconnect. A frame with no top-level `code` raises `TypeError` in `raise_error`, which the example does not catch, so it does not reconnect either. This relies on the google-genai 3.6.1 implementation and is not a documented API. The resumed session prints a byte count instead of `message.server_content`, so model output does not reach stdout. The SDK type describes `new_handle` as "New handle that represents state that can be resumed" and `resumable` as "True if session can be resumed at this point", says resuming when it is false "will result in some data loss", and the official example uses the first resumable handle it receives. The docs do not state whether a handle sent before `turn_complete` includes that turn. The example also catches `errors.APIError` with the WebSocket errors.
- Adapted from the official docs: the resumed loop drops the source's `if message.server_content.turn_complete: break`, which stops even with `interaction_status` `IN_PROGRESS` ("More model output may follow."). In google-genai 3.6.1 `receive()` ends by itself at `IDLE` (with no status, at `turn_complete`). The 30-second total limit is an example value not in the official docs: a longer response is cut off and reported as unconfirmed.

## Related

- [live-api-reference.md](./live-api-reference.md)
- [send-audio-video-streams.md](./send-audio-video-streams.md)
- [configure-gemini-capabilities.md](./configure-gemini-capabilities.md)
