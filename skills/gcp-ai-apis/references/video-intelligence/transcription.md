---
source: https://docs.cloud.google.com/video-intelligence/docs/transcription
---

# Speech transcription (SPEECH_TRANSCRIPTION)

The Video Intelligence API transcribes speech to text from supported video files. There are two supported models, "default" and "video". The request uses the `SPEECH_TRANSCRIPTION` feature with a `speechTranscriptionConfig` in `videoContext`.

## Signature / Usage

### Send the process request (REST)

`INPUT_URI` is a Cloud Storage object that starts with `gs://` (for example `"inputUri": "gs://cloud-videointelligence-demo/assistant.mp4"`). `LANGUAGE_CODE` is optional; see the Speech-to-Text supported languages.

```json
{
"inputUri": "INPUT_URI",
  "features": ["SPEECH_TRANSCRIPTION"],
  "videoContext": {
    "speechTranscriptionConfig": {
      "languageCode": "LANGUAGE_CODE",
      "enableAutomaticPunctuation": true,
      "filterProfanity": true
    }
  }
}
```

Save the body as `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://videointelligence.googleapis.com/v1/videos:annotate"
```

The response is the operation name:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID"
}
```

### Get the results

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER" \
     "https://videointelligence.googleapis.com/v1/OPERATION_NAME"
```

The response contains the operation's `metadata` (`AnnotateVideoProgress`), `"done": true` when complete, and `response.annotationResults[].speechTranscriptions[].alternatives[]` with `transcript`, `confidence` and `words[]` (`startTime`, `endTime`, `word`).

### Python (Cloud Storage file)

The source's sample uses `path` (the `gs://` URI of the video) without defining it.

```python
"""Transcribe speech from a video stored on GCS."""
from google.cloud import videointelligence

video_client = videointelligence.VideoIntelligenceServiceClient()
features = [videointelligence.Feature.SPEECH_TRANSCRIPTION]

config = videointelligence.SpeechTranscriptionConfig(
    language_code="en-US", enable_automatic_punctuation=True
)
video_context = videointelligence.VideoContext(speech_transcription_config=config)

operation = video_client.annotate_video(
    request={
        "features": features,
        "input_uri": path,
        "video_context": video_context,
    }
)

print("\nProcessing video for speech transcription.")

result = operation.result(timeout=600)

# There is only one annotation_result since only
# one video is processed.
annotation_results = result.annotation_results[0]
for speech_transcription in annotation_results.speech_transcriptions:
    # The number of alternatives for each transcription is limited by
    # SpeechTranscriptionConfig.max_alternatives.
    # Each alternative is a different possible transcription
    # and has its own confidence score.
    for alternative in speech_transcription.alternatives:
        print("Alternative level information:")

        print("Transcript: {}".format(alternative.transcript))
        print("Confidence: {}\n".format(alternative.confidence))

        print("Word level information:")
        for word_info in alternative.words:
            word = word_info.word
            start_time = word_info.start_time
            end_time = word_info.end_time
            print(
                "\t{}s - {}s: {}".format(
                    start_time.seconds + start_time.microseconds * 1e-6,
                    end_time.seconds + end_time.microseconds * 1e-6,
                    word,
                )
            )
```

## Notes

- Source: https://docs.cloud.google.com/video-intelligence/docs/transcription (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Caution (from the source): "VPC Service Controls egress restrictions are not enforced on the `outputUri` of `videos:annotate` requests. The service can write transcription results to a Cloud Storage bucket outside of your service perimeter."
- The `done` field is only returned when its value is `true`; it is not included in responses for operations that have not completed.
- If the output Cloud Storage URI is provided by the user, the annotation is stored there; the source shows `gcloud storage cp gcs_uri gs://my-bucket` to copy an annotation to another bucket.
- The REST request body keeps the source's odd indentation of `"inputUri"`; it is valid JSON.
- The example request sets `videoContext.speechTranscriptionConfig` with `languageCode` (optional; see the Speech-to-Text supported languages), `enableAutomaticPunctuation` and `filterProfanity`. The Python sample notes that the number of alternatives for each transcription is limited by `SpeechTranscriptionConfig.max_alternatives`, and that each alternative has its own confidence score.
- The source's sample result JSON ends with an `...` elision; it is not repeated here.
- VPC Service Controls is covered by the `gcp-security` skill.
- Supported file formats: see https://docs.cloud.google.com/video-intelligence/docs/supported-formats
- The source also shows PowerShell, Go, Java and Node.js samples, and links for C#, PHP and Ruby.

## Related

- [long-running-operations.md](./long-running-operations.md)
- [analyze-labels.md](./analyze-labels.md)
