---
source: https://docs.cloud.google.com/text-to-speech/docs/gemini-tts
---

# Gemini-TTS multi-speaker synthesis

Synchronous multi-speaker synthesis with Gemini-TTS through the Cloud Text-to-Speech API (`https://texttospeech.googleapis.com/v1/text:synthesize`). The voice sets `modelName` and a `multiSpeakerVoiceConfig` that maps each speaker alias to a prebuilt voice; the input is either freeform text with the aliases in it or structured `multiSpeakerMarkup` turns. The models that support multiple speakers are `gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-tts` and `gemini-2.5-pro-tts`.

## Signature / Usage

### Freeform text input

Freeform text input speaks the text exactly as written; speaker aliases appear in the text (`Sam: ...`) and map to prebuilt voices in `multiSpeakerVoiceConfig`.

```bash
# Make sure to install gcloud cli, and sign in to your project.
# Make sure to use your PROJECT_ID value.
# The available models are gemini-3.1-flash-tts-preview, gemini-2.5-flash-tts and gemini-2.5-pro-tts
# To parse the JSON output and use it directly see the last line of the command.
# Requires JQ and ffplay library to be installed.
# google-cloud-texttospeech minimum version 2.31.0 is required.
PROJECT_ID=YOUR_PROJECT_ID
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "x-goog-user-project: $PROJECT_ID" \
  -H "Content-Type: application/json" \
-d '{
  "input": {
    "prompt": "Say the following as a conversation between friends.",
    "text": "Sam: Hi Bob, how are you?\\nBob: I am doing well, and you?"
  },
  "voice": {
    "languageCode": "en-us",
    "modelName": "gemini-3.1-flash-tts-preview",
    "multiSpeakerVoiceConfig": {
      "speakerVoiceConfigs": [
        {
          "speakerAlias": "Sam",
          "speakerId": "Kore"
        },
        {
          "speakerAlias": "Bob",
          "speakerId": "Charon"
        }
      ]
    }
  },
  "audioConfig": {
    "audioEncoding": "LINEAR16",
    "sampleRateHertz": 24000
  }
}' \
  "https://texttospeech.googleapis.com/v1/text:synthesize" \
  | jq -r '.audioContent' | base64 -d | ffplay - -autoexit
```

### Structured text input

Structured input (`multiSpeakerMarkup`) enables intelligent verbalization of text in a human-like way; for example, it is useful for addresses and dates.

```bash
# Make sure to install gcloud cli, and sign in to your project.
# Make sure to use your PROJECT_ID value.
# The available models are gemini-3.1-flash-tts-preview, gemini-2.5-flash-tts and gemini-2.5-pro-tts.
# To parse the JSON output and use it directly see the last line of the command.
# Requires JQ and ffplay library to be installed.
# google-cloud-texttospeech minimum version 2.31.0 is required.
PROJECT_ID=YOUR_PROJECT_ID
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "x-goog-user-project: $PROJECT_ID" \
  -H "Content-Type: application/json" \
-d '{
  "input": {
    "prompt": "Say the following as a conversation between friends.",
    "multiSpeakerMarkup": {
      "turns": [
        {
          "speaker": "Sam",
          "text": "Hi Bob, how are you?"
        },
        {
          "speaker": "Bob",
          "text": "I am doing well, and you?"
        }
      ]
    }
  },
  "voice": {
    "languageCode": "en-us",
    "modelName": "gemini-3.1-flash-tts-preview",
    "multiSpeakerVoiceConfig": {
      "speakerVoiceConfigs": [
        {
          "speakerAlias": "Sam",
          "speakerId": "Kore"
        },
        {
          "speakerAlias": "Bob",
          "speakerId": "Charon"
        }
      ]
    }
  },
  "audioConfig": {
    "audioEncoding": "LINEAR16",
    "sampleRateHertz": 24000
  }
}' \
  "https://texttospeech.googleapis.com/v1/text:synthesize" \
  | jq -r '.audioContent' | base64 -d | ffplay - -autoexit
```

## Options / Props

### Limits: freeform text input

| Description | Constraints \& Limits | Type |
|---|---|---|
| Text field | Less than or equal to 4,000 bytes | Input |
| Prompt field | Less than or equal to 4,000 bytes | Input |
| Text and prompt fields | Less than or equal to 8,000 bytes | Input |
| Speaker aliases | Alphanumeric characters and no whitespace | Input |
| Duration for the output audio | Approximately 655 seconds. If the input text results in the audio exceeding 655 seconds, the audio is truncated. | Output |

### Limits: structured text input

| Description | Constraints \& Limits | Type |
|---|---|---|
| MultiSpeakerMarkUp field | Less than or equal to 4,000 bytes | Input |
| Prompt field | Less than or equal to 4,000 bytes | Input |
| MultiSpeakerMarkUp and prompt fields | Less than or equal to 8,000 bytes | Input |
| Speaker aliases | Alphanumeric characters and no whitespace | Input |
| Duration for the output audio | Approximately 655 seconds. If the input text results in the audio exceeding 655 seconds, the audio is truncated. | Output |

## Notes

- Source inconsistency: the notes above both limit tables say "The combined size of all lines of dialogue can be at most 4,000 bytes. While the total size of the prompt and dialogue can be up to 4,000 bytes, each prompt and dialogue field must be a maximum of 4,000 bytes.", while the tables give 8,000 bytes for the text (or `MultiSpeakerMarkUp`) and prompt fields together. Both are kept as written.
- Source inconsistency: the freeform `curl` sample writes the line break in `text` as `\\n` (a literal backslash and `n` after JSON decoding), while the source's Python docstring example uses `"Sam: Hi Bob!\nBob: Hi Sam!"`. Kept verbatim.
- The `curl` samples need `jq` and `ffplay` installed and use `gcloud auth application-default print-access-token`. Their comments state minimum `google-cloud-texttospeech` 2.31.0 for multi-speaker synthesis.
- Omitted: the Python multi-speaker samples (Cloud Text-to-Speech API) and the Vertex AI multi-speaker samples (see gemini-tts-vertex-ai.md for the Vertex AI request form).
- Source: https://docs.cloud.google.com/text-to-speech/docs/gemini-tts (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [gemini-tts.md](./gemini-tts.md)
- [gemini-tts-vertex-ai.md](./gemini-tts-vertex-ai.md)
- [gemini-tts-markup-safety.md](./gemini-tts-markup-safety.md)
