---
source: https://ai.google.dev/gemini-api/docs/live-api/tools
---

# Tool use with Live API

Define function declarations and Google Search in the Live API session configuration, handle tool calls manually, and optionally run functions asynchronously.

## Signature / Usage

Function calling (Python):

```python
import asyncio
import wave
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})

model = "gemini-live-1"

# Simple function definitions
turn_on_the_lights = {"name": "turn_on_the_lights"}
turn_off_the_lights = {"name": "turn_off_the_lights"}

tools = [{"function_declarations": [turn_on_the_lights, turn_off_the_lights]}]
config = {"response_modalities": ["AUDIO"], "tools": tools}

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        prompt = "Turn on the lights please"
        await session.send_client_content(turns={"parts": [{"text": prompt}]})

        wf = wave.open("audio.wav", "wb")
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(24000) # Output is 24kHz

        async for response in session.receive():
            if response.data is not None:
                wf.writeframes(response.data)
            elif response.tool_call:
                print("The tool was called")
                function_responses = []
                for fc in response.tool_call.function_calls:
                    function_response = types.FunctionResponse(
                        id=fc.id,
                        name=fc.name,
                        response={ "result": "ok" } # simple, hard-coded function response
                    )
                    function_responses.append(function_response)

                await session.send_tool_response(function_responses=function_responses)

        wf.close()

if __name__ == "__main__":
    asyncio.run(main())
```

JavaScript (declarations):

```javascript
// Simple function definitions
const turn_on_the_lights = { name: "turn_on_the_lights" } // , description: '...', parameters: { ... }
const turn_off_the_lights = { name: "turn_off_the_lights" }

const tools = [{ functionDeclarations: [turn_on_the_lights, turn_off_the_lights] }]

const config = {
  responseModalities: [Modality.AUDIO],
  tools: tools
}
```

JavaScript (answer the tool call; `turns` holds the messages received so far):

```javascript
for (const turn of turns) {
  if (turn.toolCall) {
    console.debug('A tool was called');
    const functionResponses = [];
    for (const fc of turn.toolCall.functionCalls) {
      functionResponses.push({
        id: fc.id,
        name: fc.name,
        response: { result: "ok" } // simple, hard-coded function response
      });
    }

    console.debug('Sending tool response...\n');
    session.sendToolResponse({ functionResponses: functionResponses });
  }
}
```

Asynchronous function calling: set `behavior` per declaration.

```python
# Non-blocking function definition (default on gemini-live-1, gemini-4-live, and gemini-3.8-live)
turn_on_the_lights = {"name": "turn_on_the_lights", "behavior": "NON_BLOCKING"}

# Blocking function definition (pauses interaction until tool response;
# supported in default/MINIMAL mode on gemini-live-1 and gemini-4-live, and on gemini-3.8-live)
turn_off_the_lights = {"name": "turn_off_the_lights", "behavior": "BLOCKING"}
```

```javascript
import { GoogleGenAI, Modality, Behavior } from '@google/genai';

// Non-blocking function definition (default on gemini-live-1, gemini-4-live, and gemini-3.8-live)
const turn_on_the_lights = { name: "turn_on_the_lights", behavior: Behavior.NON_BLOCKING };

// Blocking function definition (pauses interaction until tool response;
// supported in default/MINIMAL mode on gemini-live-1 and gemini-4-live, and on gemini-3.8-live)
const turn_off_the_lights = { name: "turn_off_the_lights", behavior: Behavior.BLOCKING };

const tools = [{ functionDeclarations: [turn_on_the_lights, turn_off_the_lights] }];
```

Then set `scheduling` on the response to a non-blocking function:

```python
# for a non-blocking function definition, apply scheduling in the function response:
function_response = types.FunctionResponse(
    id=fc.id,
    name=fc.name,
    response={"result": "ok"},
    scheduling="INTERRUPT",  # Can also be WHEN_IDLE or SILENT
)
```

```javascript
import { GoogleGenAI, Modality, Behavior, FunctionResponseScheduling } from '@google/genai';

// for a non-blocking function definition, apply scheduling in the function response:
const functionResponse = {
  id: fc.id,
  name: fc.name,
  response: {
    result: "ok",
  },
  scheduling: FunctionResponseScheduling.INTERRUPT, // Can also be WHEN_IDLE or SILENT
};
```

Grounding with Google Search:

```python
tools = [{'google_search': {}}]
config = {"response_modalities": ["AUDIO"], "tools": tools}
```

```javascript
const tools = [{ googleSearch: {} }]
const config = {
  responseModalities: [Modality.AUDIO],
  tools: tools
}
```

Combining multiple tools:

```python
tools = [
    {"google_search": {}},
    {"function_declarations": [turn_on_the_lights, turn_off_the_lights]},
]

config = {"response_modalities": ["AUDIO"], "tools": tools}
```

```javascript
const tools = [
  { googleSearch: {} },
  { functionDeclarations: [turn_on_the_lights, turn_off_the_lights] }
]

const config = {
  responseModalities: [Modality.AUDIO],
  tools: tools
}
```

## Options / Props

Supported tools by model (the source table, transposed):

| Model | Search | Function calling |
| --- | --- | --- |
| Gemini Live 1 | Supported | Synchronous and asynchronous in default/`MINIMAL` mode on both Live Interactions API and `BidiGenerateContent`; asynchronous only in `LOW`/`MEDIUM`/`HIGH` mode |
| Gemini Live Duplex 1 | Supported (Live Interactions API) | Asynchronous, on Live Interactions API only |
| Gemini 4 Live | Supported | Synchronous and asynchronous in default/`MINIMAL` mode; asynchronous only in `LOW`/`MEDIUM`/`HIGH` mode |
| Gemini 3.8 Live | Supported | Synchronous and asynchronous |
| Gemini 3.8 Live Extended Thinking | Supported | Asynchronous only |
| Gemini 3.1 Flash Live Preview | Supported | Synchronous only |
| Gemini 2.5 Flash Live Preview | Supported | Synchronous and asynchronous |

Google Maps, code execution, and URL context are not supported on any of these models.

Scheduling values for a `NON_BLOCKING` function response:

| Value | Behavior |
|-------|----------|
| `INTERRUPT` | Interrupt what it's doing and tell you about the response right away |
| `WHEN_IDLE` | Wait until it's finished with what it's currently doing |
| `SILENT` | Do nothing and use that knowledge later on in the discussion |

## Notes

- Unlike the `generateContent` API, the Live API doesn't support automatic tool response handling; you must handle tool responses manually in client code (`session.send_tool_response` / `sendToolResponse`).
- On `gemini-live-1`, `gemini-4-live`, and `gemini-3.8-live`, functions run asynchronously (`NON_BLOCKING`) by default. Set `behavior` to `BLOCKING` explicitly to pause interactions until results return (default/`MINIMAL` thinking mode only on `gemini-live-1` and `gemini-4-live`).
- With `thinking_level` `LOW`, `MEDIUM`, or `HIGH` on `gemini-live-1` or `gemini-4-live`, only `NON_BLOCKING` declarations are allowed and function response scheduling is not supported. `gemini-live-duplex-1` and `gemini-3.8-live-extended-thinking` also require asynchronous calling.
- `gemini-3.1-flash-live-preview` does not support asynchronous calling; it always pauses until you send the tool response.
- On `gemini-live-1` over `BidiGenerateContent`, `tool_call_cancellation` is only emitted on interruption for functions explicitly declared `BLOCKING` in default/`MINIMAL` mode.
- On `gemini-live-duplex-1`, keep client tool calls short: tools that take longer than about 20 seconds can cause filler speech or made-up answers.
- The Live Interactions API uses `function_call` and `function_result` JSON events instead of the messages shown here (see [Live Interactions API](./live-interactions.md)).
- `scheduling` is a top-level `FunctionResponse` field, next to `id` / `name` / `response`. The capabilities page spells one value `INTERRUPTED`; this guide uses `INTERRUPT`.
- When Google Search is used, grounding metadata is returned in `server_content.grounding_metadata` (`serverContent.groundingMetadata`).
- From a single prompt, the model can generate multiple function calls and the code necessary to chain their outputs; this code executes in a sandbox, generating subsequent `BidiGenerateContentToolCall` messages.
- Availability: Live API is v1beta only. Tool concepts here relate to the anthropic-api-tools-mcp and openai-agents skills (built-in tools / MCP), which are different APIs.
- Source: https://aistudio.google.com/docs/live-api/tools (fetched 2026-12-23).

## Related

- [Live API capabilities guide](./capabilities.md)
- [Get started with Live API (GenAI SDK)](./get-started-sdk.md)
- [Session management with Live API](./session-management.md)
