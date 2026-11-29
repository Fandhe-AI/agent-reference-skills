---
source: https://docs.cloud.google.com/text-to-speech/docs/gemini-tts
---

# Gemini-TTS through the Vertex AI API

Single-speaker Gemini-TTS synthesis through the Vertex AI API (`generateContent`). In the Cloud Text-to-Speech API the prompt and text are separate fields; in the Vertex AI API they form one `contents` field in the form `"{prompt}: {text}"`, for example "Say the following in a curious way: OK, so... tell me about this AI thing."

## Signature / Usage

### Python

Follow the installation steps for the Vertex AI API first. To use data residency options, set `LOCATION` based on the available regions (see gemini-tts.md).

```python
from google import genai
from google.genai import types
import wave
import os

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = os.environ.get("GOOGLE_CLOUD_REGION", "global")

# Set up the wave file to save the output:
def wave_file(filename, pcm, channels=1, rate=24000, sample_width=2):
  with wave.open(filename, "wb") as wf:
      wf.setnchannels(channels)
      wf.setsampwidth(sample_width)
      wf.setframerate(rate)
      wf.writeframes(pcm)

client = genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION)

response = client.models.generate_content(
  model="gemini-3.1-flash-tts-preview",
  contents="Say the following in a curious way: OK, so... tell me about this [uhm] AI thing.",
  config=types.GenerateContentConfig(
      speech_config=types.SpeechConfig(
        language_code="en-in",
        voice_config=types.VoiceConfig(
            prebuilt_voice_config=types.PrebuiltVoiceConfig(
              voice_name='Kore',
            )
        )
      ),
  )
)

data = response.candidates[0].content.parts[0].inline_data.data

file_name='output_speech.wav'
wave_file(file_name, data) # Saves the file to current directory
```

### curl

Adapted (not in the official docs): the official request URL uses the global host `aiplatform.googleapis.com` with `locations/us-central1`; the source says the `global` region has no host prefix and lists `gemini-3.1-flash-tts-preview` only for `global` in its Vertex AI regions table, so the path location is changed to `global`. Also, the request URL, which expands `PROJECT_ID`, is in double quotes.

```bash
# Make sure to install gcloud cli, and sign in to your project.
# Make sure to use your PROJECT_ID value.
# The available models are gemini-3.1-flash-tts-preview, gemini-2.5-flash-tts, gemini-2.5-flash-lite-preview-tts, and gemini-2.5-pro-tts.
# To parse the JSON output and use it directly see the last line of the command.
# Requires JQ and ffplay library to be installed.
PROJECT_ID=YOUR_PROJECT_ID
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "x-goog-user-project: $PROJECT_ID" \
  -H "Content-Type: application/json" \
-d '{
  "contents": {
    "role": "user",
    "parts": { "text": "Say the following in a curious way: OK, so... tell me about this [uhm] AI thing." }
  },
  "generation_config": {
    "speech_config": {
        "language_code": "en-in",
        "voice_config": {
            "prebuilt_voice_config": {
              "voice_name": "kore"
            }
        }
    }
  }
  }' \
  "https://aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/global/publishers/google/models/gemini-3.1-flash-tts-preview:generateContent" \
  | jq -r '.candidates[0].content.parts[0].inlineData.data' \
  | base64 -d | ffmpeg -f s16le -ar 24k -ac 1 -i - output_speech.wav
```

## Options / Props

### Limits: Vertex AI API

| Description | Limit | Type |
|---|---|---|
| Contents field | Less than or equal to 8,000 bytes. | Input |
| Duration for the output audio | Approximately 655 seconds. If the input text results in the audio exceeding 655 seconds, the audio is truncated. | Output |

## Notes

- The API ignores the `temperature`, `top_k` and `top_p` generation config parameters in the request.
- The Vertex AI API output is PCM 16bit 24k audio data without WAV headers; the samples write a WAV file (Python `wave`) or convert with `ffmpeg -f s16le -ar 24k -ac 1`.
- In the Vertex AI API, streaming is unidirectional: the client sends a single request and receives a stream of responses.
- Corrected from the official docs: the request URL is `https://aiplatform.googleapis.com/v1beta1/projects/$PROJECT_ID/locations/us-central1/publishers/google/models/gemini-3.1-flash-tts-preview:generateContent`, unquoted. The page also puts the URL in double quotes so the expanded `PROJECT_ID` is not split into words or globbed.
- Omitted: the Vertex AI streaming (single- and multi-speaker) and multi-speaker Python samples, and the Vertex AI multi-speaker `curl` sample (its request also has a trailing comma and the same host and location mismatch).
- Gemini models and the Gen AI SDK on the Agent Platform are covered by the `gcp-agent-platform` skill; the Gemini Developer API is the `google-gemini-api` skill.
- Source: https://docs.cloud.google.com/text-to-speech/docs/gemini-tts (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [gemini-tts.md](./gemini-tts.md)
- [gemini-tts-multi-speaker.md](./gemini-tts-multi-speaker.md)
- [gemini-tts-markup-safety.md](./gemini-tts-markup-safety.md)
