---
source: https://docs.cloud.google.com/video-intelligence/docs/long-running-operations
---

# Long-running operations (get status, cancel)

Some Video Intelligence API methods, such as `videos:annotate`, return a long-running operation. These methods are asynchronous, and the operation may not be completed when the method returns. Use the operation name to get its status or to cancel it.

## Signature / Usage

### Get an operation status

`OPERATION_NAME` is the `name` field returned by the API, in the format `projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID`.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER" \
     "https://videointelligence.googleapis.com/v1/OPERATION_NAME"
```

Sample response (the source ends `annotationResults` with an `...` elision):

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.videointelligence.v1p3beta1.AnnotateVideoProgress",
    "annotationProgress": [
      {
        "inputUri": "INPUT_URI",
        "progressPercent": 100,
        "startTime": "2020-05-12T19:36:09.110351Z",
        "updateTime": "2020-05-12T19:36:17.519069Z"
      }
    ]
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.videointelligence.v1p3beta1.AnnotateVideoResponse",
    "annotationResults": [
      {
        ...
      }
    ]
  }
}
```

### Cancel an operation

Cancellation is not guaranteed to succeed. `OPERATION_ID` is provided in the response when the operation started (for example `3326639765503758657` from `projects/754177431483/locations/us-west1/operations/3326639765503758657`).

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://videointelligence.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID:cancel"
```

A successful cancel returns a 2xx status code and an empty response.

## Notes

- Source: https://docs.cloud.google.com/video-intelligence/docs/long-running-operations (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The Video Intelligence API does not support the `PageToken` or `pageSize` parameters.
- If no region is specified, a region is determined based on the video file location.
- `OPERATION_NAME` parts: `PROJECT_NUMBER` is the number of your Google Cloud project, `LOCATION_ID` is the cloud region where annotation took place (for example `us-east1`, `us-west1`, `europe-west1`, `asia-east1`), and `OPERATION_ID` is the ID of the long-running operation.
- Supported cloud regions for annotation (cancel instructions): `us-east1`, `us-west1`, `europe-west1`, `asia-east1`.
- The sample response's `@type` values name `google.cloud.videointelligence.v1p3beta1` messages although the request URL uses `/v1/`; the source does not explain this, and the sample is kept as written.
- Source inconsistency: the cancel instructions describe `PROJECT_NUMBER` as "your GCP project ID" while the URL and the get-status instructions call it the project number.
- When using the Web UI, status is shown in the Status column of the list page.
- The source also shows PowerShell variants of both requests.

## Related

- [annotate-video-command-line.md](./annotate-video-command-line.md)
- [transcription.md](./transcription.md)
