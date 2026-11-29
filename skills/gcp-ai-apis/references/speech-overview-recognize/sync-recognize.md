---
source: https://docs.cloud.google.com/speech-to-text/docs/sync-recognize
---

# Synchronous Speech Recognition

Synchronous speech recognition returns the recognized text for short audio (less than 60 seconds). Audio can be sent directly from a local file, or processed from a Cloud Storage bucket.

## Signature / Usage

### Local file (Python, Speech-to-Text v2)

Adapted (not in the official docs): the client uses the `us-speech.googleapis.com` endpoint and the recognizer the `us` location, because `chirp_3` is not available on the `global` endpoint.

```python

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.api_core.client_options import ClientOptions

# TODO(developer): Update and un-comment below line
# PROJECT_ID = "your-project-id"

# Instantiates a client
REGION = "us"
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

### Cloud Storage file (Python, Speech-to-Text v2)

Adapted (not in the official docs): the client uses the `us-speech.googleapis.com` endpoint and the recognizer the `us` location, because `chirp_3` is not available on the `global` endpoint.

```python
from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.api_core.client_options import ClientOptions

# Instantiates a client
REGION = "us"
client = SpeechClient(
    client_options=ClientOptions(
        api_endpoint=f"{REGION}-speech.googleapis.com",
    )
)

# TODO(developer): Update and un-comment below line
# PROJECT_ID = "your-project-id"

config = cloud_speech.RecognitionConfig(
    auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
    language_codes=["en-US"],
    model="chirp_3",
)

request = cloud_speech.RecognizeRequest(
    recognizer=f"projects/{PROJECT_ID}/locations/{REGION}/recognizers/_",
    config=config,
    uri="gs://cloud-samples-data/speech/audio.flac",  # URI of the audio file in Google Cloud Storage
)

# Transcribes the audio into text
response = client.recognize(request=request)

for result in response.results:
    print(f"Transcript: {result.alternatives[0].transcript}")

```

## Notes

- Corrected from the official docs: the local file and Cloud Storage samples create the client with `SpeechClient()` and use `locations/global` in the recognizer with `model="chirp_3"`, but the Chirp 3 page says "The `chirp_3` model requires a regional or multi-regional API endpoint, such as `us-speech.googleapis.com`. It isn't available on the `global` endpoint." (https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3, retrieved 2026-11-28). The samples above set `api_endpoint` and the `us` location in the same way as the Chirp 3 page's samples.
- There is a limit of 60 seconds, 10 MB, or both for all requests sent to the API using local audio files. Requests that exceed this duration, size, or both result in an error.
- `PROJECT_ID` is defined only after the `TODO(developer)` line in each sample is uncommented, as the source writes it.
- See https://docs.cloud.google.com/speech-to-text/quotas for limits on synchronous requests.
- Remote files: Speech-to-Text accesses Cloud Storage with the service account `service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com`, which by default has access to files in the same project. For files in another project, grant it `roles/speech.serviceAgent` there (commands in [overview.md](./overview.md)).
- Client libraries use Application Default Credentials; for a local shell run `gcloud auth application-default login` first (not needed in Cloud Shell). Install the client library first (https://docs.cloud.google.com/speech-to-text/docs/libraries).
- ADC and service accounts belong to `gcp-foundation`; Cloud Storage buckets to `gcp-storage`.
- The source's Python samples use Speech-to-Text v2 (`google.cloud.speech_v2`).
- Source: https://docs.cloud.google.com/speech-to-text/docs/sync-recognize (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [batch-recognize.md](./batch-recognize.md)
- [streaming-recognize.md](./streaming-recognize.md)
- [best-practices.md](./best-practices.md)
