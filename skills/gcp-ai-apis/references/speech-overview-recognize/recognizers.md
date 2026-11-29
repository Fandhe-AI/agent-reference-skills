---
source: https://docs.cloud.google.com/speech-to-text/docs/recognizers
---

# Recognizers

The Speech-to-Text API V2 supports a Google Cloud resource called recognizers: stored and reusable recognition configuration, usable to logically group transcriptions or traffic for your application.

## Signature / Usage

### Create a recognizer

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

### Override recognizer features in a request

Adapted (not in the official docs): the creation of the recognizer is moved out of `transcribe_override_recognizer` into `create_recognizer_for_override`, to be called once during setup; the lines are the official sample's.

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.protobuf.field_mask_pb2 import FieldMask

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")


def create_recognizer_for_override(recognizer_id: str) -> cloud_speech.Recognizer:
    # Instantiates a client
    client = SpeechClient()

    request = cloud_speech.CreateRecognizerRequest(
        parent=f"projects/{PROJECT_ID}/locations/global",
        recognizer_id=recognizer_id,
        recognizer=cloud_speech.Recognizer(
            default_recognition_config=cloud_speech.RecognitionConfig(
                auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
                language_codes=["en-US"],
                model="latest_long",
                features=cloud_speech.RecognitionFeatures(
                    enable_automatic_punctuation=True,
                    enable_word_time_offsets=True,
                ),
            ),
        ),
    )

    operation = client.create_recognizer(request=request)
    recognizer = operation.result()

    print("Created Recognizer:", recognizer.name)
    return recognizer


def transcribe_override_recognizer(
    audio_file: str,
    recognizer_id: str,
) -> cloud_speech.RecognizeResponse:
    """Transcribe an audio file using an existing recognizer with overridden settings for the recognition request.
    Args:
        audio_file (str): Path to the local audio file to be transcribed.
            Example: "resources/audio.wav"
        recognizer_id (str): The unique ID of the recognizer to be used for transcription.
    Returns:
        cloud_speech.RecognizeResponse: The response containing the transcription results.
    """
    # Instantiates a client
    client = SpeechClient()

    # Reads a file as bytes
    with open(audio_file, "rb") as f:
        audio_content = f.read()

    request = cloud_speech.RecognizeRequest(
        recognizer=f"projects/{PROJECT_ID}/locations/global/recognizers/{recognizer_id}",
        config=cloud_speech.RecognitionConfig(
            features=cloud_speech.RecognitionFeatures(
                enable_word_time_offsets=False,
            ),
        ),
        config_mask=FieldMask(paths=["features.enable_word_time_offsets"]),
        content=audio_content,
    )

    # Transcribes the audio into text
    response = client.recognize(request=request)

    for result in response.results:
        print(f"Transcript: {result.alternatives[0].transcript}")

    return response

```

## Notes

- Recognizers are configurable, reusable recognition configurations; creating recognizers with frequently used recognition configuration helps to simplify and reduce the size of recognition requests.
- The core element of a recognizer is its default configuration (`default_recognition_config`): the configuration for every recognition request that this recognizer performs. You can override this default per request; the override sample sends `config` together with `config_mask=FieldMask(paths=["features.enable_word_time_offsets"])`.
- Corrected from the official docs: the official `transcribe_override_recognizer`, whose docstring says "Transcribe an audio file using an existing recognizer with overridden settings for the recognition request.", first runs `request = cloud_speech.CreateRecognizerRequest(...)`, `operation = client.create_recognizer(request=request)` and `recognizer = operation.result()` with the same `recognizer_id`, then sends the `RecognizeRequest`. Called again with that `recognizer_id`, it fails at `create_recognizer` because a recognizer with that ID already exists, and never sends the overriding request. The sample above moves these lines into `create_recognizer_for_override` (call it once during setup), so `transcribe_override_recognizer` sends only the `RecognizeRequest` with `config` and `config_mask` to the existing recognizer.
- Recognizers can be used to enable features in recognition, such as automatic punctuation (https://docs.cloud.google.com/speech-to-text/docs/automatic-punctuation) or profanity filtering (https://docs.cloud.google.com/speech-to-text/docs/profanity-filter).
- The source's "use an existing recognizer" sample (`transcribe_reuse_recognizer`) sends `RecognizeRequest(recognizer=f"projects/{PROJECT_ID}/locations/global/recognizers/{recognizer_id}", content=audio_content)` without a `config`; it is omitted for length (the override sample above also sends requests to the created recognizer).
- Reuse recognizers as often as possible. Creating one for each request dramatically increases latency and consumes resource quotas (https://docs.cloud.google.com/speech-to-text/quotas). Create them infrequently during integration and setup. The source states samples across the documentation repeatedly illustrate creating recognizers, but you should create them infrequently and reuse them often.
- Source inconsistency: the source prose says the override example disables automatic punctuation for the request, but the code overrides only `features.enable_word_time_offsets` (set to `False`) through the field mask.
- Recognizers are optional in recognition requests: to make a request without a recognizer, use the recognizer resource ID `_` in the location you are making a request (`projects/{PROJECT_ID}/locations/global/recognizers/_`). The source's example (`quickstart_v2`) sends `RecognitionConfig(auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(), language_codes=["en-US"], model="long")` with `content`.
- The source also shows an "enable features in a recognizer" sample whose code reads `audio_file` although only `PROJECT_ID` and `recognizer_id` appear (commented out) in its `TODO(developer)` lines; it is left out here (the override sample above creates a recognizer with automatic punctuation enabled).
- Source: https://docs.cloud.google.com/speech-to-text/docs/recognizers (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [sync-recognize.md](./sync-recognize.md)
- [batch-recognize.md](./batch-recognize.md)
- [streaming-recognize.md](./streaming-recognize.md)
- [overview.md](./overview.md)
