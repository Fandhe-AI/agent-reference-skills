---
source: https://docs.cloud.google.com/vision-ai/docs/ppe-detector-model
---

# Personal Protective Equipment (PPE) detector model

The PPE Detector model verifies the presence of equipment that limits exposure to hazards in a workplace or community environment. It detects people and the PPE items (gloves, masks, and helmets) on a specific person, and reports coverage of the corresponding body parts as a coverage score ranging from \[0, 1\]. It accepts a video stream and outputs detection results as a protocol buffer you can view in BigQuery. The model runs at one FPS.

## Signature / Usage

Console steps: build an app (https://docs.cloud.google.com/vision-ai/docs/build-app), select **PPE detector** from the pre-trained models when adding model nodes, set the types of PPE to detect in the options menu, connect a **BigQuery** connector (https://docs.cloud.google.com/vision-ai/docs/connect-bigquery), and view results in the **annotation** column of the app table in BigQuery.

### Protocol buffer definition

```protobuf
// Output format for Personal Protective Equipment Detection Operator
message PersonalProtectiveEquipmentDetectionOutput {
 // Current timestamp
 protobuf.Timestamp current_time = 1;

 // The entity info for annotations from person detection prediction result
 message PersonEntity {

   // Entity id
   int64 person_entity_id = 1;
 }

 // The entity info for annotations from PPE detection prediction result
 message PPEEntity {
   // Label id
   int64 ppe_label_id = 1;
   // Human readable string of the label (Examples: helmet, glove, mask)
   string ppe_label_string = 2;
   // Human readable string of the super category label (Examples: head_cover,
   // hands_cover, face_cover)
   string ppe_supercategory_label_string = 3;
   // Entity id
   int64 ppe_entity_id = 4;
 }

 // Bounding Box in the normalized coordinates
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

 // PersonIdentified box contains the location and the entity info of the
 // person
 message PersonIdentifiedBox {
   // An unique id for this box
   int64 box_id = 1;
   // Bounding Box in the normalized coordinates
   NormalizedBoundingBox normalized_bounding_box = 2;
   // Confidence score associated with this box
   float confidence_score = 3;
   // Person entity info
   PersonEntity person_entity = 4;
 }

 // PPEIdentified box contains the location and the entity info of the PPE
 message PPEIdentifiedBox {
   // An unique id for this box
   int64 box_id = 1;
   // Bounding Box in the normalized coordinates
   NormalizedBoundingBox normalized_bounding_box = 2;
   // Confidence score associated with this box
   float confidence_score = 3;
   // PPE entity info
   PPEEntity ppe_entity = 4;
 }

 // Detected Person contains the detected person and their associated
 // PPE and their protecting information
 message DetectedPerson {
   // The id of detected person
   int64 person_id = 1;
   // The info of detected person identified box
   PersonIdentifiedBox detected_person_identified_box = 2;
   // The info of detected person associated ppe identified boxes
   repeated PPEIdentifiedBox detected_ppe_identified_boxes = 3;

   // Coverage score for each body part


   // Coverage score for face
   optional float face_coverage_score = 4;
   // Coverage score for eyes
   optional float eyes_coverage_score = 5;
   // Coverage score for head
   optional float head_coverage_score = 6;
   // Coverage score for hands
   optional float hands_coverage_score = 7;
   // Coverage score for body
   optional float body_coverage_score = 8;
   // Coverage score for feet
   optional float feet_coverage_score = 9;
 }

 // A list of DetectedPersons
 repeated DetectedPerson detected_persons = 2;
}
```

## Options / Props

### Control parameters

| Parameter | Description | Config field |
|-----------|-------------|--------------|
| Head coverings | The operator outputs head coverage-related PPE item information. Set in the Google Cloud console. | `enableHeadCoverageDetection` set to true in `PersonalProtectiveEquipmentDetectionConfig` |
| Face coverings | The operator outputs face coverage-related PPE item information. Set in the Google Cloud console. | `enableFaceCoverageDetection` set to true in `PersonalProtectiveEquipmentDetectionConfig` |
| Hand coverings | The operator outputs hand coverage-related PPE item information. Set in the Google Cloud console. | `enableHandsCoverageDetection` true in `PersonalProtectiveEquipmentDetectionConfig` |

### Limitations

| Topic | Guidance |
|-------|----------|
| Resolution | Recommended maximum input video resolution is 1920 x 1080; recommended minimum is 160 x 120. |
| Minimum detectable object size | The model ignores any object in the scene that occupies less than 5% of the frame size. |
| Lighting | Video lighting should be normal; extreme brightness or darkness can cause lower detector performance. |
| PPE item placement | The model analyzes whether people are properly using PPE items; if someone is not wearing a PPE item, the model ignores the item. |
| PPE item type | Focuses on construction protective equipment and not medical PPE items; the detector might not work well in medical centers or hospitals. |
| Custom PPE types | Customer-defined PPE items are not supported. The model supports detection of helmets, masks, and gloves. |

## Notes

- Output stream rate: one frame per second. Results are stored chronologically in BigQuery (oldest first).
- Recommended source data: have detection subjects stand still and face the camera. Not recommended: key PPE items too small in the frame, or shown from an uncommon point of view or irregular angles.
- The source also shows a sample annotation output JSON object (as stored in the BigQuery **annotation** column). It is left out: it is not valid JSON (it repeats the `detected_ppe_identified_boxes` key, which the proto defines as `repeated`) and mixes lowerCamelCase and snake_case field names. The protocol buffer definition above gives the output structure.
- `PersonalProtectiveEquipmentDetectionConfig` is documented at https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1alpha1/ApplicationConfigs#personalprotectiveequipmentdetectionconfig. The source says the limitations are not exhaustive and are subject to future product modifications.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/ppe-detector-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [object-detector-model.md](./object-detector-model.md)
- [person-vehicle-model.md](./person-vehicle-model.md)
