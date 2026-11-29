---
source: https://docs.cloud.google.com/speech-to-text/docs/streaming-recognize
---

# Streaming Speech Recognition

Streaming speech recognition lets you stream audio to Speech-to-Text and receive speech recognition results in real time as the audio is processed. It is available through gRPC only.

## Signature / Usage

### Stream a local file (Python, Speech-to-Text v2)

Adapted (not in the official docs): the client uses the `us-speech.googleapis.com` endpoint and the recognizer the `us` location, because `chirp_3` is not available on the `global` endpoint; the audio is split into fixed 4096-byte chunks so that each message stays under the 25 KB stream limit.

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech as cloud_speech_types
from google.api_core.client_options import ClientOptions

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")

def transcribe_streaming_v2(
    stream_file: str,
) -> cloud_speech_types.StreamingRecognizeResponse:
    """Transcribes audio from an audio file stream using Google Cloud Speech-to-Text API.
    Args:
        stream_file (str): Path to the local audio file to be transcribed.
            Example: "resources/audio.wav"
    Returns:
        list[cloud_speech_types.StreamingRecognizeResponse]: A list of objects.
            Each response includes the transcription results for the corresponding audio segment.
    """
    # Instantiates a client
    REGION = "us"
    client = SpeechClient(
        client_options=ClientOptions(
            api_endpoint=f"{REGION}-speech.googleapis.com",
        )
    )

    # Reads a file as bytes
    with open(stream_file, "rb") as f:
        audio_content = f.read()

    # In practice, stream should be a generator yielding chunks of audio data
    chunk_length = 4096
    stream = [
        audio_content[start : start + chunk_length]
        for start in range(0, len(audio_content), chunk_length)
    ]
    audio_requests = (
        cloud_speech_types.StreamingRecognizeRequest(audio=audio) for audio in stream
    )

    recognition_config = cloud_speech_types.RecognitionConfig(
        auto_decoding_config=cloud_speech_types.AutoDetectDecodingConfig(),
        language_codes=["en-US"],
        model="chirp_3",
    )
    streaming_config = cloud_speech_types.StreamingRecognitionConfig(
        config=recognition_config
    )
    config_request = cloud_speech_types.StreamingRecognizeRequest(
        recognizer=f"projects/{PROJECT_ID}/locations/{REGION}/recognizers/_",
        streaming_config=streaming_config,
    )

    def requests(config: cloud_speech_types.RecognitionConfig, audio: list) -> list:
        yield config
        yield from audio

    # Transcribes the audio into text
    responses_iterator = client.streaming_recognize(
        requests=requests(config_request, audio_requests)
    )
    responses = []
    for response in responses_iterator:
        responses.append(response)
        for result in response.results:
            print(f"Transcript: {result.alternatives[0].transcript}")

    return responses
```

## Notes

- Corrected from the official docs: the streaming sample create the client with `SpeechClient()` and use `locations/global` in the recognizer with `model="chirp_3"`, but the Chirp 3 page says "The `chirp_3` model requires a regional or multi-regional API endpoint, such as `us-speech.googleapis.com`. It isn't available on the `global` endpoint." (https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3, retrieved 2026-11-28). The samples above set `api_endpoint` and the `us` location in the same way as the Chirp 3 page's samples.
- There is a 25 KB limit on audio sent in the requests of a stream. This limit applies to both the initial `StreamingRecognize` request and the size of each individual message in the stream; exceeding it throws an error.
- Corrected from the official docs: the sample sets `chunk_length = len(audio_content) // 5`, which splits the file into five chunks whose size grows with the file, so any file larger than about 125 KB sends audio messages over the 25 KB limit stated on the same page (for example, 10 seconds of 16 kHz, 16-bit mono LINEAR16 audio is about 320 KB, or about 64 KB per chunk). The sample above uses a fixed `chunk_length = 4096`, the chunk size of the `f.read(4096)` streaming sample on the Chirp 3 page (https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3, retrieved 2026-11-28), which is also below the 15360-byte limit of [voice-activity-events.md](./voice-activity-events.md). The comment in the sample says that in practice the stream should be a generator yielding chunks of audio data. The first request carries `recognizer` and `streaming_config`, the following requests carry `audio`.
- The source recommends [synchronous recognition](./sync-recognize.md) rather than streaming a local audio file.
- [voice-activity-events.md](./voice-activity-events.md) states a different audio chunk size limit (15360 bytes per request) in its own context.
- Client libraries use Application Default Credentials (`gcloud auth application-default login` in a local shell); ADC belongs to `gcp-foundation`.
- Source: https://docs.cloud.google.com/speech-to-text/docs/streaming-recognize (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [sync-recognize.md](./sync-recognize.md)
- [batch-recognize.md](./batch-recognize.md)
- [voice-activity-events.md](./voice-activity-events.md)
- [best-practices.md](./best-practices.md)
