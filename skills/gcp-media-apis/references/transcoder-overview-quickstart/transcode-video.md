---
source: https://docs.cloud.google.com/transcoder/docs/transcode-video
---

# Transcode a Video with the Transcoder API (Quickstart)

Quickstart that creates a basic transcoding job with the default settings (`preset/web-hd`), checks its status, plays the output and cleans up. By default the API transcodes with H.264 encoding and MP4, HLS and MPEG-DASH packaging, and delivers output renditions in high definition (1280x720 pixels) and standard definition (640x360 pixels) for each input video.

## Signature / Usage

Prerequisites: a Cloud Storage bucket (with an output folder), and a video at least 5 seconds long uploaded to it (sample: ChromeCast.mp4). The input video must have at least one video track and one audio track in order to use the `preset/web-hd` preset. Create jobs with `projects.locations.jobs.create`.

### Create a job (REST)

Save the request body to `request.json`:

```bash
cat > request.json << 'EOF'
{
  "inputUri": "gs://STORAGE_BUCKET_NAME/STORAGE_INPUT_VIDEO",
  "outputUri": "gs://STORAGE_BUCKET_NAME/STORAGE_OUTPUT_FOLDER/",
  "templateId": "preset/web-hd"
}
EOF
```

Send the request. The `fields` query parameter limits the response to the created resource name.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://transcoder.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/jobs?fields=name"
```

Response:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/jobs/JOB_ID"
}
```

### Create a job (gcloud)

```bash
gcloud transcoder jobs create \
  --input-uri="gs://STORAGE_BUCKET_NAME/STORAGE_INPUT_VIDEO" \
  --location=LOCATION \
  --output-uri="gs://STORAGE_BUCKET_NAME/STORAGE_OUTPUT_FOLDER/"
```

### Create a job (Python)

```python

import argparse

from google.cloud.video import transcoder_v1
from google.cloud.video.transcoder_v1.services.transcoder_service import (
    TranscoderServiceClient,
)


def create_job_from_preset(
    project_id: str,
    location: str,
    input_uri: str,
    output_uri: str,
    preset: str,
) -> transcoder_v1.types.resources.Job:
    """Creates a job based on a job preset.

    Args:
        project_id: The GCP project ID.
        location: The location to start the job in.
        input_uri: Uri of the video in the Cloud Storage bucket.
        output_uri: Uri of the video output folder in the Cloud Storage bucket.
        preset: The preset template (for example, 'preset/web-hd').

    Returns:
        The job resource.
    """

    client = TranscoderServiceClient()

    parent = f"projects/{project_id}/locations/{location}"
    job = transcoder_v1.types.Job()
    job.input_uri = input_uri
    job.output_uri = output_uri
    job.template_id = preset

    response = client.create_job(parent=parent, job=job)
    print(f"Job: {response.name}")
    return response

```

### Check job status

Copy the returned `JOB_ID`, then use `projects.locations.jobs.get`. If the `state` is `SUCCEEDED`, the job is complete and the outputs are in the bucket.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://transcoder.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/jobs/JOB_ID"
```

```bash
gcloud transcoder jobs describe JOB_ID --location=LOCATION
```

```python

import argparse

from google.cloud.video import transcoder_v1
from google.cloud.video.transcoder_v1.services.transcoder_service import (
    TranscoderServiceClient,
)


def get_job_state(
    project_id: str,
    location: str,
    job_id: str,
) -> transcoder_v1.types.resources.Job:
    """Gets a job's state.

    Args:
        project_id: The GCP project ID.
        location: The location this job is in.
        job_id: The job ID.

    Returns:
        The job resource.
    """

    client = TranscoderServiceClient()

    name = f"projects/{project_id}/locations/{location}/jobs/{job_id}"
    response = client.get_job(name=name)

    print(f"Job state: {str(response.state.name)}")
    return response

```

### Play the output in Shaka Player

Make the bucket publicly readable and enable CORS on it. The CORS JSON file:

Adapted (not in the official docs): the CORS origin is written without the source's trailing slash.

```json
[
  {
    "origin": ["https://shaka-player-demo.appspot.com"],
    "responseHeader": ["Content-Type", "Range"],
    "method": ["GET", "HEAD"],
    "maxAgeSeconds": 3600
  }
]
```

Apply it (replace `JSON_FILE_NAME` with the file name you created):

```bash
gcloud storage buckets update gs://STORAGE_BUCKET_NAME --cors-file=JSON_FILE_NAME.json
```

Then copy the public URL of an MP4 or manifest file, open Shaka Player, choose **Custom Content**, add the URL as **Manifest URL**, give it a name, **Save** and **Play**.

### Clean up

Delete the bucket in the console (select it, **Delete**, confirm to permanently delete the bucket and its contents), then delete the job with `projects.locations.jobs.delete` or gcloud:

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://transcoder.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/jobs/JOB_ID"
```

```bash
gcloud transcoder jobs delete JOB_ID --location=LOCATION
```

## Notes

- Source: https://docs.cloud.google.com/transcoder/docs/transcode-video (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Placeholders: `PROJECT_ID` (your Google Cloud project ID), `LOCATION` (the location where the job runs; one of the supported regions below), `STORAGE_BUCKET_NAME` (the bucket you created), `STORAGE_INPUT_VIDEO` (the video name in the bucket, including any folders, for example `input/my-vid.mp4`), `STORAGE_OUTPUT_FOLDER` (the folder for encoded outputs; you don't need to create it before creating the job, the API prepends the folder name to the names of the saved objects), `JOB_ID` (the ID of the job you created).
- Supported regions in the source for `LOCATION`: `us-central1`, `us-west1`, `us-west2`, `us-east1`, `us-east4`, `southamerica-east1`, `northamerica-northeast1`, `asia-east1`, `asia-northeast1`, `asia-northeast3`, `asia-south1`, `asia-southeast1`, `australia-southeast1`, `europe-west1`, `europe-west2`, `europe-west4`, `me-west1`, `me-central1`, `me-central2`.
- Omitted forms: the source also shows PowerShell, C#, Go, Java, Node.js, PHP and Ruby samples for create, get and delete, the Python `delete_job` sample, and a console walkthrough (Node.js / Python). The long JSON responses of `jobs create` / `describe` (the full default-preset job configuration, `"state": "PENDING"`, `"ttlAfterCompletionDays": 30`) are not reproduced.
- The gcloud commands were checked against gcloud 593.0.0 help (`transcoder jobs create`, `describe`, `delete`; GA track).
- Jobs are automatically deleted within 30 days of completion by default; change this with the `ttlAfterCompletionDays` field in the `Job` resource.
- It can take up to 7 minutes for the API service account to deploy. If you try to create a job and receive a permissions error, try again after waiting 7 minutes.
- Permissive: playing in Shaka Player requires making the Cloud Storage bucket publicly readable, which exposes every object in it to anyone on the internet. The CORS file allows `GET` and `HEAD` from `https://shaka-player-demo.appspot.com`. Use a disposable bucket. If you want to create a CDN for the media outputs, the source points to the Media CDN quickstart (Media CDN is covered by `gcp-load-balancing`).
- Corrected from the official docs: the source's CORS file sets `"origin": ["https://shaka-player-demo.appspot.com/"]`. An origin is a scheme, host and port only (RFC 6454) and the browser's `Origin` header carries no path or trailing slash; the Cloud Storage troubleshooting page says "the scheme, host, and port of the values must match exactly" (https://docs.cloud.google.com/storage/docs/troubleshooting, retrieved 2026-11-28), so the slash is dropped.
- Destructive: the clean-up steps permanently delete the bucket and its contents (console) and delete the job. Try the quickstart in a disposable project first.
- Python samples use Application Default Credentials; Cloud Client Library patterns are covered by `gcp-client-libraries`.

## Related

- [overview.md](./overview.md)
- [before-you-begin.md](./before-you-begin.md)
- [access-control.md](./access-control.md)
- [create-pub-sub.md](./create-pub-sub.md)
