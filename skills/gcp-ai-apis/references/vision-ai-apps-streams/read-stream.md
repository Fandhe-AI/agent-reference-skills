---
source: https://docs.cloud.google.com/vision-ai/docs/read-stream
---

# Read stream data

After ingesting streaming data into a deployed application, read a data source input stream or a model output stream with `vaictl`, or save video segments from a live stream to MP4 files.

## Signature / Usage

### Print stream content

```bash
# This will print packets from a stream to stdout.
# This will work for *any* stream, independent of the data type.
vaictl -p PROJECT_ID \
         -l LOCATION_ID \
         -c application-cluster-0 \
         --service-endpoint visionai.googleapis.com \
receive streams packets STREAM_ID
```

### Save video from a stream

Reads data from an ongoing live stream and saves the video segments in an MP4 file format to the user specified output directory.

```bash
vaictl -p PROJECT_ID \
         -l LOCATION_ID \
         -c application-cluster-0 \
         --service-endpoint visionai.googleapis.com \
receive streams video-file STREAM_ID --output OUTPUT_PATH
```

## Options / Props

| Variable | Description |
|----------|-------------|
| `PROJECT_ID` | Your Google Cloud project ID. |
| `LOCATION_ID` | Your location ID, for example `us-central1`. Supported regions: https://docs.cloud.google.com/vision-ai/docs/warehouse-supported-regions |
| `STREAM_ID` | The stream ID created in the cluster, for example `application-output-1234abcd`. |
| `OUTPUT_PATH` | The output video path. The default value is `/tmp/`. |

## Notes

- Requires the Agent Platform Vision SDK (`vaictl`); see `cloud-environment.md`. You may need `gcloud auth application-default login` (https://docs.cloud.google.com/sdk/gcloud/reference/auth/application-default/login).
- The app must save results into a stream first; see "view app output" in https://docs.cloud.google.com/vision-ai/docs/manage-app and `enable-stream-output.md`.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/read-stream (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-stream-output.md](./enable-stream-output.md)
- [cloud-environment.md](./cloud-environment.md)
- [create-manage-streams.md](./create-manage-streams.md)
