---
source: https://docs.cloud.google.com/vision-ai/docs/object-detector-model
---

# Object detector model

The Object detector model identifies and locates more than 500 types of objects in a video. It accepts a video stream and outputs a protocol buffer with the detection results to BigQuery. The model runs at one FPS. When you create an app that uses it, you must direct model output to a BigQuery connector to view prediction output.

## Signature / Usage

Console steps: build an app (https://docs.cloud.google.com/vision-ai/docs/build-app), select **Object detector** from the pre-trained models when adding model nodes, connect a **BigQuery** connector (https://docs.cloud.google.com/vision-ai/docs/connect-bigquery), then view results in the **annotation** column of the app table in BigQuery. If you didn't specify a BigQuery path, the system-created path is on the Agent Platform Vision **Studio** page.

### Sample annotation output JSON object

```json
{
  "currentTime": "2022-11-09T02:18:54.777154048Z",
  "identifiedBoxes": [
    {
      "boxId":"0",
      "normalizedBoundingBox": {
        "xmin": 0.6963465,
        "ymin": 0.23144785,
        "width": 0.23944569,
        "height": 0.3544306
      },
      "confidenceScore": 0.49874997,
      "entity": {
        "labelId": "0",
        "labelString": "Houseplant"
      }
    }
  ]
}
```

### Protocol buffer definition

```protobuf
// The prediction result protocol buffer for object detection
message ObjectDetectionPredictionResult {
  // Current timestamp
  protobuf.Timestamp timestamp = 1;

  // The entity information for annotations from object detection prediction
  // results
  message Entity {
    // Label id
    int64 label_id = 1;

    // The human-readable label string
    string label_string = 2;
  }

  // The identified box contains the location and the entity of the object
  message IdentifiedBox {
    // An unique id for this box
    int64 box_id = 1;

    // Bounding Box in normalized coordinates [0,1]
    message NormalizedBoundingBox {
      // Min in x coordinate
      float xmin = 1;
      // Min in y coordinate
      float ymin = 2;
      // Width of the bounding box
      float width = 3;
      // Height of the bounding box
      float height = 4;
    }
    // Bounding Box in the normalized coordinates
    NormalizedBoundingBox normalized_bounding_box = 2;

    // Confidence score associated with this bounding box
    float confidence_score = 3;

    // Entity of this box
    Entity entity = 4;
  }
  // A list of identified boxes
  repeated IdentifiedBox identified_boxes = 2;
}
```

## Options / Props

### Limitations

| Topic | Guidance |
|-------|----------|
| Video resolution | Recommended maximum input resolution is 1920 x 1080; recommended minimum is 160 x 120. |
| Lighting | Performance is sensitive to lighting; extreme brightness or darkness might lead to lower detection quality. |
| Object size | The detector has a minimal detectable object size; target objects must be sufficiently large and visible. |

### Source data recommendations

| Recommendation | Detail |
|----------------|--------|
| Recommended | Objects in the picture are clear and not covered or largely obscured by other objects. |
| Not recommended | Key object items too small in the frame. |
| Not recommended | Key object items partially or fully covered by other objects. |

## Notes

- Output stream rate: one frame per second. Results are stored chronologically in BigQuery (oldest first); click the last page number to check the latest results.
- The `timestamp` field in the proto definition appears as `currentTime` in the sample JSON.
- BigQuery pricing: https://cloud.google.com/bigquery/pricing. Distance: BigQuery itself is `gcp-bigquery`.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/object-detector-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ppe-detector-model.md](./ppe-detector-model.md)
- [person-vehicle-model.md](./person-vehicle-model.md)
