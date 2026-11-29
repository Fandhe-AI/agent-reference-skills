---
source: https://docs.cloud.google.com/speech-to-text/docs/batch-recognize
---

# Asynchronous (Batch) Speech Recognition

Batch speech recognition starts a long-running audio processing operation for audio longer than 60 seconds, up to 480 minutes (8 hours). Models can have lower limits: the samples on this page use `chirp_3`, whose `Speech.BatchRecognize` support the Chirp 3 page describes as "good for long audio 1 minute to 1 hour in general, but up to 20 minutes with word-level timestamp enabled" (see [chirp-3.md](../speech-models-adaptation/chirp-3.md)). It transcribes only audio stored in Cloud Storage; output is returned inline (single-file requests) or written to Cloud Storage. The request returns an `Operation` you poll for completion.

## Signature / Usage

### Write results to Cloud Storage

The file written to Cloud Storage is a `BatchRecognizeResults` message in JSON format.

Adapted (not in the official docs): the client uses the `us-speech.googleapis.com` endpoint and the recognizer the `us` location, because `chirp_3` is not available on the `global` endpoint.

```python
import os

import re

from google.cloud import storage
from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.api_core.client_options import ClientOptions

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")

def transcribe_batch_gcs_input_gcs_output_v2(
    audio_uri: str,
    gcs_output_path: str,
) -> cloud_speech.BatchRecognizeResults:
    """Transcribes audio from a Google Cloud Storage URI using the Google Cloud Speech-to-Text API.
    The transcription results are stored in another Google Cloud Storage bucket.
    Args:
        audio_uri (str): The Google Cloud Storage URI of the input audio file.
            E.g., gs://[BUCKET]/[FILE]
        gcs_output_path (str): The Google Cloud Storage bucket URI where the output transcript will be stored.
            E.g., gs://[BUCKET]
    Returns:
        cloud_speech.BatchRecognizeResults: The response containing the URI of the transcription results.
    """
    # Instantiates a client
    REGION = "us"
    client = SpeechClient(
        client_options=ClientOptions(
            api_endpoint=f"{REGION}-speech.googleapis.com",
        )
    )

    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=["en-US"],
        model="chirp_3",
    )

    file_metadata = cloud_speech.BatchRecognizeFileMetadata(uri=audio_uri)

    request = cloud_speech.BatchRecognizeRequest(
        recognizer=f"projects/{PROJECT_ID}/locations/{REGION}/recognizers/_",
        config=config,
        files=[file_metadata],
        recognition_output_config=cloud_speech.RecognitionOutputConfig(
            gcs_output_config=cloud_speech.GcsOutputConfig(
                uri=gcs_output_path,
            ),
        ),
    )

    # Transcribes the audio into text
    operation = client.batch_recognize(request=request)

    print("Waiting for operation to complete...")
    response = operation.result(timeout=120)

    file_results = response.results[audio_uri]

    print(f"Operation finished. Fetching results from {file_results.uri}...")
    output_bucket, output_object = re.match(
        r"gs://([^/]+)/(.*)", file_results.uri
    ).group(1, 2)

    # Instantiates a Cloud Storage client
    storage_client = storage.Client()

    # Fetch results from Cloud Storage
    bucket = storage_client.bucket(output_bucket)
    blob = bucket.blob(output_object)
    results_bytes = blob.download_as_bytes()
    batch_recognize_results = cloud_speech.BatchRecognizeResults.from_json(
        results_bytes, ignore_unknown_fields=True
    )

    for result in batch_recognize_results.results:
        print(f"Transcript: {result.alternatives[0].transcript}")

    return batch_recognize_results
```

## Notes

- Corrected from the official docs: the batch sample create the client with `SpeechClient()` and use `locations/global` in the recognizer with `model="chirp_3"`, but the Chirp 3 page says "The `chirp_3` model requires a regional or multi-regional API endpoint, such as `us-speech.googleapis.com`. It isn't available on the `global` endpoint." (https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3, retrieved 2026-11-28). The samples above set `api_endpoint` and the `us` location in the same way as the Chirp 3 page's samples.
- The transcription output can be provided inline in the response (for single-file batch recognition requests) or written to Cloud Storage. The source's inline sample (`transcribe_batch_gcs_input_inline_output_v2`) uses `recognition_output_config=cloud_speech.RecognitionOutputConfig(inline_response_config=cloud_speech.InlineOutputConfig())` and reads `response.results[audio_uri].transcript`; it is omitted here because the rest of it repeats the sample above.
- The source also shows a multiple-files sample (several `BatchRecognizeFileMetadata` entries in `files` with `gcs_output_config`) and a dynamic-batching sample (`processing_strategy=cloud_speech.BatchRecognizeRequest.ProcessingStrategy.DYNAMIC_BATCHING`); they are not repeated here. Dynamic batching enables lower cost transcription for higher latency and is only available for batch recognition.
- Batch recognition by default uses the same recognition configuration for each file in the request; configuration can be overridden per file with the `config` field in `BatchRecognizeFileMetadata`.
- The batch recognition request returns an `Operation`; the sample above waits with `operation.result(timeout=120)`. You can poll the operation to know when it is complete and transcripts are available: https://docs.cloud.google.com/speech-to-text/docs/operations
- Speech-to-Text accesses input files via `service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com`, which by default has access to Cloud Storage files in the same project; for another project grant `roles/speech.serviceAgent` or bucket access (commands in [overview.md](./overview.md), which also notes what the source's `roles/storage.admin` binding opens).
- For shorter audio, synchronous speech recognition is faster and simpler: see [sync-recognize.md](./sync-recognize.md). An example of overriding recognition features is in https://docs.cloud.google.com/speech-to-text/docs/recognizers#override.
- Output buckets and Cloud Storage access belong to `gcp-storage`; ADC to `gcp-foundation`.
- Source: https://docs.cloud.google.com/speech-to-text/docs/batch-recognize (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [sync-recognize.md](./sync-recognize.md)
- [streaming-recognize.md](./streaming-recognize.md)
- [recognizers.md](./recognizers.md)
