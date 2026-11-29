---
source: https://docs.cloud.google.com/speech-to-text/docs/multiple-voices
---

# Speaker Diarization (Multiple Voices)

Speaker diarization detects when speakers change and labels by number the individual voices detected in the audio. Each word in the result is tagged with a number assigned to a speaker; words by the same speaker bear the same number.

## Signature / Usage

### REST (Speech-to-Text v2, local request body with a Cloud Storage URI)

Set `diarizationConfig` in the request `features`. Refer to the `speech:recognize` endpoint (https://docs.cloud.google.com/speech-to-text/docs/reference/rest/v2/projects.locations.recognizers/recognize).

Adapted (not in the official docs): removed the trailing comma after `diarizationConfig` so the request body is valid JSON.

```bash
curl -s -H "Content-Type: application/json" \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    https://speech.googleapis.com/v2/projects/{project}/locations/{location}/recognizers/{recognizer}:recognize \
    --data '{
    "config": {
        "features": {
            "diarizationConfig": {
              "minSpeakerCount": 2,
              "maxSpeakerCount": 2
            }
        }
    },
    "uri": "gs://cloud-samples-tests/speech/commercial_mono.wav"
}' > speaker-diarization.txt
```

### Python (`speech_v1p1beta1`)

The source block ends with `return result` outside any function; the copy below stops before that line.

```python
from google.cloud import speech_v1p1beta1 as speech

client = speech.SpeechClient()

speech_file = "resources/commercial_mono.wav"

with open(speech_file, "rb") as audio_file:
    content = audio_file.read()

audio = speech.RecognitionAudio(content=content)

diarization_config = speech.SpeakerDiarizationConfig(
    enable_speaker_diarization=True,
    min_speaker_count=2,
    max_speaker_count=10,
)

config = speech.RecognitionConfig(
    encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
    sample_rate_hertz=8000,
    language_code="en-US",
    diarization_config=diarization_config,
)

print("Waiting for operation to complete...")
response = client.recognize(config=config, audio=audio)

# The transcript within each result is separate and sequential per result.
# However, the words list within an alternative includes all the words
# from all the results thus far. Thus, to get all the words with speaker
# tags, you only have to take the words list from the last result:
result = response.results[-1]

words_info = result.alternatives[0].words

# Printing out the output:
for word_info in words_info:
    print(f"word: '{word_info.word}', speaker_tag: {word_info.speaker_tag}")
```

## Notes

- To enable speaker diarization, set the `diarization_config` field in `RecognitionFeatures` (`diarizationConfig` in the REST body). You must set the `min_speaker_count` and `max_speaker_count` values according to how many speakers you expect in the transcript.
- If the request is successful, the server returns a `200 OK` HTTP status code and the response in JSON format, saved to `speaker-diarization.txt`; the source's example response (each word with `startOffset`, `endOffset`, `word` and `speakerLabel`, plus `languageCode` per result) is omitted for length. In the v2 REST response each word carries `speakerLabel`; the v1p1beta1 Python sample sets `enable_speaker_diarization=True` in `SpeakerDiarizationConfig` and reads `speaker_tag` per word.
- The source says "Cloud STT supports speaker diarization for all speech recognition methods: `speech:recognize` and Streaming." Check the language support page (https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages) for feature availability per language and model.
- Source inconsistency: the Chirp 3 page lists speaker diarization as "Available in `Speech.Recognize` and `Speech.BatchRecognize`." and diarization does not work in `StreamingRecognize` with `chirp_3` ([chirp-3.md](../speech-models-adaptation/chirp-3.md); https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3, retrieved 2026-11-28). The streaming example in [streaming-recognize.md](./streaming-recognize.md) uses `chirp_3`, so use `Recognize` or `BatchRecognize` for diarization with that model.
- With diarization, each result includes the words from the previous result (running aggregate); the `words` array in the final result gives the complete diarized transcription.
- Version mix in the source: the REST sample is Speech-to-Text v2 (`speakerLabel`), the Python sample uses `speech_v1p1beta1` (`speaker_tag`, `max_speaker_count=10`), and the Go sample (v1, `speechpb`) is not reproduced here. The source also shows the REST host `speech.googleapis.com` with a `{location}` placeholder as written.
- Corrected from the official docs: in the REST request body the `diarizationConfig` object is closed with `},` immediately before the closing `}` of `features` (a trailing comma, invalid JSON); the comma was removed.
- The Python block in the source ends with `return result` at module level (outside any function); the excerpt above stops before that line.
- The REST sample's `{project}`, `{location}` and `{recognizer}` placeholders are kept as the source writes them.
- Source: https://docs.cloud.google.com/speech-to-text/docs/multiple-voices (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [multi-channel.md](./multi-channel.md)
- [sync-recognize.md](./sync-recognize.md)
- [streaming-recognize.md](./streaming-recognize.md)
