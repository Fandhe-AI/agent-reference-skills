---
source: https://docs.cloud.google.com/video-intelligence/docs/annotate-video-command-line
---

# Annotate a video from the command line (quickstart)

Quickstart that creates a Cloud Storage bucket, uploads a video, and calls the Video Intelligence API with `gcloud` or `curl` (`videos:annotate` with `LABEL_DETECTION`) for a project you own. The call returns a long-running operation that you poll until `done` is `true`.

## Signature / Usage

### Create a bucket and upload a video

`BUCKET_LOCATION` is the geographic location for the bucket, for example `US`.

```bash
gcloud storage buckets create gs://videointelligence-quickstart-bucket --location=BUCKET_LOCATION
```

`OBJECT_LOCATION` is the local path to your object, for example `Desktop/dog.mp4`.

```bash
gcloud storage cp OBJECT_LOCATION gs://videointelligence-quickstart-bucket
```

### Annotate with gcloud

`YOUR_OBJECT` is the filename of the uploaded video, for example `dog.mp4`.

```bash
gcloud ml video detect-labels gs://videointelligence-quickstart-bucket/YOUR_OBJECT
```

### Annotate with curl

Adapted (not in the official docs): The whole `Authorization` header, including the `$(gcloud ...)` command substitution, is in one pair of double quotes.

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json; charset=utf-8" \
  --data '{"inputUri":"gs://videointelligence-quickstart-bucket/YOUR_OBJECT","features":["LABEL_DETECTION"]}'\
  "https://videointelligence.googleapis.com/v1/videos:annotate"
```

The API creates an operation. The response includes the operation name:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID"
}
```

Request the operation by calling the `v1.operations` endpoint, replacing `OPERATION_NAME` with the name returned above:

Adapted (not in the official docs): The whole `Authorization` header, including the `$(gcloud ...)` command substitution, is in one pair of double quotes.

```bash
  curl -X GET \
    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
    https://videointelligence.googleapis.com/v1/OPERATION_NAME
```

When the operation has completed, the response contains `"done": true` and, after about a minute, the annotation results (`response.annotationResults[].segmentLabelAnnotations`).

### Clean up

```bash
gcloud storage rm gs://videointelligence-quickstart-bucket --recursive
```

## Notes

- Corrected from the official docs: the source writes the header as `-H "Authorization: Bearer "$(gcloud auth application-default print-access-token)`, with the command substitution outside the quotes; the page quotes the whole header so the token is passed as part of one argument.
- Caution (from the source): "VPC Service Controls egress restrictions are not enforced on the `outputUri` of `videos:annotate` requests. The service can write annotation results to a Cloud Storage bucket outside of your service perimeter."
- Required roles on the project: Service Usage Consumer (`roles/serviceusage.serviceUsageConsumer`) and Storage Admin (`roles/storage.admin`). Storage Admin grants full control of objects and buckets (applied to a single bucket, only that bucket and its objects); the source lists it for the quickstart only. Use a disposable project.
- VPC Service Controls is covered by the `gcp-security` skill and Cloud Storage by the `gcp-storage` skill.
- `gcloud storage rm ... --recursive` deletes the bucket and everything in it; deleting the project deletes everything in it. Try this in a disposable project first.
- The source states that the cleanup alternative is to delete the project (all resources and custom project IDs are lost).
- Source: https://docs.cloud.google.com/video-intelligence/docs/annotate-video-command-line (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- gcloud reference: https://docs.cloud.google.com/sdk/gcloud/reference/ml/video/detect-labels
- Omitted from the source: the Console cleanup steps and the full sample result JSON (which contains an `...` elision).

## Related

- [analyze-labels.md](./analyze-labels.md)
- [long-running-operations.md](./long-running-operations.md)
