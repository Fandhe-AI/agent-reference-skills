---
source: https://docs.cloud.google.com/vision-ai/docs/motion-filtering-model
---

# Motion filter model

The Motion filter model reduces computation time by trimming long video sections into smaller segments that contain a motion event. You can set the motion sensitivity, the minimum event length, the lookback window and the cooldown period to adjust the outputs to your use case. It is used through the Agent Platform Vision SDK (the `vaictl` command line tool; install it as described at https://docs.cloud.google.com/vision-ai/docs/cloud-environment#install_the_streams_sdk).

## Signature / Usage

You might need to establish user access credentials by running `gcloud auth application-default login`. Specify `applying encoded-motion-filter` in `vaictl` (the source's commands use `applying motion-filter`) and pass values for the control parameters.

### View command information

```bash
vaictl send video-file applying motion-filter -h
```

### Filter local file content

This command sends only video sections where the model detects motion.

```bash
vaictl -p PROJECT_ID \
      -l LOCATION_ID \
      -c application-cluster-0 \
      --service-endpoint visionai.googleapis.com \
send video-file  --file-path LOCAL_FILE.EXT \
applying motion-filter --motion-sensitivity=medium \
      --min-event-length=10 --lookback-length=3 --cooldown-length=0 \
to streams STREAM_ID --loop
```

### Filter local file content and save output

The source says this command uses the `--continuous_mode` flag to output separate video files for every motion segment; the command itself writes `--continuous-mode=false`.

```bash
vaictl -p PROJECT_ID \
      -l LOCATION_ID \
      -c application-cluster-0 \
      --service-endpoint visionai.googleapis.com \
send video-file --file-path LOCAL_FILE.EXT --continuous-mode=false \
applying motion-filter --motion-sensitivity=medium \
      --min-event-length=10 --lookback-length=3 --cooldown-length=0 \
to mp4file --mp4-file-path=OUTPUT_DIRECTORY
```

## Options / Props

### Model parameters

| Parameter | Description | Flag | Default value | Available values |
|-----------|-------------|------|---------------|------------------|
| Minimum event length | The minimum length a motion event will be captured after a motion event has ended in seconds. | `--min-event-length INT` | 10 (seconds) | 1 - 3600 |
| Motion detection sensitivity | The sensitivity of the model's motion event filtering. High sensitivity is more responsive to motion and provides more aggressive motion filtering, resulting in more motion detected. | `--motion-sensitivity STRING` | `"medium"` | `"high"`, `"medium"`, or `"low"` |
| Lookback window | The amount of video content (in seconds) the service captures before a detected motion event. | `--lookback-length INT` | 3 (seconds) | 0 - 300 |
| Cooldown period | After a motion event ends, a cooldown period with the specified duration occurs. During the cooldown period, the model doesn't register motion events. | `--cooldown-length INT` | 300 (seconds) | 0 - 3600 |

### Other command flags and substitutions

| Name | Description |
|------|-------------|
| `PROJECT_ID` | Your Google Cloud project ID. |
| `LOCATION_ID` | Your location ID. For example, `us-central1`. Supported regions: https://docs.cloud.google.com/vision-ai/docs/warehouse-supported-regions. |
| `LOCAL_FILE.EXT` | The filename of a local video file. For example, `my-video.mp4`. |
| `STREAM_ID` | The stream ID that you created in the cluster. For example, `input-stream`. |
| `--continuous-mode` | Whether to send in continuous mode. Default value is `true`. |
| `OUTPUT_DIRECTORY` | The directory where output video segment MP4 files are saved. |

### Limitations

| Topic | Guidance |
|-------|----------|
| Camera angle | Use a still camera; a moving camera constantly has motion in its frame. |
| Object size | Frame subjects so key objects appear large enough. |
| Lighting | Sudden brightness changes, intense shadow movements, or a low dynamic range (similar brightness tone overall) can degrade performance. |
| Camera positioning | Background movement (wind moving a tree, shadows from objects out of frame) is detected; avoid pointing a large part of the frame at such background. |

## Notes

- Minimum event length: if new motion is detected during the minimum event length, the new motion is added to the current segment for the duration of the new event plus a new countdown. Example in the source: with two cars two seconds apart, a one second minimum event length gives two segments; a three second value gives one.
- Cooldown period is designed to save computation costs; during it, detected motion doesn't trigger the filter.
- Motion sensitivity plays the most important role in determining how many segment videos the model creates. High sensitivity is more sensitive to noise and smaller movements and is recommended for stable lighting and smaller moving objects (such as people seen from a distance). Low sensitivity is least sensitive to lighting interference and small movements and is good for more lighting interference, such as outdoors; as the most aggressive filtering option, it ignores movements from small objects.
- Indoor: increase sensitivity and use smaller lookback windows and a shorter event length. Outdoor sidewalk (occasional pedestrians): longer minimum window length and lookback window, higher sensitivity. Outdoor street with constant car traffic: medium or low sensitivity, shorter lookback and minimum event length, short cooldown.
- Source inconsistency: the intro sentence of the source lost the names of two parameters (it reads "the minimum event length, the , and the"); the full list is in the parameter table. The prose and the command use `--continuous_mode` and `--continuous-mode`; the command syntax shown is `--continuous-mode=false`. The source's first command also sets `--cooldown-length=0` although the default is 300.
- `vaictl` is not a gcloud command, so the commands cannot be checked against the gcloud help; they are copied as the source writes them.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/motion-filtering-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [person-vehicle-model.md](./person-vehicle-model.md)
- [warehouse-overview.md](./warehouse-overview.md)
