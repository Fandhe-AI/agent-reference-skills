---
source: https://docs.cloud.google.com/speech-to-text/docs/automatic-punctuation
---

# Automatic Punctuation

When enabled, Speech-to-Text infers periods, commas and question marks in the audio and adds them to the transcript, and capitalizes the first letter after each period and question mark. By default no punctuation is included.

## Signature / Usage

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")


def transcribe_auto_punctuation_v2(audio_file: str) -> cloud_speech.RecognizeResponse:
    """Transcribe an audio file with automatically detect and insert punctuation in transcription results.
    Args:
        audio_file (str): Path to the local audio file to be transcribed.
    """
    # Instantiates a client
    client = SpeechClient()

    # Reads a file as bytes
    with open(audio_file, "rb") as f:
        audio_content = f.read()

    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=["en-US"],
        model="long",
        features=cloud_speech.RecognitionFeatures(
            # Enable automatic punctuation
            enable_automatic_punctuation=True,
        ),
    )

    request = cloud_speech.RecognizeRequest(
        recognizer=f"projects/{PROJECT_ID}/locations/global/recognizers/_",
        config=config,
        content=audio_content,
    )

    # Transcribes the audio into text
    response = client.recognize(request=request)

    for result in response.results:
        print(f"Transcript: {result.alternatives[0].transcript}")

    return response

```

Local authentication for the client library (not needed in Cloud Shell):

```bash
gcloud auth application-default login
```

## Notes

- Languages supported for this feature are listed in the supported-features-by-language page (https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages).
- The sample uses the Speech-to-Text V2 client (`google.cloud.speech_v2`) and sets `enable_automatic_punctuation=True` in `cloud_speech.RecognitionFeatures`, passed as `features` of `RecognitionConfig`.
- Clean up (as the source lists it): optionally revoke the local credentials with `gcloud auth application-default revoke` and the gcloud CLI credentials with `gcloud auth revoke`. Deleting a project deletes everything in it, and custom project IDs are lost.
- Source: https://docs.cloud.google.com/speech-to-text/docs/automatic-punctuation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [profanity-filter.md](./profanity-filter.md)
- [word-confidence.md](./word-confidence.md)
