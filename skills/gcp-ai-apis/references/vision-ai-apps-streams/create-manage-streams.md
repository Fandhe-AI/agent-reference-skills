---
source: https://docs.cloud.google.com/vision-ai/docs/create-manage-streams
---

# Create streams and ingest video

Streams create the pipeline for the continuous flow of real-time video data, which can be used as input for models or stored in a Warehouse. Create a stream, ingest video into it with `vaictl` (local file, looped file or RTSP feed), then play the ingested video in the console.

## Signature / Usage

### Ingest local video data

Substitutions: `PROJECT_ID`, `LOCATION_ID` (for example `us-central1`), `LOCAL_FILE.EXT` (for example `my-video.mp4`), `STREAM_ID` (for example `input-1`).

```bash
# This command streams a video file to a stream. Streaming ends when the video ends.
vaictl -p PROJECT_ID \
         -l LOCATION_ID \
         -c application-cluster-0 \
         --service-endpoint visionai.googleapis.com \
send video-file to streams STREAM_ID --file-path LOCAL_FILE.EXT
```

### Ingest local video data (looped)

```bash
# This command streams a video file to a stream. Video is looped into the stream until you stop the command.
vaictl -p PROJECT_ID \
         -l LOCATION_ID \
         -c application-cluster-0 \
         --service-endpoint visionai.googleapis.com \
send video-file to streams STREAM_ID --file-path LOCAL_FILE.EXT --loop
```

### Ingest a Real Time Streaming Protocol (RTSP) feed

`RTSP_ADDRESS` is the address of your RTSP feed, for example `rtsp://my-ip-camera`.

```bash
# This command will send an RTSP feed into the stream.
# This command has to run in the network that has direct access to the RTSP feed.
vaictl -p PROJECT_ID \
         -l LOCATION_ID \
         -c application-cluster-0 \
         --service-endpoint visionai.googleapis.com \
send rtsp to streams STREAM_ID --rtsp-uri RTSP_ADDRESS
```

## Options / Props

### Ingest source specification

| Item | Value in the source |
|------|---------------------|
| Encoding | H.264 |
| Resolution | <= 1080p |
| Third item | `~25` (no unit appears in the source text) |

### Limitations and considerations

| Topic | Statement |
|-------|-----------|
| Unsupported input | If the video doesn't meet these specifications Agent Platform Vision may not process the input well. |
| Audio | Audio is dropped during ingestion. |
| Warehouse-connected apps | Video parameters (such as FPS or resolution) must be the same for the whole stream; variations in RTSP or local video parameters are not supported. |
| Startup latency | The first few seconds of content may be missing, up to fifteen seconds. |
| Long connections | Ingestion termination can happen after a long connection (~5 hours, on average). `vaictl` has no reconnection capability; reconnect manually. |
| Error recovery | `vaictl` does not automatically recover from network errors (data-source side or Cloud-ingestion side); create a restart script. |

### Variables

| Variable | Description |
|----------|-------------|
| `PROJECT_ID` | Your Google Cloud project ID. |
| `LOCATION_ID` | Your location ID, for example `us-central1`. Supported regions: https://docs.cloud.google.com/vision-ai/docs/warehouse-supported-regions |
| `LOCAL_FILE.EXT` | Filename of a local video file. |
| `STREAM_ID` | The stream ID created in the cluster, for example `input-1`. |
| `RTSP_ADDRESS` | RTSP feed address, for example `rtsp://my-ip-camera`. |

## Notes

- The first time you create a stream in a new project it can take around 30 minutes, because the system initializes a computation cluster for subsequent computations.
- To create a stream, use the console: open the Streams tab of the Agent Platform Vision dashboard (https://console.cloud.google.com/ai/vision-ai/video-streams), click Register, enter a stream name and region (Add Row registers several streams at once), then click Register. To play ingested video, open the stream from the list; if you leave the stream view tab open for more than one hour, refresh the page to continue to load video contents.
- Ingesting requires the Agent Platform Vision SDK (`vaictl`); see `cloud-environment.md`. You may need `gcloud auth application-default login`.
- The cluster name used in the commands is `application-cluster-0`.
- Source inconsistency: the third ingest specification reads only `~25`, with no unit; it is copied as written.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/create-manage-streams (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [cloud-environment.md](./cloud-environment.md)
- [build-app.md](./build-app.md)
- [read-stream.md](./read-stream.md)
