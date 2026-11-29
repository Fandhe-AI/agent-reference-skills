---
source: https://docs.cloud.google.com/speech-to-text/docs/overview
---

# Speech-to-Text Recognition Overview

Cloud Speech-to-Text is an API that lets you integrate Google's speech recognition technologies into your applications. It has three recognition methods (synchronous, asynchronous / batch, streaming). Requests contain configuration parameters and audio data, and can optionally name a recognizer, a stored and reusable recognition configuration.

## Signature / Usage

### Pass audio by Cloud Storage URI

Pass a `uri` parameter within the request's `audio_source` field, pointing to an audio file (binary, not Base64) in Cloud Storage in the following form:

```text
gs://bucket-name/path/to/audio/file
```

Speech-to-Text uses a service account to access your files in Cloud Storage. By default, the service account has access to Cloud Storage files in the same project. The service account email address is:

```text
service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com
```

To transcribe Cloud Storage files in another project, give this service account the Speech-to-Text Service Agent role in the other project:

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com \
    --role=roles/speech.serviceAgent
```

Or give the service account access to a specific Cloud Storage bucket:

```bash
gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
    --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com \
    --role=roles/storage.admin
```

### Embedded audio

Pass a `content` parameter within the request's `audio_source` field. In gRPC the audio must be compatible with Proto3 serialization and provided as binary data. In REST the audio must be compatible with JSON serialization and first be Base64-encoded (see https://docs.cloud.google.com/speech-to-text/docs/base64-encoding). With a Google Cloud client library you generally write the binary (or Base64-encoded) data directly into the `content` field.

## Notes

- Synchronous recognition (REST and gRPC) sends audio data to the API, performs recognition on that data, and returns results after all audio has been processed; synchronous requests process audio data of 1 minute or less.
- Asynchronous recognition (REST and gRPC) initiates a long-running operation that you can periodically poll for recognition results; use it for audio data of any duration up to 480 minutes.
- Streaming recognition (gRPC only) performs recognition on audio data provided within a gRPC bi-directional stream, for real-time purposes such as capturing live audio from a microphone; it provides interim results as audio is captured.
- Responses: `SpeechRecognitionResult` messages for synchronous and batch requests (the RPC response contains a list of results in contiguous order), `StreamingRecognitionResult` messages for streaming requests (all results marked as `is_final` appear in contiguous order).
- Each result in a successful synchronous response can contain one or more `alternatives` (if `max_alternatives` is greater than `1`); the first alternative is always the best (most likely) one. Setting `max_alternatives` higher than `1` does not imply or guarantee that multiple alternatives are returned.
- Each alternative contains a `transcript` with the recognized text. The source says "When you receive sequential alternatives, concatenate these transcriptions.": build the full transcript from the results in order, taking the best alternative of each result (`result.alternatives[0].transcript` for each entry of `results`). Do not concatenate the alternatives of one result: they are different hypotheses for the same audio.
- `confidence` is an estimate between 0.0 and 1.0, calculated by aggregating the "likelihood" values assigned to each word; it is typically provided only for the top hypothesis and only for results where `is_final=true`.
- Sample rate: capture at 16000 Hz if you have a choice; lower values can impair accuracy and higher levels have no appreciable effect. Audio already recorded at another rate (for example 8000 Hz legacy telephony) should be sent at its original sample rate, not resampled to 16000 Hz.
- Audio metadata is deduced from the file header for most files; for headerless audio specify it explicitly in the recognition config (see [encoding.md](./encoding.md)).
- Set the language in `languageCode` with a BCP-47 identifier; feature availability per language is on https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages.
- If the API cannot recognize speech, `results` contains no items; common causes are very poor-quality audio or language code, encoding or sample rate values that do not match the audio.
- Do not include `confidence` as a required field in your code: it may not be set in any of the results, and it may not be accurate. The top result can have a lower confidence than other alternatives.
- The `roles/storage.admin` binding in the source grants the Speech-to-Text service agent administrative access to that bucket and its objects; the source writes it this way. Try it in a disposable project first and scope it to a specific bucket as shown.
- Recognition features (automatic punctuation, word-level confidence) and model selection are described at https://docs.cloud.google.com/speech-to-text/docs/automatic-punctuation, https://docs.cloud.google.com/speech-to-text/docs/word-confidence and https://docs.cloud.google.com/speech-to-text/docs/transcription-model.
- Cloud Storage buckets and IAM in general belong to `gcp-storage` and `gcp-foundation`; client library patterns belong to `gcp-client-libraries`.
- Source: https://docs.cloud.google.com/speech-to-text/docs/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [sync-recognize.md](./sync-recognize.md)
- [batch-recognize.md](./batch-recognize.md)
- [streaming-recognize.md](./streaming-recognize.md)
- [recognizers.md](./recognizers.md)
- [encoding.md](./encoding.md)
