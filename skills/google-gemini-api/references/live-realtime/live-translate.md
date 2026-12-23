---
source: https://ai.google.dev/gemini-api/docs/live-api/live-translate
---

# Live translation

Real-time, low-latency speech-to-speech translation between 70+ languages through the Live API using the `gemini-4-live-translate` model.

## Signature / Usage

Python:

```python
import asyncio
import contextlib
from pathlib import Path
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})

model = "gemini-4-live-translate"
config = types.LiveConnectConfig(
    response_modalities=["AUDIO"],
    input_audio_transcription=types.AudioTranscriptionConfig(),
    output_audio_transcription=types.AudioTranscriptionConfig(),
    translation_config=types.TranslationConfig(
        target_language_code="pl",
        echo_target_language=True,
    ),
)

# 16kHz, 16-bit (2 bytes/sample), mono PCM: 100ms = 3,200 bytes
CHUNK_SIZE = 3200
CHUNK_DURATION_SECONDS = 0.1


async def receive_loop(session):
    # Wrap session.receive() in a loop so the task continues receiving across
    # multiple turns or pauses until cancelled or the session closes.
    while True:
        async for response in session.receive():
            if response.go_away:
                print(f"Server GoAway received; time left: {response.go_away.time_left}")
            if response.server_content:
                if (
                    response.server_content.input_transcription
                    and response.server_content.input_transcription.text
                ):
                    print(f"Input transcript: {response.server_content.input_transcription.text}")
                if (
                    response.server_content.output_transcription
                    and response.server_content.output_transcription.text
                ):
                    print(f"Output transcript: {response.server_content.output_transcription.text}")
                if response.server_content.model_turn:
                    for part in response.server_content.model_turn.parts:
                        if part.inline_data:
                            audio_data = part.inline_data.data
                            # Play or process the 24kHz PCM translated audio chunk
                            print(f"Received audio chunk ({len(audio_data)} bytes)")


async def main():
    pcm_data = Path("sample_16k.pcm").read_bytes()

    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session started with translation")
        receiver = asyncio.create_task(receive_loop(session))
        try:
            for i in range(0, len(pcm_data), CHUNK_SIZE):
                if receiver.done():
                    break
                chunk = pcm_data[i : i + CHUNK_SIZE]
                await session.send_realtime_input(
                    audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000")
                )
                await asyncio.sleep(CHUNK_DURATION_SECONDS)

            if not receiver.done():
                # Signal end of the current audio stream and allow final output to arrive
                await session.send_realtime_input(audio_stream_end=True)
                await asyncio.sleep(5)
        finally:
            receiver.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await receiver
        # Exiting the async context manager closes the WebSocket cleanly (1000)


if __name__ == "__main__":
    asyncio.run(main())
```

JavaScript:

```javascript
import fs from 'node:fs';
import { GoogleGenAI, Modality } from '@google/genai';

const ai = new GoogleGenAI({ httpOptions: { apiVersion: 'v1beta' } });
const model = 'gemini-4-live-translate';
const config = {
  responseModalities: [Modality.AUDIO],
  inputAudioTranscription: {},
  outputAudioTranscription: {},
  translationConfig: {
    targetLanguageCode: 'pl',
    echoTargetLanguage: true,
  },
};

// 16kHz, 16-bit (2 bytes/sample), mono PCM: 100ms = 3,200 bytes
const CHUNK_SIZE = 3200;
const CHUNK_DURATION_MS = 100;
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function main() {
  const pcmData = fs.readFileSync('sample_16k.pcm');
  let closed = false;

  const session = await ai.live.connect({
    model,
    config,
    callbacks: {
      onopen: () => console.debug('Opened'),
      onmessage: (message) => {
        if (message.goAway) {
          console.warn('Server GoAway received; time left:', message.goAway.timeLeft);
        }
        const content = message.serverContent;
        if (content?.inputTranscription?.text) {
          console.log('Input transcript:', content.inputTranscription.text);
        }
        if (content?.outputTranscription?.text) {
          console.log('Output transcript:', content.outputTranscription.text);
        }
        if (content?.modelTurn?.parts) {
          for (const part of content.modelTurn.parts) {
            if (part.inlineData) {
              const audioBytes = Buffer.from(part.inlineData.data, 'base64');
              // Play or process the 24kHz PCM translated audio chunk
              console.debug(`Received audio chunk (${audioBytes.length} bytes)`);
            }
          }
        }
      },
      onerror: (e) => console.error('Error:', e.message),
      onclose: (e) => {
        closed = true;
        console.debug(`Closed (code=${e.code}, reason=${e.reason})`);
      },
    },
  });

  console.debug('Session started with translation');
  try {
    for (let offset = 0; offset < pcmData.length; offset += CHUNK_SIZE) {
      if (closed) {
        break;
      }
      const chunk = pcmData.subarray(offset, offset + CHUNK_SIZE);
      session.sendRealtimeInput({
        audio: {
          data: chunk.toString('base64'),
          mimeType: 'audio/pcm;rate=16000',
        },
      });
      await sleep(CHUNK_DURATION_MS);
    }

    if (!closed) {
      // Signal end of the current audio stream and allow final output to arrive
      session.sendRealtimeInput({ audioStreamEnd: true });
      await sleep(5000);
    }
  } finally {
    if (!closed) {
      session.close();
    }
  }
}

await main();
```

WebSocket setup message:

```json
{
  "setup": {
    "model": "models/gemini-4-live-translate",
    "systemInstruction": {
      "parts": [
        {
          "text": "Translate for a conference audience using formal Spanish (usted/ustedes). Always translate 'deployment pipeline' as 'canalización de despliegue' and keep product names like 'Cloud Run' untranslated."
        }
      ]
    },
    "inputAudioTranscription": {},
    "outputAudioTranscription": {},
    "generationConfig": {
      "responseModalities": [
        "AUDIO"
      ],
      "translationConfig": {
        "targetLanguageCode": "es",
        "echoTargetLanguage": false
      }
    }
  }
}
```

WebSocket setup message with a preset voice:

```json
{
  "setup": {
    "model": "models/gemini-4-live-translate",
    "inputAudioTranscription": {},
    "outputAudioTranscription": {},
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {
          "prebuiltVoiceConfig": {
            "voiceName": "Kore"
          }
        }
      },
      "translationConfig": {
        "targetLanguageCode": "es",
        "echoTargetLanguage": false
      }
    }
  }
}
```

Constrained ephemeral token for client-side use (REST):

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/auth_tokens" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "uses": 1,
    "expireTime": "YYYY-MM-DDTHH:MM:SSZ",
    "bidiGenerateContentSetup": {
      "model": "models/gemini-4-live-translate",
      "inputAudioTranscription": {},
      "outputAudioTranscription": {},
      "generationConfig": {
        "responseModalities": ["AUDIO"],
        "translationConfig": {
          "targetLanguageCode": "pl",
          "echoTargetLanguage": true
        }
      }
    }
  }'
```

## Options / Props

`translationConfig` (inside `generationConfig` at setup):

| Name | Type | Description |
|------|------|-------------|
| `targetLanguageCode` | string | BCP-47 language code to translate into (e.g., `"pl"`, `"es"`). Defaults to `"en"`. |
| `echoTargetLanguage` | boolean | If `true`, echoes (parrots) input audio already in the target language; if `false`, stays silent for such input. Defaults to `false`. |

Optional voice (`speechConfig`, a sibling of `translationConfig` inside `generationConfig`):

| Name | Type | Description |
|------|------|-------------|
| `speechConfig.voiceConfig.prebuiltVoiceConfig.voiceName` | string | Preset voice from the extended voice library (over 2,000 preset voices) used for all translated audio in the session. When omitted, instant voice replication mirrors each speaker's tone, pacing, and pitch. |

Setup-level fields (inside `setup`):

| Name | Description |
|------|-------------|
| `systemInstruction` | Optional translation context (glossaries, terminology, register, speaker context), set only in the initial `setup` message |
| `inputAudioTranscription` | When present, enables text transcripts of the input audio |
| `outputAudioTranscription` | When present, enables text transcripts of the output (translated) audio |

Live Agent vs. Live Translation (from the source table): translation behaves as an interpreter with continuous stream processing; supports translation only, with system instructions to guide the translation and no support for tools; input is audio only; configuration is simplified (`target_language_code`, `echo_target_language`, optional `speech_config` for preset voices, and optional `system_instruction`).

## Notes

- Audio: input raw 16-bit PCM at 16kHz (mono, little-endian); output raw 16-bit PCM at 24kHz (mono, little-endian); send audio in chunks of 100ms. Only audio input is supported; text input is not.
- System instructions: cannot be updated mid-session (including via `clientContent` or `realtimeInput` text messages); start a new session to change them. Only instructions that guide translation and match `target_language_code` are supported; others may be ignored or degrade the output.
- Voices: the voice cannot change mid-stream, and a preset voice applies to every speaker. List preset voices with `client.voices.list(type_=["prebuilt"])`. Voices created via the Voices API are not supported: a `voice_...` ID or `voicekey_...` fails at session setup with `400 INVALID_ARGUMENT`.
- Inactivity timeout: after 120 seconds without client messages (or active model output after client input) the server closes the session with WebSocket code `1008` (HTTP `409 ABORTED`) and no `GoAway`. WebSocket Ping/Pong does not reset the timer. `audioStreamEnd` flushes the current utterance, but staying idle for more than 120 seconds afterward still disconnects; for long pauses close the session and open a new one, or stream PCM silence (billed as audio input).
- Session lifetime: up to 60 minutes of continuous streaming; `sessionResumption` and `contextWindowCompression` are not required. Handle `GoAway` (`timeLeft` is typically about 50 seconds) by opening a new session.
- Ephemeral tokens (v1beta): when the token constraints are set without `lock_additional_fields`, the server locks the entire `setup` and ignores any `system_instruction` or `translationConfig` sent by the client. To let the client set them (e.g., user-chosen target language), omit those fields from the token request and set `"lock_additional_fields": []`.
- Limitations: only the Live API over WebSockets is supported (no `generateContent`, `streamGenerateContent`, or Interactions API); instant voice replication can vary after long pauses or during rapid multi-speaker turns (set a preset voice for consistency); language detection struggles with heavy accents, similar languages (e.g., Spanish vs. Portuguese), or rapid switches (only impacts the input transcript); not all background audio may be ignored; with `echoTargetLanguage: true` background noise or music may introduce artifacts when the input is already in the target language.
- The page lists the supported languages with BCP-47 codes (e.g. `af`, `ja`, `zh-Hans`, `pt-BR`); see the official page for the full table.
- Availability: Live API is v1beta only.
- The REST token request constrains the session with `bidiGenerateContentSetup`.
- Source: https://aistudio.google.com/docs/live-api/live-translate (fetched 2026-12-23).

## Related

- [Live API capabilities guide](./capabilities.md)
- [Live transcription](./live-transcribe.md)
- [Session management with Live API](./session-management.md)
- [Ephemeral tokens](./ephemeral-tokens.md)
