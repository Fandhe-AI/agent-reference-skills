---
source: https://ai.google.dev/gemini-api/docs/live-api/get-started-websocket
---

# Live API WebSocket Audio Session

Connect to the Live API over a raw WebSocket, send the setup message, and read server responses. `send_audio_chunk` shows how to stream 16 kHz PCM audio; the script does not call it (see Notes).

Adapted (not in the official docs): the connect, send-audio and receive snippets are merged into one script; `receive_loop` replaces the quickstart read loop, `inputAudioTranscription` is added, and the `setupComplete` wait, the initial text message and the tool-call branch are omitted (see Notes).

```python
import asyncio
import base64
import websockets
import json
import os

API_KEY = os.environ["GEMINI_API_KEY"]
MODEL_NAME = "gemini-live-1"
WS_URL = f"wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key={API_KEY}"

async def send_audio_chunk(websocket, chunk_bytes):
    encoded_data = base64.b64encode(chunk_bytes).decode('utf-8')
    audio_message = {
        "realtimeInput": {
            "audio": {
                "data": encoded_data,
                "mimeType": "audio/pcm;rate=16000"
            }
        }
    }
    await websocket.send(json.dumps(audio_message))
    # print("Sent audio chunk") # Avoid excessive logging

# Assuming 'chunk' is your raw PCM audio bytes
# await send_audio_chunk(websocket, chunk)

async def receive_loop(websocket):
    async for message in websocket:
        response = json.loads(message)
        print("Received:", response)

        if "serverContent" in response:
            server_content = response["serverContent"]
            # Receiving Audio
            if "modelTurn" in server_content and "parts" in server_content["modelTurn"]:
                for part in server_content["modelTurn"]["parts"]:
                    if "inlineData" in part:
                        audio_data_b64 = part["inlineData"]["data"]
                        # Process or play the base64 encoded audio data
                        # audio_data = base64.b64decode(audio_data_b64)
                        print(f"Received audio data (base64 len: {len(audio_data_b64)})")

            # Receiving Text Transcriptions
            if "inputTranscription" in server_content:
                print(f"User: {server_content['inputTranscription']['text']}")
            if "outputTranscription" in server_content:
                print(f"Gemini: {server_content['outputTranscription']['text']}")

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
                "inputAudioTranscription": {},
                "outputAudioTranscription": {},
                "systemInstruction": {
                    "parts": [{"text": "You are a helpful assistant."}]
                }
            }
        }
        await websocket.send(json.dumps(setup_message))
        print("Configuration sent")

        # 2. Read responses (send audio with send_audio_chunk from another task)
        await receive_loop(websocket)

async def main():
    await connect_and_configure()

if __name__ == "__main__":
    asyncio.run(main())
```

## Notes

- SDK 2.x to 3.x: this sample uses a raw WebSocket and names `v1beta` explicitly in `WS_URL`, so the SDK 3.x change of the default API version to `v1` does not affect it. If you switch to the GenAI SDK Live client, set `api_version` to `v1beta` (the Live API is `v1beta` only per https://aistudio.google.com/api-reference/api-versions, fetched 2026-12-23).
- Live API is v1beta only. The first message must be `BidiGenerateContentSetup` (`setup`); audio is raw 16-bit PCM, 16 kHz, little-endian with `mimeType: "audio/pcm;rate=16000"`.
- The official connect snippet waits for `setupComplete`, sends a text message and exits on `turnComplete` or `goAway`; this sample omits those steps and wires `receive_loop` into the connection instead.
- As written, the script sends no input after setup. The server closes a session with code `1008` after 120 seconds without client messages or active model output, so send input (for example with `send_audio_chunk`) promptly once `setupComplete` arrives.
- The official receive snippet passes `toolCall` to a `handle_tool_call` helper defined in the page's Handle tool calls section; this sample omits that branch.
- The official connect snippet sets only `outputAudioTranscription`; the sample also sets `inputAudioTranscription` so that the `inputTranscription` branch of `receive_loop` receives data.
- With ephemeral tokens, connect to the `BidiGenerateContentConstrained` endpoint with an `access_token` query parameter instead of `key`.
- Model ID `gemini-live-1` follows the current official WebSocket quickstart (https://aistudio.google.com/docs/live-api/get-started-websocket, fetched 2026-12-23). For the SDK-based route see the official Live API SDK guide; comparable to Realtime API in openai-realtime-audio but a different protocol.
