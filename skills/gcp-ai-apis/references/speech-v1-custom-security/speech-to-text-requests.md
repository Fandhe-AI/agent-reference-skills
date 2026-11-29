---
source: https://docs.cloud.google.com/speech-to-text/docs/v1/speech-to-text-requests
---

# Speech-to-Text V1 Requests and Responses

Guide to the Cloud Speech-to-Text V1 request types (synchronous, asynchronous, streaming), how to build requests with `RecognitionConfig` and audio, and how to read responses. All users can send up to 60 minutes of audio each month for free; beyond that cost is incurred (see the pricing page).

## Signature / Usage

### Synchronous request (REST)

Adapted (not in the official docs): removed the trailing comma after `"languageCode": "en-US"` so the JSON is valid.

```json
{
    "config": {
        "encoding": "LINEAR16",
        "sampleRateHertz": 16000,
        "languageCode": "en-US"
    },
    "audio": {
        "uri": "gs://*bucket-name*/*path_to_audio_file*"
    }
}
```

### Word time offsets

```json
{
"config": {
  "languageCode": "en-US",
  "enableWordTimeOffsets": true
  },
"audio":{
  "uri":"gs://gcs-test-data/gettysburg.flac"
  }
}
```

### Audio by Cloud Storage URI (fragment)

```text
...
    "audio": {
        "uri":"gs://cloud-samples-tests/speech/brooklyn.flac"
    }
...
```

### Synchronous response

```json
{
  "results": [
    {
      "alternatives": [
        {
          "confidence": 0.98267895,
          "transcript": "how old is the Brooklyn Bridge"
        }
      ]
    }
  ]
}
```

### Asynchronous response while running

Adapted (not in the official docs): added the missing comma after the `@type` line so the JSON is valid.

```json
{
  "name": "*operation_name*",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.speech.v1.LongRunningRecognizeMetadata",
    "progressPercent": 34,
    "startTime": "2016-08-30T23:26:29.579144Z",
    "lastUpdateTime": "2016-08-30T23:26:29.826903Z"
  }
}
```

## Notes

- Request types: synchronous recognition (REST and gRPC) is limited to audio of 1 minute or less, is blocking, and typically processes 30 seconds of audio in 15 seconds on average (longer with poor audio quality). Asynchronous recognition (REST and gRPC, `LongRunningRecognize`) starts a Long-Running Operation and accepts audio of any duration up to 480 minutes. Streaming recognition is gRPC only and returns interim results while audio is captured.
- `RecognitionConfig` (the source's field list): `encoding` (required; prefer a lossless encoding such as FLAC or `LINEAR16`; optional for FLAC and WAV files whose header includes the encoding), `sampleRateHertz` (required; optional for FLAC and WAV files whose header includes the sample rate), `languageCode` (required; a BCP-47 identifier such as `en-US`), `maxAlternatives` (optional, defaults to `1`; alternatives are returned only if the recognizer determines them to be of sufficient quality), `profanityFilter` (optional; filtered words keep their first letter followed by asterisks; works on single words, not phrases), `speechContexts` (optional; an array of `SpeechContext` with sub-fields `boost` and `phrases`), `enableWordTimeOffsets` (start and end offsets per word in increments of 100ms, only for the first alternative, supported for `recognize`, `streamingrecognize` and `longrunningrecognize`) and `model` (see the transcription models list).
- Corrected from the official docs: the source's field list names the field `speechContext`, while the V1 Discovery document names the `RecognitionConfig` field `speechContexts` (an array of `SpeechContext` with `boost` and `phrases`); the list above uses `speechContexts`.
- `RecognitionAudio` contains either `content` (embedded audio, limited to 1 minute; Base64-encoded for REST, binary for gRPC) or `uri` (a Cloud Storage URI of the form `gs://bucket-name/path_to_audio_file`; the file must not be compressed, for example gzip). Reading the file needs proper access: publicly readable, readable by your service account, or readable by a user account with 3-legged OAuth.
- Sample rates between 8000 Hz and 48000 Hz are supported and must match the audio; a FLAC file must contain the sample rate in its header. Capture at 16000 Hz if you have a choice; lower values may impair accuracy and higher values have no appreciable effect. Do not resample existing audio (such as 8000 Hz telephony) to 16000 Hz; send it at its original sample rate.
- `StreamingRecognitionConfig`: `config` (required, a `RecognitionConfig`), `single_utterance` (optional, defaults to `false`; ends the request when speech is no longer detected, useful for voice commands) and `interim_results` (optional, defaults to `false`; temporary results have `is_final` set to `false`). The first `StreamingRecognizeRequest` must contain only the configuration; later requests carry consecutive frames of raw audio bytes.
- Streaming responses carry `speechEventType` (marks when a single utterance has been determined to be completed) and `results` with `alternatives` and `isFinal`; multiple `isFinal=true` results may be returned, but one is only guaranteed after the write stream is closed (half-close).
- `confidence` is between `0.0` and `1.0`, typically provided only for the top hypothesis and only for results where `is_final=true`. It is not guaranteed to be accurate or even set, so do not treat it as required. The top result may not have the highest confidence.
- An empty `results` list means no speech was recognized, commonly from poor audio or mismatched language code, encoding or sample rate.
- Over REST `done` may be absent when `false`; test both that `done` is present and `true`.
- Corrected from the official docs: the synchronous request example has a trailing comma after `"languageCode": "en-US",` before the closing brace of `config`.
- Corrected from the official docs: the running asynchronous operation example has no comma after `"@type": "type.googleapis.com/google.cloud.speech.v1.LongRunningRecognizeMetadata"`.
- The Cloud Storage URI fragment is in a `text` fence because the source's `json` block contains `...` elisions.
- Omitted because they are not valid JSON as printed (trailing commas, missing comma, `True`, `...` elisions): the word time offsets response example and the completed asynchronous operation response example.
- Omitted: the Python snippet that concatenates transcripts, because it uses `service_request` without defining it; the source says to concatenate sequential transcripts, taking the first alternative of each result.
- The `gs://*bucket-name*/*path_to_audio_file*` and `*operation_name*` placeholders contain literal asterisks as printed in the source.
- Source: https://docs.cloud.google.com/speech-to-text/docs/v1/speech-to-text-requests (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [migration.md](./migration.md)
- [troubleshooting.md](./troubleshooting.md)
- [word-confidence.md](./word-confidence.md)
