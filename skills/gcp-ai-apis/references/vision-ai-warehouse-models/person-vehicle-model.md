---
source: https://docs.cloud.google.com/vision-ai/docs/person-vehicle-model
---

# Person/vehicle detector and Person blur models

This page merges two short model pages. The **Person/vehicle detector** model detects and counts people or vehicles (cars, buses, trucks, bicycles, motorcycles and ambulances) in video frames; it accepts a video stream, outputs a protocol buffer with the counts per frame, and runs at six FPS. The **Person blur** model masks or blurs people's appearance in output videos to protect privacy; it accepts video streams, outputs modified videos with faces or whole bodies blurred, and runs at five FPS.

## Signature / Usage

### Person/vehicle detector model output

The frequency of the output stream is constant: one frame per second.

```protobuf
// The prediction result proto for Person/Vehicle Detection.
message OccupancyCountingPredictionResult {

 // Current timestamp.
 google.protobuf.Timestamp current_time = 1;

 // The entity info for annotations from the model.
 message Entity {
   // Label id.
   int64 label_id = 1;
   // Human readable string of the label.
   string label_string = 2;
 }

 // Identified box contains location and the entity of the object.
 message IdentifiedBox {
   // An unique id for this box.
   int64 box_id = 1;
   // Bounding Box in the normalized coordinates.
   message NormalizedBoundingBox {
     // Min in x coordinate.
     float xmin = 1;
     // Min in y coordinate.
     float ymin = 2;
     // Width of the bounding box.
     float width = 3;
     // Height of the bounding box.
     float height = 4;
   }
   // Bounding Box in the normalized coordinates.
   NormalizedBoundingBox normalized_bounding_box = 2;
   // Confidence score associated with this box.
   float score = 3;
   // Entity of this box.
   Entity entity = 4;
 }

 // A list of identified boxes.
 repeated IdentifiedBox identified_boxes = 2;

 // The statistics info for annotations from the model.
 message Stats {
   // The object info and count for annotations from the model.
   message ObjectCount {
     // Entity of this object.
     Entity entity = 1;
     // Count of the object.
     int32 count = 2;
   }
   // Counts of the full frame.
   repeated ObjectCount full_frame_count = 1;
 }

 // Detection statistics.
 Stats stats = 3;
}
```

### Person blur parameters

The Person blur model is configured in the console; the source shows no code or API for it. Choose the distortion type, and select or clear **Blur faces only**.

## Options / Props

### Person blur distortion options

| Option | Values | Effect |
|--------|--------|--------|
| Distortion type | **Full occlusion** | Hide the detected region with an opaque black bounding box. |
| Distortion type | **Blur filter** | Apply pixel-level blurring on the detected region. |
| **Blur faces only** | Selected | Distort the face region only. |
| **Blur faces only** | Cleared | Distort the whole person. |

### Person blur limitations

| Topic | Guidance |
|-------|----------|
| Input resolution | No constraints, but videos with resolution higher than 1280x720 pixels are down-sized to 1280x720 pixels; smaller faces far from cameras aren't blurred. |
| Output frame rate | A fixed five frames per second regardless of the input video frame rate; limited by computing resources and subject to change. |
| Minimum detectable size | Approximately 2% with respect to the size of the camera view; people and faces far from the camera aren't blurred. |
| Conservative regions | The model optimizes for protecting privacy and might provide an excessively large ("conservative") blur region; switch from **Full Occlusion** to **Blur Filter** to avoid excessive blacked-out regions. |
| Other | Avoid unusual viewpoints (for example, top-down); people or faces must be fully or mostly visible; the scene needs proper lighting. The model operates optimally when people are in the center of the scene and sufficiently large. |

### Person/vehicle detector limitations

| Topic | Guidance |
|-------|----------|
| Viewpoint | Avoid unusual camera viewpoints (for example, top-down). |
| Occlusion | People and vehicles must be fully or mostly visible. |
| Minimum object size | Approximately 2% with respect to the size of the camera view. |
| Lighting and camera | Areas of interest must have proper lighting; keep the camera lens clean; keep other entities from obstructing the field of view. |
| Degrading factors | Poor lighting conditions, crowdedness and object occlusions, uncommon viewpoints, small object sizes. |

## Notes

- Person blur output video types: the combinations give opaque black boxes on faces only; opaque black boxes over the entirety of detected bodies; a blurred region on faces only; a blurred region over the entirety of detected bodies. The source's table repeats "Full occlusion / Blur filter" and "Blur faces only" in every row without marking which option is selected, so it is not copied.
- Person blur is a computationally-expensive operation. The source also says: "Avoid crowded scenes and expect every person or face to be blurred."
- Snippet is the person/vehicle protobuf only; the Person blur page (https://docs.cloud.google.com/vision-ai/docs/person-blur-model) has no code block.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/person-vehicle-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vision-ai/docs/person-blur-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [occupancy-analytics-model.md](./occupancy-analytics-model.md)
- [object-detector-model.md](./object-detector-model.md)
