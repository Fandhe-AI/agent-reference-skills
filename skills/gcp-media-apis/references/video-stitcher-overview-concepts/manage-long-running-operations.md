---
source: https://docs.cloud.google.com/video-stitcher/docs/how-to/manage-long-running-operations
---

# Manage Long-Running Operations

Video Stitcher API methods that might take a long time (for example `projects.locations.liveConfigs.create`) return a Long-Running Operation (LRO) that tracks the processing job. Use the `projects.locations.operations` methods to get, list, cancel or delete LROs.

## Signature / Usage

### Get an operation

If the response contains `"done": false`, repeat the command until it contains `"done": true`. This can take a few minutes.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID"
```

Response (placeholders are unquoted in the source):

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.common.OperationMetadata",
    "createTime": CREATE_TIME,
    "endTime": END_TIME,
    "target": "projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID",
    "verb": "create",
    "cancelRequested": false,
    "apiVersion": "v1"
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.video.stitcher.v1.LiveConfig",
    "name": "projects/PROJECT_NUMBER/locations/LOCATION/liveConfigs/LIVE_CONFIG_ID",
    "sourceUri": "SOURCE_LIVESTREAM_URI",
    "adTagUri": "AD_TAG_URI",
    "state": "READY",
    "adTracking": "CLIENT",
    "defaultSlate": "projects/PROJECT_NUMBER/locations/LOCATION/slates/SLATE_ID",
    "stitchingPolicy": "CUT_CURRENT",
    "defaultAdBreakDuration": "30s"
  }
}
```

If the operation fails, an `error` object is returned:

```text
{
  "error": {
    "code": 404,
    "message": "got status code 403 when fetching playlist from URI \"https://example.com/manifest.m3u8\"",
    "status": "NOT_FOUND"
  }
}
```

### List operations in a location

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/operations/"
```

### Cancel an operation

Asynchronous cancellation; the server makes a best effort but success is not guaranteed. A successful call returns `{}`.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID:cancel"
```

### Delete an operation

Deletes a completed operation; it does not cancel the operation. A successful call returns `{}`.

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://videostitcher.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID"
```

## Notes

- Placeholders: `PROJECT_NUMBER` is your Google Cloud project number (the **Project number** field on the IAM Settings page); `LOCATION` is one of `us-central1`, `us-east1`, `us-west1`, `asia-east1`, `asia-south1`, `asia-southeast1`, `europe-west1`, `southamerica-east1`; `OPERATION_ID` is the identifier for the operation.
- Methods: `projects.locations.operations.get`, `projects.locations.operations.list`, `projects.locations.operations.cancel` and `projects.locations.operations.delete`.
- LROs are managed at the project and location level; include both in each request. The record of an LRO is kept for approximately 30 days after it finishes, after which you cannot view or list it.
- The operation `name` returned by a create call is `projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID`; you can also find it by listing operations.
- Source inconsistency: the get response shows `OperationMetadata` with `cancelRequested` under `@type` `type.googleapis.com/google.cloud.common.OperationMetadata`, while the list response shows `type.googleapis.com/google.cloud.video.stitcher.v1.OperationMetadata` with `requestedCancellation`. The list example in the source also lacks a closing quote after `LIVE_CONFIG_ID` in one `target`; the list response example is omitted here.
- Cancellation is best effort, and deleting an operation only indicates that the client is no longer interested in its result (it does not cancel it); try both in a disposable project first.
- The source also shows PowerShell forms; they are omitted here.
- Source: https://docs.cloud.google.com/video-stitcher/docs/how-to/manage-long-running-operations (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [troubleshooting.md](./troubleshooting.md)
- [create-vod-configs.md](./create-vod-configs.md)
