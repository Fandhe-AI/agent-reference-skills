---
source: https://ai.google.dev/gemini-api/docs/live-api/get-started-websocket
---

# Get started with Live API (WebSockets)

Integrate directly with the Live API using raw WebSockets, managing the connection and exchanging JSON messages (`BidiGenerateContentClientMessage` / `BidiGenerateContentServerMessage`).

## Signature / Usage

Endpoint formats:

```text
wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=YOUR_API_KEY

wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContentConstrained?access_token={short-lived-token}
```

Connect and send the setup message first (JavaScript):

```javascript
const API_KEY = process.env.GEMINI_API_KEY;
const MODEL_NAME = 'gemini-live-1';
const WS_URL = `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=${API_KEY}`;

const websocket = new WebSocket(WS_URL);

websocket.onopen = () => {
  console.log('WebSocket Connected');

  // 1. Send the initial configuration
  const setupMessage = {
    setup: {
      model: `models/${MODEL_NAME}`,
      generationConfig: {
        responseModalities: ['AUDIO'],
      },
      outputAudioTranscription: {},
      systemInstruction: {
        parts: [{ text: 'You are a helpful assistant.' }],
      },
    },
  };
  websocket.send(JSON.stringify(setupMessage));
  console.log('Configuration sent');
};

websocket.onmessage = async (event) => {
  const raw = typeof event.data === 'string' ? event.data : await event.data.text();
  const response = JSON.parse(raw);

  if (response.setupComplete) {
    // 2. Send input promptly after setup completes
    websocket.send(JSON.stringify({
      realtimeInput: { text: 'Hello! Introduce yourself in one sentence.' },
    }));
    return;
  }

  if (response.goAway) {
    console.warn('Server GoAway:', response.goAway);
    websocket.close(1000, 'Reconnecting');
    return;
  }

  const serverContent = response.serverContent;
  if (serverContent?.outputTranscription?.text) {
    console.log('Gemini:', serverContent.outputTranscription.text);
  }
  if (serverContent?.turnComplete) {
    // 3. Close cleanly when done
    websocket.close(1000, 'Done');
  }
};

websocket.onerror = (error) => {
  console.error('WebSocket Error:', error.message ?? error);
};

websocket.onclose = (event) => {
  console.log(`WebSocket Closed (code=${event.code}, reason=${event.reason})`);
};
```

Python:

```python
import asyncio
import json
import os
import websockets

API_KEY = os.environ["GEMINI_API_KEY"]
MODEL_NAME = "gemini-live-1"
WS_URL = f"wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key={API_KEY}"

async def connect_and_configure():
    async with websockets.connect(WS_URL) as websocket:
        print("WebSocket Connected")

        # 1. Send the initial configuration
        setup_message = {
            "setup": {
                "model": f"models/{MODEL_NAME}",
                "generationConfig": {
                    "responseModalities": ["AUDIO"]
                },
                "outputAudioTranscription": {},
                "systemInstruction": {
                    "parts": [{"text": "You are a helpful assistant."}]
                }
            }
        }
        await websocket.send(json.dumps(setup_message))
        print("Configuration sent")

        # 2. Wait for setupComplete before sending input
        setup_response = json.loads(await websocket.recv())
        print("Setup response:", setup_response)

        # 3. Send a message so the session does not sit idle
        await websocket.send(json.dumps({
            "realtimeInput": {"text": "Hello! Introduce yourself in one sentence."}
        }))

        # 4. Read responses until the turn completes, then exit cleanly (WS 1000)
        async for raw_message in websocket:
            response = json.loads(raw_message)
            if "goAway" in response:
                print("Server GoAway:", response["goAway"])
                break
            server_content = response.get("serverContent", {})
            transcript = server_content.get("outputTranscription", {}).get("text")
            if transcript:
                print("Gemini:", transcript)
            if server_content.get("turnComplete"):
                break

async def main():
    await connect_and_configure()

if __name__ == "__main__":
    asyncio.run(main())
```

Sending text, audio and video (JavaScript):

```javascript
function sendTextMessage(text) {
  if (websocket.readyState === WebSocket.OPEN) {
    const textMessage = {
      realtimeInput: {
        text: text
      }
    };
    websocket.send(JSON.stringify(textMessage));
    console.log('Text message sent:', text);
  } else {
    console.warn('WebSocket not open.');
  }
}

// Example usage:
sendTextMessage("Hello, how are you?");
```

```javascript
// Assuming 'chunk' is a Buffer of raw PCM audio
function sendAudioChunk(chunk) {
  if (websocket.readyState === WebSocket.OPEN) {
    const audioMessage = {
      realtimeInput: {
        audio: {
          data: chunk.toString('base64'),
          mimeType: 'audio/pcm;rate=16000'
        }
      }
    };
    websocket.send(JSON.stringify(audioMessage));
    // console.log('Sent audio chunk');
  }
}
// Example usage: sendAudioChunk(audioBuffer);
```

```javascript
// Assuming 'frame' is a Buffer of JPEG-encoded image data
function sendVideoFrame(frame, mimeType = 'image/jpeg') {
  if (websocket.readyState === WebSocket.OPEN) {
    const videoMessage = {
      realtimeInput: {
        video: {
          data: frame.toString('base64'),
          mimeType: mimeType
        }
      }
    };
    websocket.send(JSON.stringify(videoMessage));
    // console.log('Sent video frame');
  }
}
// Example usage: sendVideoFrame(jpegBuffer);
```

Handling a tool call and replying (JavaScript):

```javascript
function handleToolCall(toolCall) {
  const functionResponses = [];
  for (const fc of toolCall.functionCalls) {
    // 1. Execute the function locally
    let result;
    try {
      result = myToolFunction(fc.args || {});
    } catch (e) {
      console.error(`Error executing tool ${fc.name}:`, e);
      result = { error: e.message };
    }

    // 2. Prepare the response
    functionResponses.push({
      name: fc.name,
      id: fc.id,
      response: { result }
    });
  }

  // 3. Send the tool response back to the session
  if (websocket.readyState === WebSocket.OPEN) {
    const toolResponseMessage = {
      toolResponse: {
        functionResponses: functionResponses
      }
    };
    websocket.send(JSON.stringify(toolResponseMessage));
    console.log('Sent tool response');
  } else {
    console.warn('WebSocket not open to send tool response.');
  }
}
```

## Options / Props

| Message | Description |
|---------|-------------|
| `BidiGenerateContentSetup` | First message sent over the WebSocket; contains the `config` (`setup` key) |
| `BidiGenerateContentRealtimeInput` | `realtimeInput` with `text`, `audio`, or `video` (Blob with `data` base64 and `mimeType`) |
| `BidiGenerateContentServerMessage` | Server messages: `setupComplete`, `goAway`, `serverContent` (`modelTurn.parts[].inlineData`, `inputTranscription`, `outputTranscription`) and `toolCall` |
| `BidiGenerateContentToolResponse` | `toolResponse.functionResponses[]` with `name`, `id`, `response` |

## Notes

- Authentication: API key as the `key` query parameter. With ephemeral tokens, connect to the `v1beta` endpoint `BidiGenerateContentConstrained` and pass the token as the `access_token` query parameter.
- The `?key=` examples embed a standard API key; for browser (client-to-server) apps in production, the overview recommends minting an ephemeral token on your backend and connecting to `BidiGenerateContentConstrained?access_token=...` instead.
- Audio is raw 16-bit PCM, 16kHz, little-endian; the `mimeType` (`audio/pcm;rate=16000`) is crucial. Video frames are individual images (e.g., JPEG or PNG).
- You are responsible for maintaining the WebSocket connection.
- Inactivity timeout: after 120 seconds without post-setup client messages (or active model output) the server closes the connection with code `1008` (HTTP `409 ABORTED`) and no `GoAway`. WebSocket Ping/Pong does not reset the timer. Send input promptly after `setupComplete` and close the socket cleanly (`1000`) when done.
- This guide covers `BidiGenerateContent`. `gemini-live-1` also works on the Live Interactions API; use that API for WebRTC or `gemini-live-duplex-1`.
- The connect examples read the key from `GEMINI_API_KEY` and use `gemini-live-1`; wait for `setupComplete` before sending input.
- Availability: Live API is v1beta only. Distinct from the OpenAI Realtime API (see the openai-realtime-audio skill).
- Source: https://aistudio.google.com/docs/live-api/get-started-websocket (fetched 2026-12-23).

## Related

- [Get started with Live API (GenAI SDK)](./get-started-sdk.md)
- [Ephemeral tokens](./ephemeral-tokens.md)
- [Session management with Live API](./session-management.md)
- [Live Interactions API](./live-interactions.md)
- [Live API overview](./overview.md)
