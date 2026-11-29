---
source: https://docs.cloud.google.com/speech-to-text/docs/transcription-model
---

# Select a Speech-to-Text V2 Transcription Model

Cloud Speech-to-Text detects words in an audio clip by comparing input to one of many machine learning models. Specialized models trained on specific audio sources give better results on similar audio. This page lists the transcription models available with the Cloud Speech-to-Text API V2 and shows how to request one in a recognition request.

## Signature / Usage

### Short audio (under 60 seconds): synchronous recognition

The model is set in `RecognitionConfig.model`.

Adapted (not in the official docs): the client uses the `us-speech.googleapis.com` endpoint and the recognizer the `us` location, because `chirp_3` is not available on the `global` endpoint.

```python
from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.api_core.client_options import ClientOptions

# TODO(developer): Update and un-comment below line
# PROJECT_ID = "your-project-id"
REGION = "us"

# Instantiates a client
client = SpeechClient(
    client_options=ClientOptions(
        api_endpoint=f"{REGION}-speech.googleapis.com",
    )
)

# Reads a file as bytes
with open("resources/audio.wav", "rb") as f:
    audio_content = f.read()

config = cloud_speech.RecognitionConfig(
    auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
    language_codes=["en-US"],
    model="chirp_3",
)

request = cloud_speech.RecognizeRequest(
    recognizer=f"projects/{PROJECT_ID}/locations/{REGION}/recognizers/_",
    config=config,
    content=audio_content,
)

# Transcribes the audio into text
response = client.recognize(request=request)

for result in response.results:
    print(f"Transcript: {result.alternatives[0].transcript}")
```

## Options / Props

### Transcription models available with Speech-to-Text API V2

| Model name | Description |
|---|---|
| `chirp_3` | Use the latest generation of Google's multilingual Automatic Speech Recognition (ASR)-specific generative models that are designed to meet your user's needs based on feedback and experience. Chirp 3 provides enhanced accuracy and speed beyond earlier Chirp models and provides diarization and automatic language detection. |
| `chirp_2` | Use the Universal large Speech Model (USM) that's powered by our large language model (LLM) technology for streaming and batch, and provides transcriptions and translations in diverse linguistic content and multilingual capabilities. |
| `telephony` | Use this model for audio that originates from an audio phone call, typically recorded at an 8 kHz sampling rate. Ideal for customer service, teleconferencing, and automated kiosk applications. |

## Notes

- The source shows only the Python sample for synchronous recognition.
- Corrected from the official docs: the sample creates the client with `client = SpeechClient()` and uses `recognizer=f"projects/{PROJECT_ID}/locations/global/recognizers/_"` with `model="chirp_3"`, but the Chirp 3 page says "The `chirp_3` model requires a regional or multi-regional API endpoint, such as `us-speech.googleapis.com`. It isn't available on the `global` endpoint." (https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3, retrieved 2026-11-28; see [chirp-3.md](./chirp-3.md)). The sample above sets `api_endpoint` and the `us` location in the same way as the Chirp 3 page's samples.
- `PROJECT_ID` is defined only after the `TODO(developer)` line in the sample is uncommented, as the source writes it.
- To transcribe short audio clips (under 60 seconds), synchronous recognition is the simplest method: it processes the audio and returns the full transcription result in a single response after all audio has been processed. For audio longer than 60 seconds or real-time audio: batch recognition (https://docs.cloud.google.com/speech-to-text/docs/batch-recognize) is ideal for long audio files (minutes to hours) stored in a Cloud Storage bucket and is an asynchronous operation; streaming recognition (https://docs.cloud.google.com/speech-to-text/docs/streaming-recognize) captures and transcribes audio in real time, such as from a microphone feed or a live stream. Best practices: https://docs.cloud.google.com/speech-to-text/docs/best-practices
- Source: https://docs.cloud.google.com/speech-to-text/docs/transcription-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [chirp-3.md](./chirp-3.md)
- [chirp-2.md](./chirp-2.md)
- [multiple-languages.md](./multiple-languages.md)
- [adaptation-model.md](./adaptation-model.md)
