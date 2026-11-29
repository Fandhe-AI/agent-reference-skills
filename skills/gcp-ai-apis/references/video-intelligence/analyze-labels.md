---
source: https://docs.cloud.google.com/video-intelligence/docs/analyze-labels
---

# Analyze labels (LABEL_DETECTION)

The `LABEL_DETECTION` feature identifies entities in video footage: objects, locations, activities, animal species, products, and more. The analysis is done at frame, shot, and segment level; `videos:annotate` returns a long-running operation whose result holds the labels.

## Signature / Usage

### Annotate a local file (REST)

Send a `POST` to `videos:annotate`. `BASE64_ENCODED_CONTENT` is your video as base64 data; `PROJECT_NUMBER` is the numeric project identifier.

Adapted (not in the official docs): removed the trailing comma after the `features` array so the request body is valid JSON.

```json
{
  "inputContent": "BASE64_ENCODED_CONTENT",
  "features": ["LABEL_DETECTION"]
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

### Annotate a file on Cloud Storage (REST)

`INPUT_URI` is the Cloud Storage object including the file name; it must start with `gs://`.

Adapted (not in the official docs): removed the trailing comma after the `features` array so the request body is valid JSON.

```json
{
  "inputUri": "INPUT_URI",
  "features": ["LABEL_DETECTION"]
}
```

The response contains the operation name:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID"
}
```

### Get the results

`OPERATION_NAME` has the format `projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID`.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER" \
     "https://videointelligence.googleapis.com/v1/OPERATION_NAME"
```

### Python (Cloud Storage file, shot and frame mode)

The source's sample starts with a docstring and uses `videointelligence` and `path` (the `gs://` URI) without defining them. The excerpt below is the first part of that block, up to the video / segment level labels; the shot level and frame level loops that follow are left out.

```python
"""Detects labels given a GCS path."""
video_client = videointelligence.VideoIntelligenceServiceClient()
features = [videointelligence.Feature.LABEL_DETECTION]

mode = videointelligence.LabelDetectionMode.SHOT_AND_FRAME_MODE
config = videointelligence.LabelDetectionConfig(label_detection_mode=mode)
context = videointelligence.VideoContext(label_detection_config=config)

operation = video_client.annotate_video(
    request={"features": features, "input_uri": path, "video_context": context}
)
print("\nProcessing video for label annotations:")

result = operation.result(timeout=180)
print("\nFinished processing.")

# Process video/segment level label annotations
segment_labels = result.annotation_results[0].segment_label_annotations
for i, segment_label in enumerate(segment_labels):
    print("Video label description: {}".format(segment_label.entity.description))
    for category_entity in segment_label.category_entities:
        print(
            "\tLabel category description: {}".format(category_entity.description)
        )

    for i, segment in enumerate(segment_label.segments):
        start_time = (
            segment.segment.start_time_offset.seconds
            + segment.segment.start_time_offset.microseconds / 1e6
        )
        end_time = (
            segment.segment.end_time_offset.seconds
            + segment.segment.end_time_offset.microseconds / 1e6
        )
        positions = "{}s to {}s".format(start_time, end_time)
        confidence = segment.confidence
        print("\tSegment {}: {}".format(i, positions))
        print("\tConfidence: {}".format(confidence))
    print("\n")
```

## Notes

- Source: https://docs.cloud.google.com/video-intelligence/docs/analyze-labels (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: both request bodies were written as `"features": ["LABEL_DETECTION"],` followed by `}` (trailing comma, invalid JSON).
- Analysis levels: frame level (entities are identified and labeled within each frame, with one frame per second sampling), shot level (shots are automatically detected within every segment or video, and entities are labeled within each shot) and segment level (user-selected segments, given by beginning and ending time offsets in `VideoSegment`; if no segments are specified, the whole video is treated as one segment).
- `LabelDetectionMode` (`videoContext.labelDetectionConfig.labelDetectionMode`) configures shot-level and / or frame-level annotations; the source recommends `SHOT_AND_FRAME_MODE`.
- If the request is successful, Video Intelligence returns the name of your operation; to get the results, send a `GET` request to the `projects.locations.operations` resource with that name.
- The source also shows PowerShell, Go, Java, Node.js, a local-file Python sample, and links for C#, PHP and Ruby; sample JSON responses (which contain `...` elisions) are omitted.

## Related

- [annotate-video-command-line.md](./annotate-video-command-line.md)
- [long-running-operations.md](./long-running-operations.md)
- [shot-detection.md](./shot-detection.md)
