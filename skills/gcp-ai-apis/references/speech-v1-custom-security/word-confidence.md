---
source: https://docs.cloud.google.com/speech-to-text/docs/word-confidence
---

# Word-Level Confidence

Preview. Besides the confidence level for a whole transcription (a number between 0.0 and 1.0), Speech-to-Text can return the confidence of each individual word in `WordInfo` details.

## Signature / Usage

### REST (V2 recognize)

```bash
curl -s -H "Content-Type: application/json" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    https://speech.googleapis.com/v2/projects/{project}/locations/global/recognizers/{recognizers}:recognize \
    --data '{
    "config": {
        "features": {
            "enableWordTimeOffsets": true,
            "enableWordConfidence": true
        }
    },
    "uri": "gs://cloud-samples-tests/speech/brooklyn.flac"
}' > word-level-confidence.txt
```

A successful request returns `200 OK` and JSON saved to `word-level-confidence.txt`:

```json
{
  "results": [
    {
      "alternatives": [
        {
          "transcript": "how old is the Brooklyn Bridge",
          "confidence": 0.98360395,
          "words": [
            {
              "startOffset": "0s",
              "endOffset": "0.300s",
              "word": "how",
              "confidence": 0.98762906
            },
            {
              "startOffset": "0.300s",
              "endOffset": "0.600s",
              "word": "old",
              "confidence": 0.96929157
            },
            {
              "startOffset": "0.600s",
              "endOffset": "0.800s",
              "word": "is",
              "confidence": 0.98271006
            },
            {
              "startOffset": "0.800s",
              "endOffset": "0.900s",
              "word": "the",
              "confidence": 0.98271006
            },
            {
              "startOffset": "0.900s",
              "endOffset": "1.100s",
              "word": "Brooklyn",
              "confidence": 0.98762906
            },
            {
              "startOffset": "1.100s",
              "endOffset": "1.500s",
              "word": "Bridge",
              "confidence": 0.98762906
            }
          ]
        }
      ],
      "languageCode": "en-us"
    }
  ]
}
```

### Python (local file, `speech_v1p1beta1`)

Adapted (not in the official docs): removed the final `return response.results` line, which is a `SyntaxError` outside a function.

```python
from google.cloud import speech_v1p1beta1 as speech

client = speech.SpeechClient()

speech_file = "resources/Google_Gnome.wav"

with open(speech_file, "rb") as audio_file:
    content = audio_file.read()

audio = speech.RecognitionAudio(content=content)

config = speech.RecognitionConfig(
    encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
    sample_rate_hertz=16000,
    language_code="en-US",
    enable_word_confidence=True,
)

response = client.recognize(config=config, audio=audio)

for i, result in enumerate(response.results):
    alternative = result.alternatives[0]
    print("-" * 20)
    print(f"First alternative of result {i}")
    print(f"Transcript: {alternative.transcript}")
    print(
        "First Word and Confidence: ({}, {})".format(
            alternative.words[0].word, alternative.words[0].confidence
        )
    )
```

## Notes

- Preview: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- REST (V2 `recognize`): set `enableWordConfidence` to `true` in `config.features` to get per-word `confidence` in `WordInfo`. The sample also sets `enableWordTimeOffsets`; the response example shows `startOffset` and `endOffset` for each word.
- Python: the sample sets `enable_word_confidence=True` in `RecognitionConfig` of the `speech_v1p1beta1` client module, as printed, while the REST sample uses the V2 endpoint.
- The REST path placeholders `{project}` and `{recognizers}` are as printed in the source; replace them with your project and recognizer ID.
- Corrected from the official docs: the source's Python sample ends with `return response.results` at module level, outside any function, which is a `SyntaxError`.
- Omitted: the whole-transcription confidence example and the illustrative per-word fragment (it has a `SOME NUMBER` placeholder and a `...` elision).
- Source: https://docs.cloud.google.com/speech-to-text/docs/word-confidence (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [speech-to-text-requests.md](./speech-to-text-requests.md)
- [automatic-punctuation.md](./automatic-punctuation.md)
