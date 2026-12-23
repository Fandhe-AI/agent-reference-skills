---
source: https://docs.cloud.google.com/text-to-speech/docs/gemini-tts
---

# Gemini-TTS

Gemini-TTS provides prompt-steerable speech synthesis in Cloud Text-to-Speech: single or multi-speaker speech from short snippets to long-form narratives, with style, accent, pace, tone and emotional expression steerable through natural-language prompts. It is available through the Cloud Text-to-Speech API (`texttospeech.googleapis.com`, v1 `text:synthesize`) or the Vertex AI API (`aiplatform.googleapis.com`, `generateContent`). This page covers the models, regions and single-speaker synthesis with the Cloud Text-to-Speech API.

## Signature / Usage

### Set the API endpoint for a region (Cloud Text-to-Speech API)

Pick an endpoint based on the available regions (see Options / Props).

Adapted (not in the official docs): the official sample uses `ClientOptions` without importing it; the import `from google.api_core.client_options import ClientOptions` is added.

```python
import os
from google.api_core.client_options import ClientOptions
from google.cloud import texttospeech

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
TTS_LOCATION = os.getenv("GOOGLE_CLOUD_REGION")

API_ENDPOINT = (
    f"{TTS_LOCATION}-texttospeech.googleapis.com"
    if TTS_LOCATION != "global"
    else "texttospeech.googleapis.com"
)
client = texttospeech.TextToSpeechClient(
    client_options=ClientOptions(api_endpoint=API_ENDPOINT)
)
```

```bash
GLOBAL_API_ENDPOINT=https://texttospeech.googleapis.com
REGIONAL_API_ENDPOINT=https://YOUR_REGION-texttospeech.googleapis.com
```

### Synchronous single-speaker synthesis (Cloud Text-to-Speech API)

```python
# google-cloud-texttospeech minimum version 2.29.0 is required.

import os
from google.cloud import texttospeech

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")

def synthesize(prompt: str, text: str, output_filepath: str = "output.mp3"):
    """Synthesizes speech from the input text and saves it to an MP3 file.

    Args:
        prompt: Styling instructions on how to synthesize the content in
          the text field.
        text: The text to synthesize.
        output_filepath: The path to save the generated audio file.
          Defaults to "output.mp3".
    """
    client = texttospeech.TextToSpeechClient()

    synthesis_input = texttospeech.SynthesisInput(text=text, prompt=prompt)

    # Select the voice you want to use.
    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        name="Charon",  # Example voice, adjust as needed
        model_name="gemini-3.1-flash-tts-preview"
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3
    )

    # Perform the text-to-speech request on the text input with the selected
    # voice parameters and audio file type.
    response = client.synthesize_speech(
        input=synthesis_input, voice=voice, audio_config=audio_config
    )

    # The response's audio_content is binary.
    with open(output_filepath, "wb") as out:
        out.write(response.audio_content)
        print(f"Audio content written to file: {output_filepath}")
```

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
  "input": {
    "prompt": "Say the following in a curious way.",
    "text": "OK, so... tell me about this [uhm] AI thing."
  },
  "voice": {
    "languageCode": "en-us",
    "name": "Kore",
    "model_name": "gemini-3.1-flash-tts-preview"
  },
  "audioConfig": {
    "audioEncoding": "LINEAR16"
  }
}' \
  "https://texttospeech.googleapis.com/v1/text:synthesize" \
  | jq -r '.audioContent' | base64 -d | ffplay - -autoexit
```

### Streaming synthesis (Cloud Text-to-Speech API)

The API supports multiple-request multiple-response streaming. Send a `StreamingSynthesizeRequest` with `streaming_config` first, then requests with `StreamingSynthesisInput`; the `prompt` must be set in the first input chunk (it is ignored in consecutive chunks). Synthesis only starts when the client sends `Half-Close`.

## Options / Props

### Supported output audio formats (all models)

| Mode | Formats |
|------|---------|
| Unary | `LINEAR16` (default), `ALAW`, `MULAW`, `MP3`, `OGG_OPUS` |
| Streaming | `PCM` (default), `ALAW`, `MULAW`, `OGG_OPUS` |

### Voice options

| Gender | Voices |
|--------|--------|
| Female | Achernar, Aoede, Autonoe, Callirrhoe, Despina, Erinome, Gacrux, Kore, Laomedeia, Leda, Pulcherrima, Sulafat, Vindemiatrix, Zephyr |
| Male | Achird, Algenib, Algieba, Alnilam, Charon, Enceladus, Fenrir, Iapetus, Orus, Puck, Rasalgethi, Sadachbia, Sadaltager, Schedar, Umbriel, Zubenelgenubi |

### Available languages

| Launch readiness | Languages (BCP-47 code) |
|------------------|-------------------------|
| GA | Arabic (Egypt) ar-EG, Bangla (Bangladesh) bn-BD, Dutch (Netherlands) nl-NL, English (India) en-IN, English (United States) en-US, French (France) fr-FR, German (Germany) de-DE, Hindi (India) hi-IN, Indonesian (Indonesia) id-ID, Italian (Italy) it-IT, Japanese (Japan) ja-JP, Korean (South Korea) ko-KR, Marathi (India) mr-IN, Polish (Poland) pl-PL, Portuguese (Brazil) pt-BR, Romanian (Romania) ro-RO, Russian (Russia) ru-RU, Spanish (Spain) es-ES, Tamil (India) ta-IN, Telugu (India) te-IN, Thai (Thailand) th-TH, Turkish (Turkey) tr-TR, Ukrainian (Ukraine) uk-UA, Vietnamese (Vietnam) vi-VN |
| Preview | Afrikaans (South Africa) af-ZA, Albanian (Albania) sq-AL, Amharic (Ethiopia) am-ET, Arabic (World) ar-001, Armenian (Armenia) hy-AM, Azerbaijani (Azerbaijan) az-AZ, Basque (Spain) eu-ES, Belarusian (Belarus) be-BY, Bulgarian (Bulgaria) bg-BG, Burmese (Myanmar) my-MM, Catalan (Spain) ca-ES, Cebuano (Philippines) ceb-PH, Chinese, Mandarin (China) cmn-CN, Chinese, Mandarin (Taiwan) cmn-tw, Croatian (Croatia) hr-HR, Czech (Czech Republic) cs-CZ, Danish (Denmark) da-DK, English (Australia) en-AU, English (United Kingdom) en-GB, Estonian (Estonia) et-EE, Filipino (Philippines) fil-PH, Finnish (Finland) fi-FI, French (Canada) fr-CA, Galician (Spain) gl-ES, Georgian (Georgia) ka-GE, Greek (Greece) el-GR, Gujarati (India) gu-IN, Haitian Creole (Haiti) ht-HT, Hebrew (Israel) he-IL, Hungarian (Hungary) hu-HU, Icelandic (Iceland) is-IS, Javanese (Java) jv-JV, Kannada (India) kn-IN, Konkani (India) kok-IN, Lao (Laos) lo-LA, Latin (Vatican City) la-VA, Latvian (Latvia) lv-LV, Lithuanian (Lithuania) lt-LT, Luxembourgish (Luxembourg) lb-LU, Macedonian (North Macedonia) mk-MK, Maithili (India) mai-IN, Malagasy (Madagascar) mg-MG, Malay (Malaysia) ms-MY, Malayalam (India) ml-IN, Mongolian (Mongolia) mn-MN, Nepali (Nepal) ne-NP, Norwegian, Bokmål (Norway) nb-NO, Norwegian, Nynorsk (Norway) nn-NO, Odia (India) or-IN, Pashto (Afghanistan) ps-AF, Persian (Iran) fa-IR, Portuguese (Portugal) pt-PT, Punjabi (India) pa-IN, Serbian (Serbia) sr-RS, Sindhi (India) sd-IN, Sinhala (Sri Lanka) si-LK, Slovak (Slovakia) sk-SK, Slovenian (Slovenia) sl-SI, Spanish (Latin America) es-419, Spanish (Mexico) es-MX, Swahili (Kenya) sw-KE, Swedish (Sweden) sv-SE, Urdu (Pakistan) ur-PK |

### Available regions: Cloud Text-to-Speech API

| Region | Country or Jurisdiction | Available models |
|--------|-------------------------|------------------|
| `global` | Global (Non-DRZ) | `gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-tts`, `gemini-2.5-pro-tts`, `gemini-2.5-flash-lite-preview-tts` |
| `us` | United States | `gemini-2.5-flash-tts`, `gemini-2.5-pro-tts`, `gemini-2.5-flash-lite-preview-tts` |
| `eu` | European Union | `gemini-2.5-flash-tts`, `gemini-2.5-pro-tts`, `gemini-2.5-flash-lite-preview-tts` |
| `northamerica-northeast1` | Canada | `gemini-2.5-flash-tts`, `gemini-2.5-flash-lite-preview-tts` |

### Available regions: Vertex AI API

| Region | Country or Jurisdiction | Available models |
|--------|-------------------------|------------------|
| `global` | Global (Non-DRZ) | `gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-tts`, `gemini-2.5-pro-tts`, `gemini-2.5-flash-lite-preview-tts` |
| `europe-central2`, `europe-north1`, `europe-southwest1`, `europe-west1`, `europe-west4` | European Union | `gemini-2.5-flash-tts`, `gemini-2.5-pro-tts`, `gemini-2.5-flash-lite-preview-tts` |
| `northamerica-northeast1` | Canada | `gemini-2.5-flash-tts`, `gemini-2.5-flash-lite-preview-tts` |
| `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west4` | United States | `gemini-2.5-flash-tts`, `gemini-2.5-pro-tts`, `gemini-2.5-flash-lite-preview-tts` |

### Limits: Cloud Text-to-Speech API, single-speaker

| Description | Limit | Type |
|-------------|-------|------|
| Text field | Less than or equal to 4,000 bytes. | Input |
| Prompt field | Less than or equal to 4,000 bytes. | Input |
| Text and prompt fields | Less than or equal to 8,000 bytes. | Input |
| Duration for the output audio | Approximately 655 seconds. If the input text results in the audio exceeding 655 seconds, the audio is truncated. | Output |
| Request timeout | 240 seconds on `texttospeech.googleapis.com` and 60 seconds on `REGION-texttospeech.googleapis.com`. These limits can't be increased. | Request |

The request timeouts apply to both `SynthesizeSpeech` and `StreamingSynthesize` across global, multi-regional, and regional endpoints. For `StreamingSynthesize`, the request timeout starts after the client finishes sending input (half-close). Send all input within 60 seconds of opening the stream, with no more than 5 seconds between input chunks, on all endpoints.

## Notes

- Available models (Model ID, optimized for, speaker number support), verbatim from the per-model tables: `gemini-3.1-flash-tts-preview` (Gemini 3.1 Flash TTS (Preview)): "Low latency, controllable, single- and multi-speaker Cloud TTS audio generation for cost-efficient everyday applications"; Single, multi-speaker (dialogue). `gemini-2.5-flash-tts` (Gemini 2.5 Flash TTS): "Low latency, controllable, single- and multi-speaker Cloud TTS audio generation for cost-efficient everyday applications"; Single, multi-speaker. `gemini-2.5-flash-lite-preview-tts` (Gemini 2.5 Flash Lite TTS (Preview)): "Low latency, controllable, single-speaker Cloud TTS audio generation for cost-efficient everyday applications. Note that this model is in Preview"; Single. `gemini-2.5-pro-tts` (Gemini 2.5 Pro TTS): "High control for structured workflows like podcast generation, audiobooks, customer support, and more"; Single, multi-speaker.
- Note from the source: "Gemini 3.8 Flash TTS and Gemini 3.8 Flash-Lite TTS are Generally Available (GA) through the Agent Platform API and Agent Studio (with voice design and voice replication in Preview). They aren't available through the Cloud Text-to-Speech API." Details: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/overview; migration guide: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/text-to-speech/migration-guide. Gemini models on the Agent Platform are covered by the `gcp-agent-platform` skill; the Gemini Developer API is the `google-gemini-api` skill.
- All four models: input Text, output Audio; token limits Input 8,192 and Output 16,384; the same supported output audio formats. All voices for Gemini 3.1 Flash TTS are in Preview. The voice options are similar to the existing Chirp 3: HD voices. The per-model "Region support", "Voice options" and "Available languages" rows point to the sections in Options / Props; the `gemini-3.1-flash-tts-preview` table also has a "Consumption options" row (Standard Paygo: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/standard-paygo); the "Example" rows of the 2.5 Flash Lite and 2.5 Pro tables (a prompt, text and speaker with an audio demo) are omitted. The voice, language, output format and region tables are condensed (same values; the voice demo column and the per-region rows with identical values are merged).
- Endpoints: Cloud Text-to-Speech API regions use `<REGION>-texttospeech.googleapis.com` (the `global` region has no prefix: `texttospeech.googleapis.com`); Vertex AI API regions use `<REGION>-aiplatform.googleapis.com` (`global`: `aiplatform.googleapis.com`). The ML processing occurs within the region or multi-region where the request is made.
- Choose the Cloud Text-to-Speech API if you already use Chirp 3: HD or other voices, need specific output encodings (in the Vertex AI API the output is PCM 16bit 24k audio data without WAV headers; conversion is client-side), must stream text in multiple chunks (the Vertex AI API supports single request and multiple responses), or want text normalization by default (useful for dates and monetary values). Choose the Vertex AI API if you already use Gemini-TTS from AI Studio or use the Vertex AI API for other models. See gemini-tts-vertex-ai.md.
- Required permission: `aiplatform.endpoints.predict` for the model endpoint, grantable with the `roles/aiplatform.user` role. Before you begin: enable Cloud Text-to-Speech on a project, enable billing, set up authentication, and select the API endpoint from the available regions.
- Streaming synthesis: the source's Python sample (minimum `google-cloud-texttospeech` 2.29.0) is omitted; the source says to consume the audio chunks and pass them to your clients as they arrive.
- Corrected from the official docs: the endpoint sample calls `client_options=ClientOptions(api_endpoint=API_ENDPOINT)` but imports only `os` and `texttospeech`; the added line `from google.api_core.client_options import ClientOptions` is the import the official Speech-to-Text Chirp 3 sample uses (https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3).
- Media Studio (Agent Studio > Media Studio in the console, permission `serviceusage.services.use`) click-paths and audio demos are omitted.
- Source: https://docs.cloud.google.com/text-to-speech/docs/gemini-tts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [gemini-tts-multi-speaker.md](./gemini-tts-multi-speaker.md)
- [gemini-tts-vertex-ai.md](./gemini-tts-vertex-ai.md)
- [gemini-tts-markup-safety.md](./gemini-tts-markup-safety.md)
- [chirp3-hd.md](./chirp3-hd.md)
- REST reference: https://docs.cloud.google.com/text-to-speech/docs/reference/rest/v1/text/synthesize
