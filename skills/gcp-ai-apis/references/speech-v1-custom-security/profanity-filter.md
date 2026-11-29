---
source: https://docs.cloud.google.com/speech-to-text/docs/profanity-filter
---

# Profanity Filter

Speech-to-Text can detect profanity in audio and censor it in the transcript, returning only the first letter followed by asterisks (for example f\*\*\*). If the field is `false` or not set, no filtering is attempted.

## Signature / Usage

```python
from google.cloud import speech
from google.cloud.speech import RecognizeResponse


def sync_recognize_with_profanity_filter_gcs(audio_uri: str) -> RecognizeResponse:
    """Recognizes speech from an audio file in Cloud Storage and filters out profane language.
    Args:
        audio_uri (str): The Cloud Storage URI of the input audio, e.g., gs://[BUCKET]/[FILE]
    Returns:
        cloud_speech.RecognizeResponse: The full response object which includes the transcription results.
    """
    # Define the audio source
    audio = {"uri": audio_uri}

    client = speech.SpeechClient()
    config = speech.RecognitionConfig(
        encoding=speech.RecognitionConfig.AudioEncoding.FLAC,  # Audio format
        sample_rate_hertz=16000,
        language_code="en-US",
        # Enable profanity filter
        profanity_filter=True,
    )

    response = client.recognize(config=config, audio=audio)

    for result in response.results:
        alternative = result.alternatives[0]
        print(f"Transcript: {alternative.transcript}")

    return response.results

```

## Notes

- Source inconsistency: the page text says to set `profanityFilter=true` in the V2 `RecognitionFeatures`, but the Python sample passes `profanity_filter=True` directly to `speech.RecognitionConfig` together with `encoding`, `sample_rate_hertz` and `language_code`, which are fields of the V1 `RecognitionConfig` in the V1 Discovery document (`profanityFilter` is a V1 `RecognitionConfig` field there).
- The sample's docstring says it returns a `RecognizeResponse`, but the code returns `response.results`.
- To authenticate, the source says to set up Application Default Credentials.
- Source: https://docs.cloud.google.com/speech-to-text/docs/profanity-filter (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [automatic-punctuation.md](./automatic-punctuation.md)
- [speech-to-text-requests.md](./speech-to-text-requests.md)
