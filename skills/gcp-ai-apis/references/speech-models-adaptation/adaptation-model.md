---
source: https://docs.cloud.google.com/speech-to-text/docs/adaptation-model
---

# Improve Transcription Results with Model Adaptation (Speech-to-Text V2)

Model adaptation helps Speech-to-Text recognize specific words or phrases more frequently than other options (for example "weather" rather than "whether"). Pass words or phrases in a `PhraseSet` inside a `SpeechAdaptation` resource, use class tokens or a `CustomClass` for groups of related values, and optionally fine-tune the bias with boost. Typical uses: words that occur frequently in your audio (such as voice commands), expanding the vocabulary with rare proper names or domain words, and improving accuracy on noisy or unclear audio.

## Signature / Usage

### Inline `PhraseSet` with boost

Builds a `PhraseSet` with the phrases "fare" and "word" and adds it as an `inline_phrase_set` in a recognition request. The source example transcribes a recording of someone saying "The word is fare"; without adaptation Speech-to-Text identifies "fair".

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")


def adaptation_v2_inline_phrase_set(audio_file: str) -> cloud_speech.RecognizeResponse:
    """Enhances speech recognition accuracy using an inline phrase set.
    The inline custom phrase set helps the recognizer produce more accurate transcriptions for specific terms.
    Phrases are given a boost to increase their chances of being recognized correctly.
    Args:
        audio_file (str): Path to the local audio file to be transcribed.
    Returns:
        cloud_speech.RecognizeResponse: The full response object which includes the transcription results.
    """

    # Instantiates a client
    client = SpeechClient()

    # Reads a file as bytes
    with open(audio_file, "rb") as f:
        audio_content = f.read()

    # Build inline phrase set to produce a more accurate transcript
    phrase_set = cloud_speech.PhraseSet(
        phrases=[{"value": "fare", "boost": 10}, {"value": "word", "boost": 20}]
    )
    adaptation = cloud_speech.SpeechAdaptation(
        phrase_sets=[
            cloud_speech.SpeechAdaptation.AdaptationPhraseSet(
                inline_phrase_set=phrase_set
            )
        ]
    )
    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        adaptation=adaptation,
        language_codes=["en-US"],
        model="short",
    )

    # Prepare the request which includes specifying the recognizer, configuration, and the audio content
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

## Notes

- A single word in a `PhraseSet` increases the probability that Speech-to-Text recognizes it. A multi-word phrase makes Speech-to-Text more likely to recognize those words in sequence and also increases the probability of recognizing portions of the phrase, including individual words.
- Class tokens (for example `$ADDRESSNUM`) go in the `phrases` field of a `PhraseSet`, as standalone items or embedded in longer multi-word phrases. Class availability varies by transcription model and language. An invalid or malformed class token is ignored without triggering an error, but the rest of the phrase is still used for context.
- A `CustomClass` is composed of your own items (each a `ClassItem`); custom classes function in the same way as the pre-built class tokens, and a `phrase` can include both prebuilt class tokens and custom classes.
- Boost values must be a float value greater than 0; the practical maximum limit for boost values is 20. If you assign a boost value to a multi-word phrase, boost is applied to the entire phrase and only the entire phrase.
- Without boost, model adaptation has a relatively small effect, especially for one-word phrases. Higher boost can reduce false negatives but can also increase false positives. If boosting a multi-word phrase does not help, add the bigrams and longer n-grams that make up the phrase as additional `phrase` items with boost values.
- Embedding a class token in a longer phrase does not help for similar but non-identical audio ("I am at 123 Main Street"); also include the token by itself: `["my address is $ADDRESSNUM", "$ADDRESSNUM"]`.
- The `chirp_3` model uses prompt-based adaptation and ignores `boost` values; see [chirp-3.md](./chirp-3.md). Boost availability per language is on https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages
- Limits on the number and size of phrases: https://docs.cloud.google.com/speech-to-text/quotas . Supported class tokens: https://docs.cloud.google.com/speech-to-text/docs/class-tokens
- The source also shows three more Python samples, omitted for length: a persistent `PhraseSet` resource referenced in a recognition request, an inline `CustomClass` referenced within an `inline_phrase_set`, and a persistent `CustomClass` (`client.create_custom_class(...)`, awaited with `operation.result()`) referenced from a persistent `PhraseSet` through the phrase value `f"${{{custom_class.name}}}"` (`client.create_phrase_set(...)`, also awaited).
- Sample client authentication uses Application Default Credentials (`gcloud auth application-default login` in a local shell). See `gcp-foundation` for ADC in general.
- Source: https://docs.cloud.google.com/speech-to-text/docs/adaptation-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [chirp-3.md](./chirp-3.md)
- [chirp-2.md](./chirp-2.md)
- [transcription-model.md](./transcription-model.md)
