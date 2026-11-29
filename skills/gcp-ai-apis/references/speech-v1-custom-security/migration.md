---
source: https://docs.cloud.google.com/speech-to-text/docs/migration
---

# Migrating from Speech-to-Text V1 to V2

Cloud Speech-to-Text API V2 offers data residency in Google Cloud regions, reusable recognizers, logging, customer-managed encryption keys (CMEK) and audio auto-detect. Migration from V1 to V2 does not happen automatically; minimal implementation changes are required.

## Signature / Usage

### Use a regional endpoint (Python)

```python
import os

from google.api_core.client_options import ClientOptions
from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")


def change_speech_v2_location(
    audio_file: str, location: str
) -> cloud_speech.RecognizeResponse:
    """Transcribe an audio file in a specific region. It allows for specifying the location
        to potentially reduce latency and meet data residency requirements.
    Args:
        audio_file (str): Path to the local audio file to be transcribed.
        location (str): The region where the Speech API will be accessed.
            E.g., "europe-west3"
    Returns:
        cloud_speech.RecognizeResponse: The full response object which includes the transcription results.
    """
    # Reads a file as bytes
    with open(audio_file, "rb") as f:
        audio_content = f.read()

    # Instantiates a client to a regionalized Speech endpoint.
    client = SpeechClient(
        client_options=ClientOptions(
            api_endpoint=f"{location}-speech.googleapis.com",
        )
    )

    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=["en-US"],
        model="long",
    )

    request = cloud_speech.RecognizeRequest(
        recognizer=f"projects/{PROJECT_ID}/locations/{location}/recognizers/_",
        config=config,
        content=audio_content,
    )

    # Transcribes the audio into text
    response = client.recognize(request=request)

    for result in response.results:
        print(f"Transcript: {result.alternatives[0].transcript}")
    return response

```

### Create a reusable recognizer (Python)

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")


def create_recognizer(recognizer_id: str) -> cloud_speech.Recognizer:
    """Сreates a recognizer with an unique ID and default recognition configuration.
    Args:
        recognizer_id (str): The unique identifier for the recognizer to be created.
    Returns:
        cloud_speech.Recognizer: The created recognizer object with configuration.
    """
    # Instantiates a client
    client = SpeechClient()

    request = cloud_speech.CreateRecognizerRequest(
        parent=f"projects/{PROJECT_ID}/locations/global",
        recognizer_id=recognizer_id,
        recognizer=cloud_speech.Recognizer(
            default_recognition_config=cloud_speech.RecognitionConfig(
                language_codes=["en-US"], model="long"
            ),
        ),
    )
    # Sends the request to create a recognizer and waits for the operation to complete
    operation = client.create_recognizer(request=request)
    recognizer = operation.result()

    print("Created Recognizer:", recognizer.name)
    return recognizer

```

## Notes

- V2 capabilities (as the source lists them): data residency (existing transcription models offered in Google Cloud regions such as Belgium or Singapore through a fully regionalized service), recognizer resourcefulness (recognizers are reusable recognition configurations that can contain a combination of model, language and features), logging (resource creation and transcriptions generate logs available in the Google Cloud console), encryption (customer-managed encryption keys for all resources as well as batch transcription) and audio auto-detect (sample rate, channel count and format detected without being set in the request configuration).
- The difference between V1 and V2 in the `RecognitionConfig` message is the addition of the `AutoDetectDecodingConfig` message, which automatically detects the audio specifications.
- Before choosing a region, check language and model availability in that region (https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages).
- Omitted: the source's first Python sample (`quickstart_v2`), which is the same recognize request as the regional sample with the `global` location and the default endpoint.
- Console migration: in the Speech console open **Transcriptions**, click **New Transcription**, select audio in the **Audio configuration** tab, then select **V2** in the **Transcription options** tab.
- The source also notes other differences in requests and responses in the V2 API (see the V2 reference documentation).
- Source: https://docs.cloud.google.com/speech-to-text/docs/migration (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [encryption.md](./encryption.md)
- [use-model.md](./use-model.md)
