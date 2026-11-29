---
source: https://docs.cloud.google.com/speech-to-text/docs/multi-channel
---

# Multi-Channel Recognition

Speech-to-Text can transcribe audio files with more than one channel, for all supported audio encodings, up to eight channels. Results label each alternative with the `channel_tag` field.

## Signature / Usage

### Synchronous recognition on a multichannel file (Python, Speech-to-Text v2)

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech

PROJECT_ID = os.environ["GOOGLE_CLOUD_PROJECT"]


def transcribe_multichannel_v2(
    audio_file: str,
) -> cloud_speech.RecognizeResponse:
    """Transcribe the given audio file synchronously with multichannel.
    Args:
        audio_file (str): Path to the local audio file to be transcribed.
            Example: "resources/two_channel_16k.wav"
    Returns:
        cloud_speech.RecognizeResponse: The full response object which includes the transcription results.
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
            multi_channel_mode=cloud_speech.RecognitionFeatures.MultiChannelMode.SEPARATE_RECOGNITION_PER_CHANNEL,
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
        print(f"Channel tag: {result.channel_tag}")

    return response

```

## Notes

- Multi-channel recognition is available for all audio encodings supported by Speech-to-Text, for up to eight channels.
- With `AutoDetectDecodingConfig` you don't have to specify how many audio channels the file has; it's automatically determined. You must specify the audio channel count when using `ExplicitDecodingConfig`.
- The response labels the alternatives for each result with the `channel_tag` field; the sample sets `features.multi_channel_mode` to `SEPARATE_RECOGNITION_PER_CHANNEL`.
- Processing multiple channels affects billing; see https://docs.cloud.google.com/speech-to-text/pricing and https://docs.cloud.google.com/speech-to-text/quotas.
- Audio of two people on a phone call might contain two channels, each line recorded separately.
- Client libraries use Application Default Credentials (`gcloud auth application-default login` in a local shell); ADC belongs to `gcp-foundation`.
- Source: https://docs.cloud.google.com/speech-to-text/docs/multi-channel (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [multiple-voices.md](./multiple-voices.md)
- [best-practices.md](./best-practices.md)
- [sync-recognize.md](./sync-recognize.md)
