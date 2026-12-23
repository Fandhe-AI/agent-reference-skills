---
source: https://ai.google.dev/gemini-api/docs/live-api/thinking
---

# Thinking in the Live API

Thinking in the Live API adds background reasoning to real-time voice sessions on `gemini-live-1` and `gemini-4-live` (as well as legacy `gemini-3.8-live-extended-thinking`): the model plans and calls asynchronous tools in the background while speaking conversational updates. On `gemini-live-1` and `gemini-4-live` a single endpoint covers both modes, selected with `thinking_level`.

## Signature / Usage

Configure thinking and a non-blocking function (Python):

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model = "gemini-live-1"

# Define non-blocking function declaration
search_flights = types.FunctionDeclaration(
    name="search_flights",
    description="Searches for available flights to a destination.",
    behavior="NON_BLOCKING",
    parameters={
        "type": "OBJECT",
        "properties": {
            "destination": {"type": "STRING"}
        },
        "required": ["destination"]
    }
)

config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    thinking_config=types.ThinkingConfig(
        thinking_level="LOW"
    ),
    tools=[types.Tool(function_declarations=[search_flights])]
)

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session connected with Thinking")

        async for message in session.receive():
            # Handle audio output parts
            if message.server_content and message.server_content.model_turn:
                for part in message.server_content.model_turn.parts:
                    if part.inline_data:
                        # Process 24kHz audio chunk
                        pass

            # Handle asynchronous tool call
            if message.tool_call:
                for call in message.tool_call.function_calls:
                    print(f"Executing tool: {call.name}")
                    # Simulate function execution
                    response = types.FunctionResponse(
                        id=call.id,
                        name=call.name,
                        response={"result": "Flight DL 145 ($145)"}
                    )
                    await session.send_tool_response(
                        function_responses=[response]
                    )

            # Track full multi-step turn completion via interaction_status
            # (turn_complete fires on each spoken Talker utterance).
            if message.server_content and message.server_content.interaction_status:
                status = str(message.server_content.interaction_status)
                if status.endswith("IDLE"):
                    print("Session is idle and ready for user input.")
                elif status.endswith("IN_PROGRESS"):
                    print("Spoken segment ended; background reasoning continues.")

if __name__ == "__main__":
    asyncio.run(main())
```

JavaScript (non-blocking declaration, thinking config, and status tracking):

```javascript
const searchFlights = {
  name: 'search_flights',
  description: 'Searches for available flights.',
  behavior: 'NON_BLOCKING',
  parameters: {
    type: 'OBJECT',
    properties: {
      destination: { type: 'STRING' },
    },
    required: ['destination'],
  },
};
```

```javascript
const config = {
  responseModalities: [Modality.AUDIO],
  thinkingConfig: {
    thinkingLevel: 'low',
  },
  tools: [{ functionDeclarations: [searchFlights] }],
};
```

```javascript
const status = message.serverContent?.interactionStatus;
if (status === 'IDLE') {
  // Full multi-step turn is complete and idle
  setUiState('listening');
} else if (status === 'IN_PROGRESS') {
  // Intermediate spoken filler ended; background reasoning continues
  setUiState('thinking');
}
```

Setup message with thinking (WebSocket):

```json
{
  "setup": {
    "model": "models/gemini-live-1",
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {
          "prebuiltVoiceConfig": {
            "voiceName": "Puck"
          }
        }
      },
      "thinkingConfig": {
        "thinkingLevel": "LOW"
      }
    },
    "tools": [{
      "functionDeclarations": [{
        "name": "searchFlights",
        "description": "Searches for flights between cities.",
        "behavior": "NON_BLOCKING",
        "parameters": {
          "type": "OBJECT",
          "properties": {
            "destination": { "type": "STRING" }
          },
          "required": ["destination"]
        }
      }]
    }]
  }
}
```

Minimal setup for `gemini-live-1` (omit `thinking_level`, or set `MINIMAL`, for the fast default mode):

```json
{
  "setup": {
    "model": "models/gemini-live-1"
  }
}
```

## Options / Props

Differences between the two `gemini-live-1` modes:

| Feature | Fast default mode (`MINIMAL` or omitted) | Deeper thinking mode (`LOW`, `MEDIUM`, `HIGH`) |
| --- | --- | --- |
| Primary use cases | Low-latency voice agents, direct commands, fast tools | Multi-step problem solving, complex planning, multi-tool workflows |
| Model endpoint | `gemini-live-1` | `gemini-live-1` |
| Reasoning configuration | Omit `thinking_level` or set `MINIMAL` | Set `thinking_level` to `LOW`, `MEDIUM`, or `HIGH` (`thinking_budget` and `XHIGH` are rejected on `gemini-live-1`; `include_thoughts` is accepted and ignored on `gemini-live-1`, and supported on `gemini-4-live`) |
| Turn boundaries | `turnComplete: true` closes the turn and returns to idle | `BidiGenerateContent` (`gemini-live-1` and `gemini-4-live`): `turn_complete: true` fires on each spoken utterance; track `server_content.interaction_status` (`IN_PROGRESS` vs. `IDLE`). Live Interactions: track `interaction.status_update` (`"in_progress"` vs. `"idle"`) |
| Conversational fillers | Model responds directly without background thinking delays | Model streams intermediate conversational updates while processing |
| Tool execution | Supports synchronous (`BLOCKING`) and asynchronous (`NON_BLOCKING`) tools, plus function response scheduling | Requires asynchronous (`NON_BLOCKING`) tool declarations; `BLOCKING` calls and function response scheduling are not supported |

## Notes

- In Thinking sessions on `BidiGenerateContent`, wait for `interaction_status` `IDLE` before treating the multi-step turn as complete; `turn_complete` alone only ends one spoken utterance.
- With `LOW`, `MEDIUM`, or `HIGH`, set `"behavior": "NON_BLOCKING"` on all function declarations. Synchronous `BLOCKING` tools and function response scheduling (`SILENT`, `WHEN_IDLE`, `INTERRUPT`) return an error.
- Deeper thinking response flow: spoken filler (`turnComplete: true`, `interactionStatus: "IN_PROGRESS"`), asynchronous tool call (turn still active), client tool response, final response (`turnComplete: true`, `interactionStatus: "IDLE"`).
- `gemini-live-duplex-1` (Live Interactions API only) takes `generation_config.thinking_level` `"low"`, `"medium"` (default), or `"high"`; `"minimal"` is rejected (see [Full-duplex guide](./duplex.md)).
- Upgrading from `gemini-4-live`, `gemini-3.8-live`, or `gemini-3.1-flash-live-preview`: change the model string to `gemini-live-1` and omit `thinking_level` (or set `MINIMAL`) to keep the same fast turn lifecycle. `gemini-live-1` does not support `BidiGenerateContent` history seeding or File API URIs.
- Migrating from `gemini-3.8-live-extended-thinking`: track `interaction_status`, declare non-blocking functions, and set `thinking_level`.
- Use the fast default mode for conversational assistants, fast tool execution, and simple client logic; use deeper thinking for multi-step diagnostics, coordinated data retrieval, STEM and code tutoring, and masking tool latency.
- Availability: Live API is v1beta only (per this skill's api-versions page). Distinct from thinking in the generateContent / Interactions API (see interactions-core/thinking).
- Source: https://aistudio.google.com/docs/live-api/thinking (fetched 2026-12-23).
- Source for the history seeding and File API limits: https://aistudio.google.com/docs/models/gemini-live-1 (fetched 2026-12-23).

## Related

- [Live API capabilities guide](./capabilities.md)
- [Tool use with Live API](./tool-use.md)
- [Session management with Live API](./session-management.md)
