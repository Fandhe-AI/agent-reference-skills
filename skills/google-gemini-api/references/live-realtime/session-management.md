---
source: https://ai.google.dev/gemini-api/docs/live-api/session-management
---

# Session management with Live API

Strategies for session time limits and early termination on `BidiGenerateContent`: context window compression, session resumption, GoAway messages, generation-complete signals, the client inactivity timeout, and mid-session updates. Live Interactions API sessions use `interaction.requires_reconnection` instead (see [Live Interactions API](./live-interactions.md)).

## Signature / Usage

Context window compression:

```python
from google.genai import types

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    context_window_compression=(
        # Configures compression with default parameters.
        types.ContextWindowCompressionConfig(
            sliding_window=types.SlidingWindow(),
        )
    ),
)
```

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  contextWindowCompression: { slidingWindow: {} }
};
```

Session resumption (Python):

Adapted (not in the official docs): `previous_session_handle = None` is added; the source reads the variable without defining it.

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model = "gemini-live-1"
previous_session_handle = None  # or a handle saved from a previous session

async def main():
    print(f"Connecting to the service with handle {previous_session_handle}...")
    async with client.aio.live.connect(
        model=model,
        config=types.LiveConnectConfig(
            response_modalities=["AUDIO"],
            session_resumption=types.SessionResumptionConfig(
                # The handle of the session to resume is passed here,
                # or else None to start a new session.
                handle=previous_session_handle
            ),
        ),
    ) as session:
        while True:
            await session.send_client_content(
                turns=types.Content(
                    role="user", parts=[types.Part(text="Hello world!")]
                )
            )
            async for message in session.receive():
                # Periodically, the server will send update messages that may
                # contain a handle for the current state of the session.
                if message.session_resumption_update:
                    update = message.session_resumption_update
                    if update.resumable and update.new_handle:
                        # The handle should be retained and linked to the session.
                        return update.new_handle

                # For the purposes of this example, placeholder input is continually fed
                # to the model. In non-sample code, the model inputs would come from
                # the user.
                if message.server_content and message.server_content.turn_complete:
                    break

if __name__ == "__main__":
    asyncio.run(main())
```

JavaScript (connect with the handle, then read updates from the received messages):

```javascript
const session = await ai.live.connect({
  model: model,
  callbacks: {
    onopen: function () {
      console.debug('Opened');
    },
    onmessage: function (message) {
      responseQueue.push(message);
    },
    onerror: function (e) {
      console.debug('Error:', e.message);
    },
    onclose: function (e) {
      console.debug('Close:', e.reason);
    },
  },
  config: {
    responseModalities: [Modality.AUDIO],
    sessionResumption: { handle: previousSessionHandle }
    // The handle of the session to resume is passed here, or else null to start a new session.
  }
});
```

```javascript
for (const turn of turns) {
  if (turn.sessionResumptionUpdate) {
    if (turn.sessionResumptionUpdate.resumable && turn.sessionResumptionUpdate.newHandle) {
      let newHandle = turn.sessionResumptionUpdate.newHandle
      // ...Store newHandle and start new session with this handle here
    }
  }
}
```

GoAway message (Python):

```python
while True:
    async for response in session.receive():
        if response.go_away is not None:
            # The connection will soon be terminated; reconnect before time_left expires
            print(response.go_away.time_left)
```

Generation-complete message (Python):

Adapted (not in the official docs): the handler adds a `server_content` presence check and a `pass`.

```python
async for response in session.receive():
    if response.server_content and response.server_content.generation_complete is True:
        # The generation is complete
        pass
```

GoAway message (JavaScript; `handleTurn` collects messages until `turnComplete`):

```javascript
const turns = await handleTurn();

for (const turn of turns) {
  if (turn.goAway) {
    console.debug('Time left: %s\n', turn.goAway.timeLeft);
  }
}
```

Generation-complete message (JavaScript):

```javascript
const turns = await handleTurn();

for (const turn of turns) {
  if (turn.serverContent && turn.serverContent.generationComplete) {
    // The generation is complete
  }
}
```

Mid-session instruction and tool updates (`gemini-live-1` and `gemini-4-live`):

```python
# Update system instructions
await session.send_context_update(
    system_instruction="You are a concise VIP concierge."
)

# Replace active tools (pass tools=[] to clear all tools)
await session.send_context_update(tools=[booking_tools])
```

```javascript
// Update system instructions
session.sendContextUpdate({
  systemInstruction: 'You are a concise VIP concierge.',
});

// Replace active tools (pass { tools: [] } to clear all tools)
session.sendContextUpdate({
  tools: { tools: [bookingTools] },
});
```

```json
{
  "contextUpdate": {
    "systemInstruction": {
      "parts": [
        {
          "text": "You are a concise VIP concierge."
        }
      ]
    },
    "tools": {
      "tools": [
        {
          "functionDeclarations": [
            {
              "name": "confirm_booking",
              "description": "Confirms the customer reservation time."
            }
          ]
        }
      ]
    }
  }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `contextWindowCompression` / `context_window_compression` | ContextWindowCompressionConfig | Setup field enabling compression; configure a `slidingWindow` and the number of tokens (`triggerTokens`) that triggers compression |
| `sessionResumption` / `session_resumption` | SessionResumptionConfig | Setup field; server then sends `SessionResumptionUpdate` messages; pass the last resumption token as `SessionResumptionConfig.handle` on the next connection |
| `GoAway` (`timeLeft`) | message | Sent before a planned disconnect (maximum duration or maintenance); `timeLeft` is the remaining time |
| `generationComplete` | bool | Signals that the model finished generating the response |
| `contextUpdate` (`send_context_update` / `sendContextUpdate`) | message | Overrides `system_instruction` or replaces `tools` in an open session; only the fields provided are updated, and an empty `tools` list clears all tools |

## Notes

- The source references `previous_session_handle` without defining it; the example initializes it to `None` (start a new session) so the snippet runs.
- Added a `pass` placeholder to the Python generation-complete handler so the snippet parses (the source leaves the block body as a comment).
- Added a `server_content` presence check to the Python generation-complete handler; messages such as tool calls, GoAway, and session-resumption updates carry no `server_content`.
- Without compression, general audio-only sessions are limited to 15 minutes and audio-video sessions to 2 minutes; exceeding these terminates the session. Context window compression extends sessions to an unlimited amount of time.
- A single WebSocket connection lasts around 60 minutes on `gemini-live-1` and `gemini-4-live` (`GoAway` around 57 minutes), and around 10 minutes on earlier conversational Live models; when it terminates, the session terminates too. Session resumption keeps one session active over multiple connections.
- Resumption handles are valid for 2 hours after the last session's termination on `gemini-4-live` and earlier models. On `gemini-live-1`, in-memory session state lasts up to 24 hours from creation while active but is evicted after 1 hour with no connected client and does not survive host task restarts, so a disconnected session cannot be resumed past 1 hour. `session_resumption.transparent = true` is rejected on `gemini-live-1`.
- `gemini-4-live-translate` streams for up to 60 minutes with transparent connection refreshes and needs neither `sessionResumption` nor `contextWindowCompression`; `GoAway` arrives with `timeLeft` of typically ~50 seconds.
- Client inactivity timeout: 120 seconds without post-setup client messages (or active model output following client input) closes the WebSocket with code `1008` (`"Session closed due to client inactivity."`, `409 ABORTED`) and no `GoAway`. Ping/Pong frames do not reset the timer, and `audioStreamEnd: true` does not keep the session alive. Do not pre-warm idle connections; when pausing, close the session and reconnect, or stream 16kHz PCM silence (billed at standard audio input rates). In server-proxy setups, close the upstream session as soon as the downstream client disconnects.
- On `gemini-live-1` with `thinking_level` `low`, `medium`, or `high`, declare at least one custom function at setup if you plan to add or swap custom tools mid-session; sessions started with none ignore functions added later (`minimal` or omitted thinking has no such limit).
- `system_instruction` and `tools` are part of the model preamble, so update them only when needed. To append background context without triggering a turn, call `send_client_content` with `turn_complete=False`.
- Availability: Live API is v1beta only.
- Source: https://aistudio.google.com/docs/live-api/session-management (fetched 2026-12-23).

## Related

- [Live API capabilities guide](./capabilities.md)
- [Ephemeral tokens](./ephemeral-tokens.md)
- [Live API best practices](./best-practices.md)
