---
source: https://docs.cloud.google.com/vision-ai/docs/occupancy-analytics-model
---

# Occupancy analytics model

The Occupancy analytics model counts people or vehicles given specific inputs you add in video frames. Compared with the Person Vehicle Detector model it adds active zones counting (count people or vehicles in specific user-defined zones), line crossing counting (count the direction in which an object crosses a particular line) and dwelling detection (builds on active zones; detects whether objects have remained in a zone for a minimal amount of time). It accepts a video stream and outputs a protocol buffer with a count of detected people and vehicles in each frame. The model runs at six FPS.

## Signature / Usage

### Model output (protocol buffer definition)

The type of count is based on user-provided annotation input; raw detection and tracking results are also in the output. The frequency of the output stream is constant: three frames per second.

```protobuf
// The prediction result proto for Person/Vehicle Detection.
message OccupancyCountingPredictionResult {

 // Current timestamp.
 google.protobuf.Timestamp current_time = 1;

 // The entity info for annotations from the processor.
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

   // A unique id to identify a track. It must be consistent across frames.
   // It only exists if tracking is enabled.
   int64 track_id = 5;
 }

 // A list of identified boxes.
 repeated IdentifiedBox identified_boxes = 2;

 // The statistics info for annotations from the processor.
 message Stats {
   // The object info and count for annotations from the processor.
   message ObjectCount {
     // Entity of this object.
     Entity entity = 1;
     // Count of the object.
     int32 count = 2;
   }

   // Counts of the full frame.
   repeated ObjectCount full_frame_count = 1;

   // Message for Crossing line count.
   message CrossingLineCount {
     // Line annotation from the user.
     StreamAnnotation annotation = 1;
     // The direction that follows the right hand rule.
     repeated ObjectCount positive_direction_counts = 2;
     // The direction that is opposite to the right hand rule.
     repeated ObjectCount negative_direction_counts = 3;
   }

   // Crossing line counts.
   repeated CrossingLineCount crossing_line_counts = 2;

   // Message for the active zone count.
   message ActiveZoneCount {
     // Active zone annotation from the user.
     StreamAnnotation annotation = 1;
     // Counts in the zone.
     repeated ObjectCount counts = 2;
   }

   // Active zone counts.
   repeated ActiveZoneCount active_zone_counts = 3;
 }

 // Detection statistics.
 Stats stats = 3;

 // The track info for annotations from the processor.
 message TrackInfo {
   // A unique id to identify a track. It must be consistent across frames.
   string track_id = 1;
   // Start timestamp of this track.
   google.protobuf.Timestamp start_time = 2;
 }

 // The dwell time info for annotations from the processor.
 message DwellTimeInfo {
   // A unique id to identify a track. It must be consistent across frames.
   string track_id = 1;
   // The unique id for the zone in which the object is dwelling/waiting.
   string zone_id = 2;
   // The beginning time when a dwelling object has been identified in a zone.
   google.protobuf.Timestamp dwell_start_time = 3;
   // The end time when a dwelling object has exited in a zone.
   google.protobuf.Timestamp dwell_end_time = 4;
 }

 // Track related information. All the tracks that are live at this timestamp.
 // It only exists if tracking is enabled.
 repeated TrackInfo track_info = 4;

 // Dwell time related information. All the tracks that are live in a given
 // zone with a start and end dwell time timestamp
 repeated DwellTimeInfo dwell_time_info = 5;
}
```

## Options / Props

### Limitations

| Topic | Guidance |
|-------|----------|
| Viewpoint | Avoid unusual camera viewpoints (for example, top-down); detection quality can be largely impacted. |
| Occlusion | People and vehicles must be fully or mostly visible. |
| Minimum object size | The detector has a minimal detectable object size, approximately 2% with respect to the size of the camera view. |
| Lighting and camera | Areas of interest must have proper lighting; keep the camera lens clean; keep other entities from obstructing the field of view. |
| Degrading factors | Poor lighting conditions, crowdedness and object occlusions, uncommon or less common viewpoints, small object sizes. |

## Notes

- Use case in the source: a smart city traffic analytics app counts cars crossing user-specified lines at intersections (set in the Google Cloud console), uses a person blur model to protect the identity of people in the video feeds, and sends analyzed data to the Agent Platform Vision Media Warehouse and to BigQuery (structured data in a table). The warehouse lets you search stored data on model criteria such as number of vehicles or people. The source links a video for this use case (https://www.youtube.com/watch?v=-uzeFhFH9s4).
- The source's proto comment still says "Person/Vehicle Detection" in the message header; it is copied as written. `StreamAnnotation` is referenced but not defined on this page.
- Distance: BigQuery is `gcp-bigquery`.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/occupancy-analytics-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [person-vehicle-model.md](./person-vehicle-model.md)
- [warehouse-overview.md](./warehouse-overview.md)
