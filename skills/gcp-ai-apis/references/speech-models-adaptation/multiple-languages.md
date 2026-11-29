---
source: https://docs.cloud.google.com/speech-to-text/docs/multiple-languages
---

# Recognize Multiple Languages (Speech-to-Text V2, Preview)

Set up a recognizer or a recognition request to automatically recognize the language spoken in an audio file from a preset list of potential languages. Cloud Speech-to-Text transcribes using the best-fit language from the list you provide in the `language_codes` field and labels the results with the predicted language code. This is ideal for apps that transcribe short statements such as voice commands or search.

This feature is in Preview and is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support.

## Signature / Usage

### Synchronous recognition with multiple languages

```python
import os

from typing import List

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")


def transcribe_multiple_languages_v2(
    audio_file: str,
    language_codes: List[str],
) -> cloud_speech.RecognizeResponse:
    """Transcribe an audio file using Google Cloud Speech-to-Text API with support for multiple languages.
    Args:
        audio_file (str): Path to the local audio file to be transcribed.
            Example: "resources/audio.wav"
        language_codes (List[str]): A list of BCP-47 language codes to be used for transcription.
            Example: ["en-US", "fr-FR"]
    Returns:
        cloud_speech.RecognizeResponse: The response from the Speech-to-Text API containing the
            transcription results.
    """
    client = SpeechClient()

    # Reads a file as bytes
    with open(audio_file, "rb") as f:
        audio_content = f.read()

    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=language_codes,
        model="latest_long",
    )

    request = cloud_speech.RecognizeRequest(
        recognizer=f"projects/{PROJECT_ID}/locations/global/recognizers/_",
        config=config,
        content=audio_content,
    )

    # Transcribes the audio into text
    response = client.recognize(request=request)
    # Prints the transcription results
    for result in response.results:
        print(f"Transcript: {result.alternatives[0].transcript}")

    return response
```

## Notes

- You can list up to three languages for automatic language recognition.
- Specifying multiple languages is only available in the Cloud Speech-to-Text `global` region and the `us` and `eu` multi-regions.
- You can only use the alternative languages feature with the `long`, `short`, and `telephony` models (see https://docs.cloud.google.com/speech-to-text/docs/transcription-model).
- Caution (source): although you can specify up to three languages, constrain the language list to the bare minimum needed. The fewer language codes you specify, the higher the likelihood that Cloud Speech-to-Text selects the correct one.
- Source inconsistency: the page states the feature works only with the `long`, `short`, and `telephony` models, while its sample uses `model="latest_long"`. Both are kept as the source writes them.
- The language list can be given when creating a `Recognizer` (https://docs.cloud.google.com/speech-to-text/docs/recognizers) or in a recognition request, via the `language_codes` field.
- Authentication for the client library uses Application Default Credentials; for a local shell run `gcloud auth application-default login` (not needed in Cloud Shell). See `gcp-foundation` for ADC in general.
- Source: https://docs.cloud.google.com/speech-to-text/docs/multiple-languages (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [transcription-model.md](./transcription-model.md)
- [chirp-3.md](./chirp-3.md)
