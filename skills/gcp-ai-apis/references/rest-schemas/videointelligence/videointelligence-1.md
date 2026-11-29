---
source:
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1p3beta1
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1p2beta1
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1p1beta1
  - https://videointelligence.googleapis.com/$discovery/rest?version=v1beta2
---

# Cloud Video Intelligence API message schemas (videointelligence) (part 1/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/videointelligence/`.

### `GoogleCloudVideointelligenceV1_AnnotateVideoProgress`

- Video annotation progress. Included in the `metadata` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_AnnotateVideoRequest`

- Video annotation request.
- Version: v1

### `GoogleCloudVideointelligenceV1_AnnotateVideoResponse`

- Video annotation response. Included in the `response` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_DetectedAttribute`

- A generic detected attribute represented by name in string format.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_DetectedLandmark`

- A generic detected landmark represented by name in string format and a 2D location.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_Entity`

- Detected entity from video analysis.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_ExplicitContentAnnotation`

- Explicit content annotation (based on per-frame visual signals only). If no explicit content has been detected in a frame, no annotations are present for that frame.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_ExplicitContentDetectionConfig`

- Config for EXPLICIT_CONTENT_DETECTION.
- Version: v1

### `GoogleCloudVideointelligenceV1_ExplicitContentFrame`

- Video frame level annotation results for explicit content.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_ExportToOutputUriStatus`

- Status of exporting annotation response to user specified `output_uri`.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_FaceAnnotation`

- Deprecated. No effect.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_FaceDetectionAnnotation`

- Face detection annotation.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_FaceDetectionConfig`

- Config for FACE_DETECTION.
- Version: v1

### `GoogleCloudVideointelligenceV1_FaceFrame`

- Deprecated. No effect.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_FaceSegment`

- Video segment level annotation results for face detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_LabelAnnotation`

- Label annotation.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_LabelDetectionConfig`

- Config for LABEL_DETECTION.
- Version: v1

### `GoogleCloudVideointelligenceV1_LabelFrame`

- Video frame level annotation results for label detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_LabelSegment`

- Video segment level annotation results for label detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_LogoRecognitionAnnotation`

- Annotation corresponding to one detected, tracked and recognized logo class.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_NormalizedBoundingBox`

- Normalized bounding box. The normalized vertex coordinates are relative to the original image. Range: \[0, 1\].
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_NormalizedBoundingPoly`

- Normalized bounding polygon for text (that might not be aligned with axis). Contains list of the corner points in clockwise order starting from top-left corner. For example, for a rectangular bounding box: When the text is horizontal it might look like: 0----1 | | 3----2 When it's clockwise rotated 180 degrees around the top-left corner it becomes: 2----3 | | 1----0 and the vertex order will still be (0, 1, 2, 3). Note that values can be less than 0, or greater than 1 due to trigonometric calculations for location of the box.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_ObjectTrackingAnnotation`

- Annotations corresponding to one tracked object.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_ObjectTrackingConfig`

- Config for OBJECT_TRACKING.
- Version: v1

### `GoogleCloudVideointelligenceV1_ObjectTrackingFrame`

- Video frame level annotations for object detection and tracking. This field stores per frame location, time offset, and confidence.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_PersonDetectionAnnotation`

- Person detection annotation per video.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_PersonDetectionConfig`

- Config for PERSON_DETECTION.
- Version: v1

### `GoogleCloudVideointelligenceV1_ShotChangeDetectionConfig`

- Config for SHOT_CHANGE_DETECTION.
- Version: v1

### `GoogleCloudVideointelligenceV1_SpeechContext`

- Provides "hints" to the speech recognizer to favor specific words and phrases in the results.
- Version: v1

### `GoogleCloudVideointelligenceV1_SpeechRecognitionAlternative`

- Alternative hypotheses (a.k.a. n-best list).
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_SpeechTranscription`

- A speech recognition result corresponding to a portion of the audio.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_SpeechTranscriptionConfig`

- Config for SPEECH_TRANSCRIPTION.
- Version: v1

### `GoogleCloudVideointelligenceV1_TextAnnotation`

- Annotations related to one detected OCR text snippet. This will contain the corresponding text, confidence value, and frame level information for each detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_TextDetectionConfig`

- Config for TEXT_DETECTION.
- Version: v1

### `GoogleCloudVideointelligenceV1_TextFrame`

- Video frame level annotation results for text annotation (OCR). Contains information regarding timestamp and bounding box locations for the frames containing detected OCR text snippets.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_TextSegment`

- Video segment level annotation results for text detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_TimestampedObject`

- For tracking related features. An object at time_offset with attributes, and located with normalized_bounding_box.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_Track`

- A track of an object instance.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_VideoAnnotationProgress`

- Annotation progress for a single video.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_VideoAnnotationResults`

- Annotation results for a single video.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_VideoContext`

- Video context and/or feature-specific parameters.
- Version: v1

### `GoogleCloudVideointelligenceV1_VideoSegment`

- Video segment.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1_WordInfo`

- Word-specific information for recognized words. Word information is only included in the response when certain request parameters are set, such as `enable_word_time_offsets`.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_AnnotateVideoProgress`

- Video annotation progress. Included in the `metadata` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_AnnotateVideoRequest`

- Video annotation request.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_AnnotateVideoResponse`

- Video annotation response. Included in the `response` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_DetectedAttribute`

- A generic detected attribute represented by name in string format.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_DetectedLandmark`

- A generic detected landmark represented by name in string format and a 2D location.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_Entity`

- Detected entity from video analysis.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_ExplicitContentAnnotation`

- Explicit content annotation (based on per-frame visual signals only). If no explicit content has been detected in a frame, no annotations are present for that frame.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_ExplicitContentDetectionConfig`

- Config for EXPLICIT_CONTENT_DETECTION.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_ExplicitContentFrame`

- Video frame level annotation results for explicit content.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_ExportToOutputUriStatus`

- Status of exporting annotation response to user specified `output_uri`.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_FaceAnnotation`

- Deprecated. No effect.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_FaceDetectionAnnotation`

- Face detection annotation.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_FaceDetectionConfig`

- Config for FACE_DETECTION.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_FaceFrame`

- Deprecated. No effect.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_FaceSegment`

- Video segment level annotation results for face detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_LabelAnnotation`

- Label annotation.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_LabelDetectionConfig`

- Config for LABEL_DETECTION.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_LabelFrame`

- Video frame level annotation results for label detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_LabelSegment`

- Video segment level annotation results for label detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_LogoRecognitionAnnotation`

- Annotation corresponding to one detected, tracked and recognized logo class.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_NormalizedBoundingBox`

- Normalized bounding box. The normalized vertex coordinates are relative to the original image. Range: \[0, 1\].
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_NormalizedBoundingPoly`

- Normalized bounding polygon for text (that might not be aligned with axis). Contains list of the corner points in clockwise order starting from top-left corner. For example, for a rectangular bounding box: When the text is horizontal it might look like: 0----1 | | 3----2 When it's clockwise rotated 180 degrees around the top-left corner it becomes: 2----3 | | 1----0 and the vertex order will still be (0, 1, 2, 3). Note that values can be less than 0, or greater than 1 due to trigonometric calculations for location of the box.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_ObjectTrackingAnnotation`

- Annotations corresponding to one tracked object.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_ObjectTrackingConfig`

- Config for OBJECT_TRACKING.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_ObjectTrackingFrame`

- Video frame level annotations for object detection and tracking. This field stores per frame location, time offset, and confidence.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_PersonDetectionAnnotation`

- Person detection annotation per video.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_PersonDetectionConfig`

- Config for PERSON_DETECTION.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_ShotChangeDetectionConfig`

- Config for SHOT_CHANGE_DETECTION.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_SpeechContext`

- Provides "hints" to the speech recognizer to favor specific words and phrases in the results.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_SpeechRecognitionAlternative`

- Alternative hypotheses (a.k.a. n-best list).
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_SpeechTranscription`

- A speech recognition result corresponding to a portion of the audio.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_SpeechTranscriptionConfig`

- Config for SPEECH_TRANSCRIPTION.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_TextAnnotation`

- Annotations related to one detected OCR text snippet. This will contain the corresponding text, confidence value, and frame level information for each detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_TextDetectionConfig`

- Config for TEXT_DETECTION.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_TextFrame`

- Video frame level annotation results for text annotation (OCR). Contains information regarding timestamp and bounding box locations for the frames containing detected OCR text snippets.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_TextSegment`

- Video segment level annotation results for text detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_TimestampedObject`

- For tracking related features. An object at time_offset with attributes, and located with normalized_bounding_box.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_Track`

- A track of an object instance.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_VideoAnnotationProgress`

- Annotation progress for a single video.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_VideoAnnotationResults`

- Annotation results for a single video.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_VideoContext`

- Video context and/or feature-specific parameters.
- Version: v1beta2

### `GoogleCloudVideointelligenceV1beta2_VideoSegment`

- Video segment.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1beta2_WordInfo`

- Word-specific information for recognized words. Word information is only included in the response when certain request parameters are set, such as `enable_word_time_offsets`.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_AnnotateVideoProgress`

- Video annotation progress. Included in the `metadata` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_AnnotateVideoRequest`

- Video annotation request.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_AnnotateVideoResponse`

- Video annotation response. Included in the `response` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_DetectedAttribute`

- A generic detected attribute represented by name in string format.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_DetectedLandmark`

- A generic detected landmark represented by name in string format and a 2D location.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_Entity`

- Detected entity from video analysis.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_ExplicitContentAnnotation`

- Explicit content annotation (based on per-frame visual signals only). If no explicit content has been detected in a frame, no annotations are present for that frame.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_ExplicitContentDetectionConfig`

- Config for EXPLICIT_CONTENT_DETECTION.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_ExplicitContentFrame`

- Video frame level annotation results for explicit content.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_ExportToOutputUriStatus`

- Status of exporting annotation response to user specified `output_uri`.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_FaceAnnotation`

- Deprecated. No effect.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_FaceDetectionAnnotation`

- Face detection annotation.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_FaceDetectionConfig`

- Config for FACE_DETECTION.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_FaceFrame`

- Deprecated. No effect.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_FaceSegment`

- Video segment level annotation results for face detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_LabelAnnotation`

- Label annotation.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_LabelDetectionConfig`

- Config for LABEL_DETECTION.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_LabelFrame`

- Video frame level annotation results for label detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_LabelSegment`

- Video segment level annotation results for label detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_LogoRecognitionAnnotation`

- Annotation corresponding to one detected, tracked and recognized logo class.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_NormalizedBoundingBox`

- Normalized bounding box. The normalized vertex coordinates are relative to the original image. Range: \[0, 1\].
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_NormalizedBoundingPoly`

- Normalized bounding polygon for text (that might not be aligned with axis). Contains list of the corner points in clockwise order starting from top-left corner. For example, for a rectangular bounding box: When the text is horizontal it might look like: 0----1 | | 3----2 When it's clockwise rotated 180 degrees around the top-left corner it becomes: 2----3 | | 1----0 and the vertex order will still be (0, 1, 2, 3). Note that values can be less than 0, or greater than 1 due to trigonometric calculations for location of the box.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_ObjectTrackingAnnotation`

- Annotations corresponding to one tracked object.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_ObjectTrackingConfig`

- Config for OBJECT_TRACKING.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_ObjectTrackingFrame`

- Video frame level annotations for object detection and tracking. This field stores per frame location, time offset, and confidence.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_PersonDetectionAnnotation`

- Person detection annotation per video.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_PersonDetectionConfig`

- Config for PERSON_DETECTION.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_ShotChangeDetectionConfig`

- Config for SHOT_CHANGE_DETECTION.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_SpeechContext`

- Provides "hints" to the speech recognizer to favor specific words and phrases in the results.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_SpeechRecognitionAlternative`

- Alternative hypotheses (a.k.a. n-best list).
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_SpeechTranscription`

- A speech recognition result corresponding to a portion of the audio.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_SpeechTranscriptionConfig`

- Config for SPEECH_TRANSCRIPTION.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_TextAnnotation`

- Annotations related to one detected OCR text snippet. This will contain the corresponding text, confidence value, and frame level information for each detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_TextDetectionConfig`

- Config for TEXT_DETECTION.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_TextFrame`

- Video frame level annotation results for text annotation (OCR). Contains information regarding timestamp and bounding box locations for the frames containing detected OCR text snippets.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_TextSegment`

- Video segment level annotation results for text detection.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_TimestampedObject`

- For tracking related features. An object at time_offset with attributes, and located with normalized_bounding_box.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_Track`

- A track of an object instance.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_VideoAnnotationProgress`

- Annotation progress for a single video.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_VideoAnnotationResults`

- Annotation results for a single video.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_VideoContext`

- Video context and/or feature-specific parameters.
- Version: v1p1beta1

### `GoogleCloudVideointelligenceV1p1beta1_VideoSegment`

- Video segment.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p1beta1_WordInfo`

- Word-specific information for recognized words. Word information is only included in the response when certain request parameters are set, such as `enable_word_time_offsets`.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_AnnotateVideoProgress`

- Video annotation progress. Included in the `metadata` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_AnnotateVideoRequest`

- Video annotation request.
- Version: v1p2beta1

### `GoogleCloudVideointelligenceV1p2beta1_AnnotateVideoResponse`

- Video annotation response. Included in the `response` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_DetectedAttribute`

- A generic detected attribute represented by name in string format.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_DetectedLandmark`

- A generic detected landmark represented by name in string format and a 2D location.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_Entity`

- Detected entity from video analysis.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_ExplicitContentAnnotation`

- Explicit content annotation (based on per-frame visual signals only). If no explicit content has been detected in a frame, no annotations are present for that frame.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_ExplicitContentDetectionConfig`

- Config for EXPLICIT_CONTENT_DETECTION.
- Version: v1p2beta1

### `GoogleCloudVideointelligenceV1p2beta1_ExplicitContentFrame`

- Video frame level annotation results for explicit content.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_ExportToOutputUriStatus`

- Status of exporting annotation response to user specified `output_uri`.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_FaceAnnotation`

- Deprecated. No effect.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_FaceDetectionAnnotation`

- Face detection annotation.
- Version: v1 (same fields in v1p3beta1, v1p2beta1, v1p1beta1, v1beta2)

### `GoogleCloudVideointelligenceV1p2beta1_FaceDetectionConfig`

- Config for FACE_DETECTION.
- Version: v1p2beta1

### Shape of `GoogleCloudVideointelligenceV1_AnnotateVideoProgress`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "annotationProgress": "array<GoogleCloudVideointelligenceV1_VideoAnnotationProgress>"
}
```

### Example `GoogleCloudVideointelligenceV1_AnnotateVideoProgress` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "annotationProgress": []
}
```

## Options / Props

### `GoogleCloudVideointelligenceV1_AnnotateVideoProgress` fields

| Field | Type | Description |
|---|---|---|
| `annotationProgress` | `array<GoogleCloudVideointelligenceV1_VideoAnnotationProgress>` | Progress metadata for all videos specified in `AnnotateVideoRequest`. |

### `GoogleCloudVideointelligenceV1_AnnotateVideoRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<string enum>` | Required. Requested video annotation features. Values: `FEATURE_UNSPECIFIED`, `LABEL_DETECTION`, `SHOT_CHANGE_DETECTION`, `EXPLICIT_CONTENT_DETECTION`, `FACE_DETECTION`, `SPEECH_TRANSCRIPTION`, `TEXT_DETECTION`, `OBJECT_TRACKING`, `LOGO_RECOGNITION`, `PERSON_DETECTION`. |
| `inputContent` | string (byte) | The video data bytes. If unset, the input video(s) should be specified via the `input_uri`. If set, `input_uri` must be unset. |
| `inputUri` | string | Input video location. Currently, only Cloud Storage (https://cloud.google.com/storage/) URIs are supported. URIs must be specified in the following format: `gs://bucket-id/object-id` (other URI formats return google.rpc.Code.INVALID_ARGUMENT). For more information, see Request URIs (https://cloud.google.com/storage/docs/request-endpoints). To identify multiple videos, a video URI may include wildcards in the `object-id`. Supported wildcards: '\*' to match 0 or more characters; '?' to match 1 character. If unset, the input video should be embedded in the request as `input_content`. If set, `input_content` must be unset. |
| `locationId` | string | Optional. Cloud region where annotation should take place. Supported cloud regions are: `us-east1`, `us-west1`, `europe-west1`, `asia-east1`. If no region is specified, the region will be determined based on video file location. |
| `outputUri` | string | Optional. Location where the output (in JSON format) should be stored. Currently, only Cloud Storage (https://cloud.google.com/storage/) URIs are supported. These must be specified in the following format: `gs://bucket-id/object-id` (other URI formats return google.rpc.Code.INVALID_ARGUMENT). For more information, see Request URIs (https://cloud.google.com/storage/docs/request-endpoints). |
| `videoContext` | GoogleCloudVideointelligenceV1_VideoContext | Additional video context and/or feature-specific parameters. |

### `GoogleCloudVideointelligenceV1_AnnotateVideoResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotationResults` | `array<GoogleCloudVideointelligenceV1_VideoAnnotationResults>` | Annotation results for all videos specified in `AnnotateVideoRequest`. |

### `GoogleCloudVideointelligenceV1_DetectedAttribute` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Detected attribute confidence. Range \[0, 1\]. |
| `name` | string | The name of the attribute, for example, glasses, dark_glasses, mouth_open. A full list of supported type names will be provided in the document. |
| `value` | string | Text value of the detection result. For example, the value for "HairColor" can be "black", "blonde", etc. |

### `GoogleCloudVideointelligenceV1_DetectedLandmark` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence score of the detected landmark. Range \[0, 1\]. |
| `name` | string | The name of this landmark, for example, left_hand, right_shoulder. |
| `point` | GoogleCloudVideointelligenceV1_NormalizedVertex | The 2D point of the detected landmark using the normalized image coordinate system. The normalized coordinates have the range from 0 to 1. |

### `GoogleCloudVideointelligenceV1_Entity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Textual description, e.g., `Fixed-gear bicycle`. |
| `entityId` | string | Opaque entity ID. Some IDs may be available in Google Knowledge Graph Search API (https://developers.google.com/knowledge-graph/). |
| `languageCode` | string | Language code for `description` in BCP-47 format. |

### `GoogleCloudVideointelligenceV1_ExplicitContentAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `frames` | `array<GoogleCloudVideointelligenceV1_ExplicitContentFrame>` | All video frames where explicit content was detected. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1_ExplicitContentDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for explicit content detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1_ExplicitContentFrame` fields

| Field | Type | Description |
|---|---|---|
| `pornographyLikelihood` | string enum | Likelihood of the pornography content.. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1_ExportToOutputUriStatus` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. State of the `output_uri` export. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |
| `status` | GoogleRpc_Status | Output only. Only set if state is FAILED. |

### `GoogleCloudVideointelligenceV1_FaceAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `frames` | `array<GoogleCloudVideointelligenceV1_FaceFrame>` | All video frames where a face was detected. |
| `segments` | `array<GoogleCloudVideointelligenceV1_FaceSegment>` | All video segments where a face was detected. |
| `thumbnail` | string (byte) | Thumbnail of a representative face view (in JPEG format). |

### `GoogleCloudVideointelligenceV1_FaceDetectionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `thumbnail` | string (byte) | The thumbnail of a person's face. |
| `tracks` | `array<GoogleCloudVideointelligenceV1_Track>` | The face tracks with attributes. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1_FaceDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `includeAttributes` | boolean | Whether to enable face attributes detection, such as glasses, dark_glasses, mouth_open etc. Ignored if 'include_bounding_boxes' is set to false. |
| `includeBoundingBoxes` | boolean | Whether bounding boxes are included in the face annotation output. |
| `model` | string | Model to use for face detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1_FaceFrame` fields

| Field | Type | Description |
|---|---|---|
| `normalizedBoundingBoxes` | `array<GoogleCloudVideointelligenceV1_NormalizedBoundingBox>` | Normalized Bounding boxes in a frame. There can be more than one boxes if the same face is detected in multiple locations within the current frame. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1_FaceSegment` fields

| Field | Type | Description |
|---|---|---|
| `segment` | GoogleCloudVideointelligenceV1_VideoSegment | Video segment where a face was detected. |

### `GoogleCloudVideointelligenceV1_LabelAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `categoryEntities` | `array<GoogleCloudVideointelligenceV1_Entity>` | Common categories for the detected entity. For example, when the label is `Terrier`, the category is likely `dog`. And in some cases there might be more than one categories e.g., `Terrier` could also be a `pet`. |
| `entity` | GoogleCloudVideointelligenceV1_Entity | Detected entity. |
| `frames` | `array<GoogleCloudVideointelligenceV1_LabelFrame>` | All video frames where a label was detected. |
| `segments` | `array<GoogleCloudVideointelligenceV1_LabelSegment>` | All video segments where a label was detected. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1_LabelDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `frameConfidenceThreshold` | number (float) | The confidence threshold we perform filtering on the labels from frame-level detection. If not set, it is set to 0.4 by default. The valid range for this threshold is \[0.1, 0.9\]. Any value set outside of this range will be clipped. Note: For best results, follow the default threshold. We will update the default threshold everytime when we release a new model. |
| `labelDetectionMode` | string enum | What labels should be detected with LABEL_DETECTION, in addition to video-level labels or segment-level labels. If unspecified, defaults to `SHOT_MODE`. Values: `LABEL_DETECTION_MODE_UNSPECIFIED`, `SHOT_MODE`, `FRAME_MODE`, `SHOT_AND_FRAME_MODE`. |
| `model` | string | Model to use for label detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |
| `stationaryCamera` | boolean | Whether the video has been shot from a stationary (i.e., non-moving) camera. When set to true, might improve detection accuracy for moving objects. Should be used with `SHOT_AND_FRAME_MODE` enabled. |
| `videoConfidenceThreshold` | number (float) | The confidence threshold we perform filtering on the labels from video-level and shot-level detections. If not set, it's set to 0.3 by default. The valid range for this threshold is \[0.1, 0.9\]. Any value set outside of this range will be clipped. Note: For best results, follow the default threshold. We will update the default threshold everytime when we release a new model. |

### `GoogleCloudVideointelligenceV1_LabelFrame` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence that the label is accurate. Range: \[0, 1\]. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1_LabelSegment` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence that the label is accurate. Range: \[0, 1\]. |
| `segment` | GoogleCloudVideointelligenceV1_VideoSegment | Video segment where a label was detected. |

### `GoogleCloudVideointelligenceV1_LogoRecognitionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `entity` | GoogleCloudVideointelligenceV1_Entity | Entity category information to specify the logo class that all the logo tracks within this LogoRecognitionAnnotation are recognized as. |
| `segments` | `array<GoogleCloudVideointelligenceV1_VideoSegment>` | All video segments where the recognized logo appears. There might be multiple instances of the same logo class appearing in one VideoSegment. |
| `tracks` | `array<GoogleCloudVideointelligenceV1_Track>` | All logo tracks where the recognized logo appears. Each track corresponds to one logo instance appearing in consecutive frames. |

### `GoogleCloudVideointelligenceV1_NormalizedBoundingBox` fields

| Field | Type | Description |
|---|---|---|
| `bottom` | number (float) | Bottom Y coordinate. |
| `left` | number (float) | Left X coordinate. |
| `right` | number (float) | Right X coordinate. |
| `top` | number (float) | Top Y coordinate. |

### `GoogleCloudVideointelligenceV1_NormalizedBoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `vertices` | `array<GoogleCloudVideointelligenceV1_NormalizedVertex>` | Normalized vertices of the bounding polygon. |

### `GoogleCloudVideointelligenceV1_NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |

### `GoogleCloudVideointelligenceV1_ObjectTrackingAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Object category's labeling confidence of this track. |
| `entity` | GoogleCloudVideointelligenceV1_Entity | Entity to specify the object category that this track is labeled as. |
| `frames` | `array<GoogleCloudVideointelligenceV1_ObjectTrackingFrame>` | Information corresponding to all frames where this object track appears. Non-streaming batch mode: it may be one or multiple ObjectTrackingFrame messages in frames. Streaming mode: it can only be one ObjectTrackingFrame message in frames. |
| `segment` | GoogleCloudVideointelligenceV1_VideoSegment | Non-streaming batch mode ONLY. Each object track corresponds to one video segment where it appears. |
| `trackId` | string (int64) | Streaming mode ONLY. In streaming mode, we do not know the end time of a tracked object before it is completed. Hence, there is no VideoSegment info returned. Instead, we provide a unique identifiable integer track_id so that the customers can correlate the results of the ongoing ObjectTrackAnnotation of the same track_id over time. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1_ObjectTrackingConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for object tracking. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1_ObjectTrackingFrame` fields

| Field | Type | Description |
|---|---|---|
| `normalizedBoundingBox` | GoogleCloudVideointelligenceV1_NormalizedBoundingBox | The normalized bounding box location of this object track for the frame. |
| `timeOffset` | string (google-duration) | The timestamp of the frame in microseconds. |

### `GoogleCloudVideointelligenceV1_PersonDetectionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `tracks` | `array<GoogleCloudVideointelligenceV1_Track>` | The detected tracks of a person. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1_PersonDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `includeAttributes` | boolean | Whether to enable person attributes detection, such as cloth color (black, blue, etc), type (coat, dress, etc), pattern (plain, floral, etc), hair, etc. Ignored if 'include_bounding_boxes' is set to false. |
| `includeBoundingBoxes` | boolean | Whether bounding boxes are included in the person detection annotation output. |
| `includePoseLandmarks` | boolean | Whether to enable pose landmarks detection. Ignored if 'include_bounding_boxes' is set to false. |

### `GoogleCloudVideointelligenceV1_ShotChangeDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for shot change detection. Supported values: "builtin/stable" (the default if unset), "builtin/latest", and "builtin/legacy". |

### `GoogleCloudVideointelligenceV1_SpeechContext` fields

| Field | Type | Description |
|---|---|---|
| `phrases` | `array<string>` | Optional. A list of strings containing words and phrases "hints" so that the speech recognition is more likely to recognize them. This can be used to improve the accuracy for specific words and phrases, for example, if specific commands are typically spoken by the user. This can also be used to add additional words to the vocabulary of the recognizer. See usage limits (https://cloud.google.com/speech/limits#content). |

### `GoogleCloudVideointelligenceV1_SpeechRecognitionAlternative` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. The confidence estimate between 0.0 and 1.0. A higher number indicates an estimated greater likelihood that the recognized words are correct. This field is set only for the top alternative. This field is not guaranteed to be accurate and users should not rely on it to be always provided. The default of 0.0 is a sentinel value indicating `confidence` was not set. |
| `transcript` | string | Transcript text representing the words that the user spoke. |
| `words` | `array<GoogleCloudVideointelligenceV1_WordInfo>` | Output only. A list of word-specific information for each recognized word. Note: When `enable_speaker_diarization` is set to true, you will see all the words from the beginning of the audio. |

### `GoogleCloudVideointelligenceV1_SpeechTranscription` fields

| Field | Type | Description |
|---|---|---|
| `alternatives` | `array<GoogleCloudVideointelligenceV1_SpeechRecognitionAlternative>` | May contain one or more recognition hypotheses (up to the maximum specified in `max_alternatives`). These alternatives are ordered in terms of accuracy, with the top (first) alternative being the most probable, as ranked by the recognizer. |
| `languageCode` | string | Output only. The BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag of the language in this result. This language code was detected to have the most likelihood of being spoken in the audio. |

### `GoogleCloudVideointelligenceV1_SpeechTranscriptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `audioOutputUriPrefix` | string | Optional. Legacy field. This field must be a Cloud Storage URI prefix. (e.g., `gs://bucket/path/`). |
| `audioTracks` | `array<integer (int32)>` | Optional. For file formats, such as MXF or MKV, supporting multiple audio tracks, specify up to two tracks. Default: track 0. |
| `diarizationSpeakerCount` | integer (int32) | Optional. If set, specifies the estimated number of speakers in the conversation. If not set, defaults to '2'. Ignored unless enable_speaker_diarization is set to true. |
| `enableAutomaticPunctuation` | boolean | Optional. If 'true', adds punctuation to recognition result hypotheses. This feature is only available in select languages. Setting this for requests in other languages has no effect at all. The default 'false' value does not add punctuation to result hypotheses. NOTE: "This is currently offered as an experimental service, complimentary to all users. In the future this may be exclusively available as a premium feature." |
| `enableSpeakerDiarization` | boolean | Optional. If 'true', enables speaker detection for each recognized word in the top alternative of the recognition result using a speaker_tag provided in the WordInfo. Note: When this is true, we send all the words from the beginning of the audio for the top alternative in every consecutive response. This is done in order to improve our speaker tags as our models learn to identify the speakers in the conversation over time. |
| `enableWordConfidence` | boolean | Optional. If `true`, the top result includes a list of words and the confidence for those words. If `false`, no word-level confidence information is returned. The default is `false`. |
| `filterProfanity` | boolean | Optional. If set to `true`, the server will attempt to filter out profanities, replacing all but the initial character in each filtered word with asterisks, e.g. "f\*\*\*". If set to `false` or omitted, profanities won't be filtered out. |
| `languageCode` | string | Required. \*Required\* The language of the supplied audio as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. Example: "en-US". See Language Support (https://cloud.google.com/speech/docs/languages) for a list of the currently supported language codes. |
| `maxAlternatives` | integer (int32) | Optional. Maximum number of recognition hypotheses to be returned. Specifically, the maximum number of `SpeechRecognitionAlternative` messages within each `SpeechTranscription`. The server may return fewer than `max_alternatives`. Valid values are `0`-`30`. A value of `0` or `1` will return a maximum of one. If omitted, will return a maximum of one. |
| `speechContexts` | `array<GoogleCloudVideointelligenceV1_SpeechContext>` | Optional. A means to provide context to assist the speech recognition. |

### `GoogleCloudVideointelligenceV1_TextAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `segments` | `array<GoogleCloudVideointelligenceV1_TextSegment>` | All video segments where OCR detected text appears. |
| `text` | string | The detected text. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1_TextDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `languageHints` | `array<string>` | Language hint can be specified if the language to be detected is known a priori. It can increase the accuracy of the detection. Language hint must be language code in BCP-47 format. Automatic language detection is performed if no hint is provided. |
| `model` | string | Model to use for text detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1_TextFrame` fields

| Field | Type | Description |
|---|---|---|
| `rotatedBoundingBox` | GoogleCloudVideointelligenceV1_NormalizedBoundingPoly | Bounding polygon of the detected text for this frame. |
| `timeOffset` | string (google-duration) | Timestamp of this frame. |

### `GoogleCloudVideointelligenceV1_TextSegment` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence for the track of detected text. It is calculated as the highest over all frames where OCR detected text appears. |
| `frames` | `array<GoogleCloudVideointelligenceV1_TextFrame>` | Information related to the frames where OCR detected text appears. |
| `segment` | GoogleCloudVideointelligenceV1_VideoSegment | Video segment where a text snippet was detected. |

### `GoogleCloudVideointelligenceV1_TimestampedObject` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `array<GoogleCloudVideointelligenceV1_DetectedAttribute>` | Optional. The attributes of the object in the bounding box. |
| `landmarks` | `array<GoogleCloudVideointelligenceV1_DetectedLandmark>` | Optional. The detected landmarks. |
| `normalizedBoundingBox` | GoogleCloudVideointelligenceV1_NormalizedBoundingBox | Normalized Bounding box in a frame, where the object is located. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this object. |

### `GoogleCloudVideointelligenceV1_Track` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `array<GoogleCloudVideointelligenceV1_DetectedAttribute>` | Optional. Attributes in the track level. |
| `confidence` | number (float) | Optional. The confidence score of the tracked object. |
| `segment` | GoogleCloudVideointelligenceV1_VideoSegment | Video segment of a track. |
| `timestampedObjects` | `array<GoogleCloudVideointelligenceV1_TimestampedObject>` | The object with timestamp and attributes per frame in the track. |

### `GoogleCloudVideointelligenceV1_VideoAnnotationProgress` fields

| Field | Type | Description |
|---|---|---|
| `exportStatus` | GoogleCloudVideointelligenceV1_ExportToOutputUriStatus | Status of exporting annotation response to user specified `output_uri`. Only set if `output_uri` is set in the request. |
| `feature` | string enum | Specifies which feature is being tracked if the request contains more than one feature. Values: `FEATURE_UNSPECIFIED`, `LABEL_DETECTION`, `SHOT_CHANGE_DETECTION`, `EXPLICIT_CONTENT_DETECTION`, `FACE_DETECTION`, `SPEECH_TRANSCRIPTION`, `TEXT_DETECTION`, `OBJECT_TRACKING`, `LOGO_RECOGNITION`, `PERSON_DETECTION`. |
| `inputUri` | string | Video file location in Cloud Storage (https://cloud.google.com/storage/). |
| `progressPercent` | integer (int32) | Approximate percentage processed thus far. Guaranteed to be 100 when fully processed. |
| `segment` | GoogleCloudVideointelligenceV1_VideoSegment | Specifies which segment is being tracked if the request contains more than one segment. |
| `startTime` | string (google-datetime) | Time when the request was received. |
| `updateTime` | string (google-datetime) | Time of the most recent update. |

### `GoogleCloudVideointelligenceV1_VideoAnnotationResults` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpc_Status | If set, indicates an error. Note that for a single `AnnotateVideoRequest` some videos may succeed and some may fail. |
| `explicitAnnotation` | GoogleCloudVideointelligenceV1_ExplicitContentAnnotation | Explicit content annotation. |
| `faceAnnotations` | `array<GoogleCloudVideointelligenceV1_FaceAnnotation>` | Deprecated. Please use `face_detection_annotations` instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `faceDetectionAnnotations` (`face_detection_annotations` in the description). |
| `faceDetectionAnnotations` | `array<GoogleCloudVideointelligenceV1_FaceDetectionAnnotation>` | Face detection annotations. |
| `frameLabelAnnotations` | `array<GoogleCloudVideointelligenceV1_LabelAnnotation>` | Label annotations on frame level. There is exactly one element for each unique label. |
| `inputUri` | string | Video file location in Cloud Storage (https://cloud.google.com/storage/). |
| `logoRecognitionAnnotations` | `array<GoogleCloudVideointelligenceV1_LogoRecognitionAnnotation>` | Annotations for list of logos detected, tracked and recognized in video. |
| `objectAnnotations` | `array<GoogleCloudVideointelligenceV1_ObjectTrackingAnnotation>` | Annotations for list of objects detected and tracked in video. |
| `personDetectionAnnotations` | `array<GoogleCloudVideointelligenceV1_PersonDetectionAnnotation>` | Person detection annotations. |
| `segment` | GoogleCloudVideointelligenceV1_VideoSegment | Video segment on which the annotation is run. |
| `segmentLabelAnnotations` | `array<GoogleCloudVideointelligenceV1_LabelAnnotation>` | Topical label annotations on video level or user-specified segment level. There is exactly one element for each unique label. |
| `segmentPresenceLabelAnnotations` | `array<GoogleCloudVideointelligenceV1_LabelAnnotation>` | Presence label annotations on video level or user-specified segment level. There is exactly one element for each unique label. Compared to the existing topical `segment_label_annotations`, this field presents more fine-grained, segment-level labels detected in video content and is made available only when the client sets `LabelDetectionConfig.model` to "builtin/latest" in the request. |
| `shotAnnotations` | `array<GoogleCloudVideointelligenceV1_VideoSegment>` | Shot annotations. Each shot is represented as a video segment. |
| `shotLabelAnnotations` | `array<GoogleCloudVideointelligenceV1_LabelAnnotation>` | Topical label annotations on shot level. There is exactly one element for each unique label. |
| `shotPresenceLabelAnnotations` | `array<GoogleCloudVideointelligenceV1_LabelAnnotation>` | Presence label annotations on shot level. There is exactly one element for each unique label. Compared to the existing topical `shot_label_annotations`, this field presents more fine-grained, shot-level labels detected in video content and is made available only when the client sets `LabelDetectionConfig.model` to "builtin/latest" in the request. |
| `speechTranscriptions` | `array<GoogleCloudVideointelligenceV1_SpeechTranscription>` | Speech transcription. |
| `textAnnotations` | `array<GoogleCloudVideointelligenceV1_TextAnnotation>` | OCR text detection and tracking. Annotations for list of detected text snippets. Each will have list of frame information associated with it. |

### `GoogleCloudVideointelligenceV1_VideoContext` fields

| Field | Type | Description |
|---|---|---|
| `explicitContentDetectionConfig` | GoogleCloudVideointelligenceV1_ExplicitContentDetectionConfig | Config for EXPLICIT_CONTENT_DETECTION. |
| `faceDetectionConfig` | GoogleCloudVideointelligenceV1_FaceDetectionConfig | Config for FACE_DETECTION. |
| `labelDetectionConfig` | GoogleCloudVideointelligenceV1_LabelDetectionConfig | Config for LABEL_DETECTION. |
| `objectTrackingConfig` | GoogleCloudVideointelligenceV1_ObjectTrackingConfig | Config for OBJECT_TRACKING. |
| `personDetectionConfig` | GoogleCloudVideointelligenceV1_PersonDetectionConfig | Config for PERSON_DETECTION. |
| `segments` | `array<GoogleCloudVideointelligenceV1_VideoSegment>` | Video segments to annotate. The segments may overlap and are not required to be contiguous or span the whole video. If unspecified, each video is treated as a single segment. |
| `shotChangeDetectionConfig` | GoogleCloudVideointelligenceV1_ShotChangeDetectionConfig | Config for SHOT_CHANGE_DETECTION. |
| `speechTranscriptionConfig` | GoogleCloudVideointelligenceV1_SpeechTranscriptionConfig | Config for SPEECH_TRANSCRIPTION. |
| `textDetectionConfig` | GoogleCloudVideointelligenceV1_TextDetectionConfig | Config for TEXT_DETECTION. |

### `GoogleCloudVideointelligenceV1_VideoSegment` fields

| Field | Type | Description |
|---|---|---|
| `endTimeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the end of the segment (inclusive). |
| `startTimeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the start of the segment (inclusive). |

### `GoogleCloudVideointelligenceV1_WordInfo` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. The confidence estimate between 0.0 and 1.0. A higher number indicates an estimated greater likelihood that the recognized words are correct. This field is set only for the top alternative. This field is not guaranteed to be accurate and users should not rely on it to be always provided. The default of 0.0 is a sentinel value indicating `confidence` was not set. |
| `endTime` | string (google-duration) | Time offset relative to the beginning of the audio, and corresponding to the end of the spoken word. This field is only set if `enable_word_time_offsets=true` and only in the top hypothesis. This is an experimental feature and the accuracy of the time offset can vary. |
| `speakerLabel` | string | Output only. A distinct string value is assigned for every speaker within the audio. This field specifies which one of those speakers was detected to have spoken this word. |
| `speakerTag` | integer (int32) | Output only. A distinct integer value is assigned for every speaker within the audio. This field specifies which one of those speakers was detected to have spoken this word. Value ranges from 1 up to diarization_speaker_count, and is only set if speaker diarization is enabled. |
| `startTime` | string (google-duration) | Time offset relative to the beginning of the audio, and corresponding to the start of the spoken word. This field is only set if `enable_word_time_offsets=true` and only in the top hypothesis. This is an experimental feature and the accuracy of the time offset can vary. |
| `word` | string | The word corresponding to this set of information. |

### `GoogleCloudVideointelligenceV1beta2_AnnotateVideoProgress` fields

| Field | Type | Description |
|---|---|---|
| `annotationProgress` | `array<GoogleCloudVideointelligenceV1beta2_VideoAnnotationProgress>` | Progress metadata for all videos specified in `AnnotateVideoRequest`. |

### `GoogleCloudVideointelligenceV1beta2_AnnotateVideoRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<string enum>` | Required. Requested video annotation features. Values: `FEATURE_UNSPECIFIED`, `LABEL_DETECTION`, `SHOT_CHANGE_DETECTION`, `EXPLICIT_CONTENT_DETECTION`, `FACE_DETECTION`, `SPEECH_TRANSCRIPTION`, `TEXT_DETECTION`, `OBJECT_TRACKING`, `LOGO_RECOGNITION`, `PERSON_DETECTION`. |
| `inputContent` | string (byte) | The video data bytes. If unset, the input video(s) should be specified via the `input_uri`. If set, `input_uri` must be unset. |
| `inputUri` | string | Input video location. Currently, only Cloud Storage (https://cloud.google.com/storage/) URIs are supported. URIs must be specified in the following format: `gs://bucket-id/object-id` (other URI formats return google.rpc.Code.INVALID_ARGUMENT). For more information, see Request URIs (https://cloud.google.com/storage/docs/request-endpoints). To identify multiple videos, a video URI may include wildcards in the `object-id`. Supported wildcards: '\*' to match 0 or more characters; '?' to match 1 character. If unset, the input video should be embedded in the request as `input_content`. If set, `input_content` must be unset. |
| `locationId` | string | Optional. Cloud region where annotation should take place. Supported cloud regions are: `us-east1`, `us-west1`, `europe-west1`, `asia-east1`. If no region is specified, the region will be determined based on video file location. |
| `outputUri` | string | Optional. Location where the output (in JSON format) should be stored. Currently, only Cloud Storage (https://cloud.google.com/storage/) URIs are supported. These must be specified in the following format: `gs://bucket-id/object-id` (other URI formats return google.rpc.Code.INVALID_ARGUMENT). For more information, see Request URIs (https://cloud.google.com/storage/docs/request-endpoints). |
| `videoContext` | GoogleCloudVideointelligenceV1beta2_VideoContext | Additional video context and/or feature-specific parameters. |

### `GoogleCloudVideointelligenceV1beta2_AnnotateVideoResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotationResults` | `array<GoogleCloudVideointelligenceV1beta2_VideoAnnotationResults>` | Annotation results for all videos specified in `AnnotateVideoRequest`. |

### `GoogleCloudVideointelligenceV1beta2_DetectedAttribute` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Detected attribute confidence. Range \[0, 1\]. |
| `name` | string | The name of the attribute, for example, glasses, dark_glasses, mouth_open. A full list of supported type names will be provided in the document. |
| `value` | string | Text value of the detection result. For example, the value for "HairColor" can be "black", "blonde", etc. |

### `GoogleCloudVideointelligenceV1beta2_DetectedLandmark` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence score of the detected landmark. Range \[0, 1\]. |
| `name` | string | The name of this landmark, for example, left_hand, right_shoulder. |
| `point` | GoogleCloudVideointelligenceV1beta2_NormalizedVertex | The 2D point of the detected landmark using the normalized image coordinate system. The normalized coordinates have the range from 0 to 1. |

### `GoogleCloudVideointelligenceV1beta2_Entity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Textual description, e.g., `Fixed-gear bicycle`. |
| `entityId` | string | Opaque entity ID. Some IDs may be available in Google Knowledge Graph Search API (https://developers.google.com/knowledge-graph/). |
| `languageCode` | string | Language code for `description` in BCP-47 format. |

### `GoogleCloudVideointelligenceV1beta2_ExplicitContentAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `frames` | `array<GoogleCloudVideointelligenceV1beta2_ExplicitContentFrame>` | All video frames where explicit content was detected. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1beta2_ExplicitContentDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for explicit content detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1beta2_ExplicitContentFrame` fields

| Field | Type | Description |
|---|---|---|
| `pornographyLikelihood` | string enum | Likelihood of the pornography content.. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1beta2_ExportToOutputUriStatus` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. State of the `output_uri` export. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |
| `status` | GoogleRpc_Status | Output only. Only set if state is FAILED. |

### `GoogleCloudVideointelligenceV1beta2_FaceAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `frames` | `array<GoogleCloudVideointelligenceV1beta2_FaceFrame>` | All video frames where a face was detected. |
| `segments` | `array<GoogleCloudVideointelligenceV1beta2_FaceSegment>` | All video segments where a face was detected. |
| `thumbnail` | string (byte) | Thumbnail of a representative face view (in JPEG format). |

### `GoogleCloudVideointelligenceV1beta2_FaceDetectionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `thumbnail` | string (byte) | The thumbnail of a person's face. |
| `tracks` | `array<GoogleCloudVideointelligenceV1beta2_Track>` | The face tracks with attributes. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1beta2_FaceDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `includeAttributes` | boolean | Whether to enable face attributes detection, such as glasses, dark_glasses, mouth_open etc. Ignored if 'include_bounding_boxes' is set to false. |
| `includeBoundingBoxes` | boolean | Whether bounding boxes are included in the face annotation output. |
| `model` | string | Model to use for face detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1beta2_FaceFrame` fields

| Field | Type | Description |
|---|---|---|
| `normalizedBoundingBoxes` | `array<GoogleCloudVideointelligenceV1beta2_NormalizedBoundingBox>` | Normalized Bounding boxes in a frame. There can be more than one boxes if the same face is detected in multiple locations within the current frame. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1beta2_FaceSegment` fields

| Field | Type | Description |
|---|---|---|
| `segment` | GoogleCloudVideointelligenceV1beta2_VideoSegment | Video segment where a face was detected. |

### `GoogleCloudVideointelligenceV1beta2_LabelAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `categoryEntities` | `array<GoogleCloudVideointelligenceV1beta2_Entity>` | Common categories for the detected entity. For example, when the label is `Terrier`, the category is likely `dog`. And in some cases there might be more than one categories e.g., `Terrier` could also be a `pet`. |
| `entity` | GoogleCloudVideointelligenceV1beta2_Entity | Detected entity. |
| `frames` | `array<GoogleCloudVideointelligenceV1beta2_LabelFrame>` | All video frames where a label was detected. |
| `segments` | `array<GoogleCloudVideointelligenceV1beta2_LabelSegment>` | All video segments where a label was detected. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1beta2_LabelDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `frameConfidenceThreshold` | number (float) | The confidence threshold we perform filtering on the labels from frame-level detection. If not set, it is set to 0.4 by default. The valid range for this threshold is \[0.1, 0.9\]. Any value set outside of this range will be clipped. Note: For best results, follow the default threshold. We will update the default threshold everytime when we release a new model. |
| `labelDetectionMode` | string enum | What labels should be detected with LABEL_DETECTION, in addition to video-level labels or segment-level labels. If unspecified, defaults to `SHOT_MODE`. Values: `LABEL_DETECTION_MODE_UNSPECIFIED`, `SHOT_MODE`, `FRAME_MODE`, `SHOT_AND_FRAME_MODE`. |
| `model` | string | Model to use for label detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |
| `stationaryCamera` | boolean | Whether the video has been shot from a stationary (i.e., non-moving) camera. When set to true, might improve detection accuracy for moving objects. Should be used with `SHOT_AND_FRAME_MODE` enabled. |
| `videoConfidenceThreshold` | number (float) | The confidence threshold we perform filtering on the labels from video-level and shot-level detections. If not set, it's set to 0.3 by default. The valid range for this threshold is \[0.1, 0.9\]. Any value set outside of this range will be clipped. Note: For best results, follow the default threshold. We will update the default threshold everytime when we release a new model. |

### `GoogleCloudVideointelligenceV1beta2_LabelFrame` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence that the label is accurate. Range: \[0, 1\]. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1beta2_LabelSegment` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence that the label is accurate. Range: \[0, 1\]. |
| `segment` | GoogleCloudVideointelligenceV1beta2_VideoSegment | Video segment where a label was detected. |

### `GoogleCloudVideointelligenceV1beta2_LogoRecognitionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `entity` | GoogleCloudVideointelligenceV1beta2_Entity | Entity category information to specify the logo class that all the logo tracks within this LogoRecognitionAnnotation are recognized as. |
| `segments` | `array<GoogleCloudVideointelligenceV1beta2_VideoSegment>` | All video segments where the recognized logo appears. There might be multiple instances of the same logo class appearing in one VideoSegment. |
| `tracks` | `array<GoogleCloudVideointelligenceV1beta2_Track>` | All logo tracks where the recognized logo appears. Each track corresponds to one logo instance appearing in consecutive frames. |

### `GoogleCloudVideointelligenceV1beta2_NormalizedBoundingBox` fields

| Field | Type | Description |
|---|---|---|
| `bottom` | number (float) | Bottom Y coordinate. |
| `left` | number (float) | Left X coordinate. |
| `right` | number (float) | Right X coordinate. |
| `top` | number (float) | Top Y coordinate. |

### `GoogleCloudVideointelligenceV1beta2_NormalizedBoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `vertices` | `array<GoogleCloudVideointelligenceV1beta2_NormalizedVertex>` | Normalized vertices of the bounding polygon. |

### `GoogleCloudVideointelligenceV1beta2_NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |

### `GoogleCloudVideointelligenceV1beta2_ObjectTrackingAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Object category's labeling confidence of this track. |
| `entity` | GoogleCloudVideointelligenceV1beta2_Entity | Entity to specify the object category that this track is labeled as. |
| `frames` | `array<GoogleCloudVideointelligenceV1beta2_ObjectTrackingFrame>` | Information corresponding to all frames where this object track appears. Non-streaming batch mode: it may be one or multiple ObjectTrackingFrame messages in frames. Streaming mode: it can only be one ObjectTrackingFrame message in frames. |
| `segment` | GoogleCloudVideointelligenceV1beta2_VideoSegment | Non-streaming batch mode ONLY. Each object track corresponds to one video segment where it appears. |
| `trackId` | string (int64) | Streaming mode ONLY. In streaming mode, we do not know the end time of a tracked object before it is completed. Hence, there is no VideoSegment info returned. Instead, we provide a unique identifiable integer track_id so that the customers can correlate the results of the ongoing ObjectTrackAnnotation of the same track_id over time. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1beta2_ObjectTrackingConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for object tracking. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1beta2_ObjectTrackingFrame` fields

| Field | Type | Description |
|---|---|---|
| `normalizedBoundingBox` | GoogleCloudVideointelligenceV1beta2_NormalizedBoundingBox | The normalized bounding box location of this object track for the frame. |
| `timeOffset` | string (google-duration) | The timestamp of the frame in microseconds. |

### `GoogleCloudVideointelligenceV1beta2_PersonDetectionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `tracks` | `array<GoogleCloudVideointelligenceV1beta2_Track>` | The detected tracks of a person. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1beta2_PersonDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `includeAttributes` | boolean | Whether to enable person attributes detection, such as cloth color (black, blue, etc), type (coat, dress, etc), pattern (plain, floral, etc), hair, etc. Ignored if 'include_bounding_boxes' is set to false. |
| `includeBoundingBoxes` | boolean | Whether bounding boxes are included in the person detection annotation output. |
| `includePoseLandmarks` | boolean | Whether to enable pose landmarks detection. Ignored if 'include_bounding_boxes' is set to false. |

### `GoogleCloudVideointelligenceV1beta2_ShotChangeDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for shot change detection. Supported values: "builtin/stable" (the default if unset), "builtin/latest", and "builtin/legacy". |

### `GoogleCloudVideointelligenceV1beta2_SpeechContext` fields

| Field | Type | Description |
|---|---|---|
| `phrases` | `array<string>` | Optional. A list of strings containing words and phrases "hints" so that the speech recognition is more likely to recognize them. This can be used to improve the accuracy for specific words and phrases, for example, if specific commands are typically spoken by the user. This can also be used to add additional words to the vocabulary of the recognizer. See usage limits (https://cloud.google.com/speech/limits#content). |

### `GoogleCloudVideointelligenceV1beta2_SpeechRecognitionAlternative` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. The confidence estimate between 0.0 and 1.0. A higher number indicates an estimated greater likelihood that the recognized words are correct. This field is set only for the top alternative. This field is not guaranteed to be accurate and users should not rely on it to be always provided. The default of 0.0 is a sentinel value indicating `confidence` was not set. |
| `transcript` | string | Transcript text representing the words that the user spoke. |
| `words` | `array<GoogleCloudVideointelligenceV1beta2_WordInfo>` | Output only. A list of word-specific information for each recognized word. Note: When `enable_speaker_diarization` is set to true, you will see all the words from the beginning of the audio. |

### `GoogleCloudVideointelligenceV1beta2_SpeechTranscription` fields

| Field | Type | Description |
|---|---|---|
| `alternatives` | `array<GoogleCloudVideointelligenceV1beta2_SpeechRecognitionAlternative>` | May contain one or more recognition hypotheses (up to the maximum specified in `max_alternatives`). These alternatives are ordered in terms of accuracy, with the top (first) alternative being the most probable, as ranked by the recognizer. |
| `languageCode` | string | Output only. The BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag of the language in this result. This language code was detected to have the most likelihood of being spoken in the audio. |

### `GoogleCloudVideointelligenceV1beta2_SpeechTranscriptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `audioOutputUriPrefix` | string | Optional. Legacy field. This field must be a Cloud Storage URI prefix. (e.g., `gs://bucket/path/`). |
| `audioTracks` | `array<integer (int32)>` | Optional. For file formats, such as MXF or MKV, supporting multiple audio tracks, specify up to two tracks. Default: track 0. |
| `diarizationSpeakerCount` | integer (int32) | Optional. If set, specifies the estimated number of speakers in the conversation. If not set, defaults to '2'. Ignored unless enable_speaker_diarization is set to true. |
| `enableAutomaticPunctuation` | boolean | Optional. If 'true', adds punctuation to recognition result hypotheses. This feature is only available in select languages. Setting this for requests in other languages has no effect at all. The default 'false' value does not add punctuation to result hypotheses. NOTE: "This is currently offered as an experimental service, complimentary to all users. In the future this may be exclusively available as a premium feature." |
| `enableSpeakerDiarization` | boolean | Optional. If 'true', enables speaker detection for each recognized word in the top alternative of the recognition result using a speaker_tag provided in the WordInfo. Note: When this is true, we send all the words from the beginning of the audio for the top alternative in every consecutive response. This is done in order to improve our speaker tags as our models learn to identify the speakers in the conversation over time. |
| `enableWordConfidence` | boolean | Optional. If `true`, the top result includes a list of words and the confidence for those words. If `false`, no word-level confidence information is returned. The default is `false`. |
| `filterProfanity` | boolean | Optional. If set to `true`, the server will attempt to filter out profanities, replacing all but the initial character in each filtered word with asterisks, e.g. "f\*\*\*". If set to `false` or omitted, profanities won't be filtered out. |
| `languageCode` | string | Required. \*Required\* The language of the supplied audio as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. Example: "en-US". See Language Support (https://cloud.google.com/speech/docs/languages) for a list of the currently supported language codes. |
| `maxAlternatives` | integer (int32) | Optional. Maximum number of recognition hypotheses to be returned. Specifically, the maximum number of `SpeechRecognitionAlternative` messages within each `SpeechTranscription`. The server may return fewer than `max_alternatives`. Valid values are `0`-`30`. A value of `0` or `1` will return a maximum of one. If omitted, will return a maximum of one. |
| `speechContexts` | `array<GoogleCloudVideointelligenceV1beta2_SpeechContext>` | Optional. A means to provide context to assist the speech recognition. |

### `GoogleCloudVideointelligenceV1beta2_TextAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `segments` | `array<GoogleCloudVideointelligenceV1beta2_TextSegment>` | All video segments where OCR detected text appears. |
| `text` | string | The detected text. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1beta2_TextDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `languageHints` | `array<string>` | Language hint can be specified if the language to be detected is known a priori. It can increase the accuracy of the detection. Language hint must be language code in BCP-47 format. Automatic language detection is performed if no hint is provided. |
| `model` | string | Model to use for text detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1beta2_TextFrame` fields

| Field | Type | Description |
|---|---|---|
| `rotatedBoundingBox` | GoogleCloudVideointelligenceV1beta2_NormalizedBoundingPoly | Bounding polygon of the detected text for this frame. |
| `timeOffset` | string (google-duration) | Timestamp of this frame. |

### `GoogleCloudVideointelligenceV1beta2_TextSegment` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence for the track of detected text. It is calculated as the highest over all frames where OCR detected text appears. |
| `frames` | `array<GoogleCloudVideointelligenceV1beta2_TextFrame>` | Information related to the frames where OCR detected text appears. |
| `segment` | GoogleCloudVideointelligenceV1beta2_VideoSegment | Video segment where a text snippet was detected. |

### `GoogleCloudVideointelligenceV1beta2_TimestampedObject` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `array<GoogleCloudVideointelligenceV1beta2_DetectedAttribute>` | Optional. The attributes of the object in the bounding box. |
| `landmarks` | `array<GoogleCloudVideointelligenceV1beta2_DetectedLandmark>` | Optional. The detected landmarks. |
| `normalizedBoundingBox` | GoogleCloudVideointelligenceV1beta2_NormalizedBoundingBox | Normalized Bounding box in a frame, where the object is located. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this object. |

### `GoogleCloudVideointelligenceV1beta2_Track` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `array<GoogleCloudVideointelligenceV1beta2_DetectedAttribute>` | Optional. Attributes in the track level. |
| `confidence` | number (float) | Optional. The confidence score of the tracked object. |
| `segment` | GoogleCloudVideointelligenceV1beta2_VideoSegment | Video segment of a track. |
| `timestampedObjects` | `array<GoogleCloudVideointelligenceV1beta2_TimestampedObject>` | The object with timestamp and attributes per frame in the track. |

### `GoogleCloudVideointelligenceV1beta2_VideoAnnotationProgress` fields

| Field | Type | Description |
|---|---|---|
| `exportStatus` | GoogleCloudVideointelligenceV1beta2_ExportToOutputUriStatus | Status of exporting annotation response to user specified `output_uri`. Only set if `output_uri` is set in the request. |
| `feature` | string enum | Specifies which feature is being tracked if the request contains more than one feature. Values: `FEATURE_UNSPECIFIED`, `LABEL_DETECTION`, `SHOT_CHANGE_DETECTION`, `EXPLICIT_CONTENT_DETECTION`, `FACE_DETECTION`, `SPEECH_TRANSCRIPTION`, `TEXT_DETECTION`, `OBJECT_TRACKING`, `LOGO_RECOGNITION`, `PERSON_DETECTION`. |
| `inputUri` | string | Video file location in Cloud Storage (https://cloud.google.com/storage/). |
| `progressPercent` | integer (int32) | Approximate percentage processed thus far. Guaranteed to be 100 when fully processed. |
| `segment` | GoogleCloudVideointelligenceV1beta2_VideoSegment | Specifies which segment is being tracked if the request contains more than one segment. |
| `startTime` | string (google-datetime) | Time when the request was received. |
| `updateTime` | string (google-datetime) | Time of the most recent update. |

### `GoogleCloudVideointelligenceV1beta2_VideoAnnotationResults` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpc_Status | If set, indicates an error. Note that for a single `AnnotateVideoRequest` some videos may succeed and some may fail. |
| `explicitAnnotation` | GoogleCloudVideointelligenceV1beta2_ExplicitContentAnnotation | Explicit content annotation. |
| `faceAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_FaceAnnotation>` | Deprecated. Please use `face_detection_annotations` instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `faceDetectionAnnotations` (`face_detection_annotations` in the description). |
| `faceDetectionAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_FaceDetectionAnnotation>` | Face detection annotations. |
| `frameLabelAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_LabelAnnotation>` | Label annotations on frame level. There is exactly one element for each unique label. |
| `inputUri` | string | Video file location in Cloud Storage (https://cloud.google.com/storage/). |
| `logoRecognitionAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_LogoRecognitionAnnotation>` | Annotations for list of logos detected, tracked and recognized in video. |
| `objectAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_ObjectTrackingAnnotation>` | Annotations for list of objects detected and tracked in video. |
| `personDetectionAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_PersonDetectionAnnotation>` | Person detection annotations. |
| `segment` | GoogleCloudVideointelligenceV1beta2_VideoSegment | Video segment on which the annotation is run. |
| `segmentLabelAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_LabelAnnotation>` | Topical label annotations on video level or user-specified segment level. There is exactly one element for each unique label. |
| `segmentPresenceLabelAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_LabelAnnotation>` | Presence label annotations on video level or user-specified segment level. There is exactly one element for each unique label. Compared to the existing topical `segment_label_annotations`, this field presents more fine-grained, segment-level labels detected in video content and is made available only when the client sets `LabelDetectionConfig.model` to "builtin/latest" in the request. |
| `shotAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_VideoSegment>` | Shot annotations. Each shot is represented as a video segment. |
| `shotLabelAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_LabelAnnotation>` | Topical label annotations on shot level. There is exactly one element for each unique label. |
| `shotPresenceLabelAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_LabelAnnotation>` | Presence label annotations on shot level. There is exactly one element for each unique label. Compared to the existing topical `shot_label_annotations`, this field presents more fine-grained, shot-level labels detected in video content and is made available only when the client sets `LabelDetectionConfig.model` to "builtin/latest" in the request. |
| `speechTranscriptions` | `array<GoogleCloudVideointelligenceV1beta2_SpeechTranscription>` | Speech transcription. |
| `textAnnotations` | `array<GoogleCloudVideointelligenceV1beta2_TextAnnotation>` | OCR text detection and tracking. Annotations for list of detected text snippets. Each will have list of frame information associated with it. |

### `GoogleCloudVideointelligenceV1beta2_VideoContext` fields

| Field | Type | Description |
|---|---|---|
| `explicitContentDetectionConfig` | GoogleCloudVideointelligenceV1beta2_ExplicitContentDetectionConfig | Config for EXPLICIT_CONTENT_DETECTION. |
| `faceDetectionConfig` | GoogleCloudVideointelligenceV1beta2_FaceDetectionConfig | Config for FACE_DETECTION. |
| `labelDetectionConfig` | GoogleCloudVideointelligenceV1beta2_LabelDetectionConfig | Config for LABEL_DETECTION. |
| `objectTrackingConfig` | GoogleCloudVideointelligenceV1beta2_ObjectTrackingConfig | Config for OBJECT_TRACKING. |
| `personDetectionConfig` | GoogleCloudVideointelligenceV1beta2_PersonDetectionConfig | Config for PERSON_DETECTION. |
| `segments` | `array<GoogleCloudVideointelligenceV1beta2_VideoSegment>` | Video segments to annotate. The segments may overlap and are not required to be contiguous or span the whole video. If unspecified, each video is treated as a single segment. |
| `shotChangeDetectionConfig` | GoogleCloudVideointelligenceV1beta2_ShotChangeDetectionConfig | Config for SHOT_CHANGE_DETECTION. |
| `speechTranscriptionConfig` | GoogleCloudVideointelligenceV1beta2_SpeechTranscriptionConfig | Config for SPEECH_TRANSCRIPTION. |
| `textDetectionConfig` | GoogleCloudVideointelligenceV1beta2_TextDetectionConfig | Config for TEXT_DETECTION. |

### `GoogleCloudVideointelligenceV1beta2_VideoSegment` fields

| Field | Type | Description |
|---|---|---|
| `endTimeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the end of the segment (inclusive). |
| `startTimeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the start of the segment (inclusive). |

### `GoogleCloudVideointelligenceV1beta2_WordInfo` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. The confidence estimate between 0.0 and 1.0. A higher number indicates an estimated greater likelihood that the recognized words are correct. This field is set only for the top alternative. This field is not guaranteed to be accurate and users should not rely on it to be always provided. The default of 0.0 is a sentinel value indicating `confidence` was not set. |
| `endTime` | string (google-duration) | Time offset relative to the beginning of the audio, and corresponding to the end of the spoken word. This field is only set if `enable_word_time_offsets=true` and only in the top hypothesis. This is an experimental feature and the accuracy of the time offset can vary. |
| `speakerLabel` | string | Output only. A distinct string value is assigned for every speaker within the audio. This field specifies which one of those speakers was detected to have spoken this word. |
| `speakerTag` | integer (int32) | Output only. A distinct integer value is assigned for every speaker within the audio. This field specifies which one of those speakers was detected to have spoken this word. Value ranges from 1 up to diarization_speaker_count, and is only set if speaker diarization is enabled. |
| `startTime` | string (google-duration) | Time offset relative to the beginning of the audio, and corresponding to the start of the spoken word. This field is only set if `enable_word_time_offsets=true` and only in the top hypothesis. This is an experimental feature and the accuracy of the time offset can vary. |
| `word` | string | The word corresponding to this set of information. |

### `GoogleCloudVideointelligenceV1p1beta1_AnnotateVideoProgress` fields

| Field | Type | Description |
|---|---|---|
| `annotationProgress` | `array<GoogleCloudVideointelligenceV1p1beta1_VideoAnnotationProgress>` | Progress metadata for all videos specified in `AnnotateVideoRequest`. |

### `GoogleCloudVideointelligenceV1p1beta1_AnnotateVideoRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<string enum>` | Required. Requested video annotation features. Values: `FEATURE_UNSPECIFIED`, `LABEL_DETECTION`, `SHOT_CHANGE_DETECTION`, `EXPLICIT_CONTENT_DETECTION`, `FACE_DETECTION`, `SPEECH_TRANSCRIPTION`, `TEXT_DETECTION`, `OBJECT_TRACKING`, `LOGO_RECOGNITION`, `PERSON_DETECTION`. |
| `inputContent` | string (byte) | The video data bytes. If unset, the input video(s) should be specified via the `input_uri`. If set, `input_uri` must be unset. |
| `inputUri` | string | Input video location. Currently, only Cloud Storage (https://cloud.google.com/storage/) URIs are supported. URIs must be specified in the following format: `gs://bucket-id/object-id` (other URI formats return google.rpc.Code.INVALID_ARGUMENT). For more information, see Request URIs (https://cloud.google.com/storage/docs/request-endpoints). To identify multiple videos, a video URI may include wildcards in the `object-id`. Supported wildcards: '\*' to match 0 or more characters; '?' to match 1 character. If unset, the input video should be embedded in the request as `input_content`. If set, `input_content` must be unset. |
| `locationId` | string | Optional. Cloud region where annotation should take place. Supported cloud regions are: `us-east1`, `us-west1`, `europe-west1`, `asia-east1`. If no region is specified, the region will be determined based on video file location. |
| `outputUri` | string | Optional. Location where the output (in JSON format) should be stored. Currently, only Cloud Storage (https://cloud.google.com/storage/) URIs are supported. These must be specified in the following format: `gs://bucket-id/object-id` (other URI formats return google.rpc.Code.INVALID_ARGUMENT). For more information, see Request URIs (https://cloud.google.com/storage/docs/request-endpoints). |
| `videoContext` | GoogleCloudVideointelligenceV1p1beta1_VideoContext | Additional video context and/or feature-specific parameters. |

### `GoogleCloudVideointelligenceV1p1beta1_AnnotateVideoResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotationResults` | `array<GoogleCloudVideointelligenceV1p1beta1_VideoAnnotationResults>` | Annotation results for all videos specified in `AnnotateVideoRequest`. |

### `GoogleCloudVideointelligenceV1p1beta1_DetectedAttribute` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Detected attribute confidence. Range \[0, 1\]. |
| `name` | string | The name of the attribute, for example, glasses, dark_glasses, mouth_open. A full list of supported type names will be provided in the document. |
| `value` | string | Text value of the detection result. For example, the value for "HairColor" can be "black", "blonde", etc. |

### `GoogleCloudVideointelligenceV1p1beta1_DetectedLandmark` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence score of the detected landmark. Range \[0, 1\]. |
| `name` | string | The name of this landmark, for example, left_hand, right_shoulder. |
| `point` | GoogleCloudVideointelligenceV1p1beta1_NormalizedVertex | The 2D point of the detected landmark using the normalized image coordinate system. The normalized coordinates have the range from 0 to 1. |

### `GoogleCloudVideointelligenceV1p1beta1_Entity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Textual description, e.g., `Fixed-gear bicycle`. |
| `entityId` | string | Opaque entity ID. Some IDs may be available in Google Knowledge Graph Search API (https://developers.google.com/knowledge-graph/). |
| `languageCode` | string | Language code for `description` in BCP-47 format. |

### `GoogleCloudVideointelligenceV1p1beta1_ExplicitContentAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `frames` | `array<GoogleCloudVideointelligenceV1p1beta1_ExplicitContentFrame>` | All video frames where explicit content was detected. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1p1beta1_ExplicitContentDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for explicit content detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1p1beta1_ExplicitContentFrame` fields

| Field | Type | Description |
|---|---|---|
| `pornographyLikelihood` | string enum | Likelihood of the pornography content.. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1p1beta1_ExportToOutputUriStatus` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. State of the `output_uri` export. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |
| `status` | GoogleRpc_Status | Output only. Only set if state is FAILED. |

### `GoogleCloudVideointelligenceV1p1beta1_FaceAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `frames` | `array<GoogleCloudVideointelligenceV1p1beta1_FaceFrame>` | All video frames where a face was detected. |
| `segments` | `array<GoogleCloudVideointelligenceV1p1beta1_FaceSegment>` | All video segments where a face was detected. |
| `thumbnail` | string (byte) | Thumbnail of a representative face view (in JPEG format). |

### `GoogleCloudVideointelligenceV1p1beta1_FaceDetectionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `thumbnail` | string (byte) | The thumbnail of a person's face. |
| `tracks` | `array<GoogleCloudVideointelligenceV1p1beta1_Track>` | The face tracks with attributes. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1p1beta1_FaceDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `includeAttributes` | boolean | Whether to enable face attributes detection, such as glasses, dark_glasses, mouth_open etc. Ignored if 'include_bounding_boxes' is set to false. |
| `includeBoundingBoxes` | boolean | Whether bounding boxes are included in the face annotation output. |
| `model` | string | Model to use for face detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1p1beta1_FaceFrame` fields

| Field | Type | Description |
|---|---|---|
| `normalizedBoundingBoxes` | `array<GoogleCloudVideointelligenceV1p1beta1_NormalizedBoundingBox>` | Normalized Bounding boxes in a frame. There can be more than one boxes if the same face is detected in multiple locations within the current frame. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1p1beta1_FaceSegment` fields

| Field | Type | Description |
|---|---|---|
| `segment` | GoogleCloudVideointelligenceV1p1beta1_VideoSegment | Video segment where a face was detected. |

### `GoogleCloudVideointelligenceV1p1beta1_LabelAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `categoryEntities` | `array<GoogleCloudVideointelligenceV1p1beta1_Entity>` | Common categories for the detected entity. For example, when the label is `Terrier`, the category is likely `dog`. And in some cases there might be more than one categories e.g., `Terrier` could also be a `pet`. |
| `entity` | GoogleCloudVideointelligenceV1p1beta1_Entity | Detected entity. |
| `frames` | `array<GoogleCloudVideointelligenceV1p1beta1_LabelFrame>` | All video frames where a label was detected. |
| `segments` | `array<GoogleCloudVideointelligenceV1p1beta1_LabelSegment>` | All video segments where a label was detected. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1p1beta1_LabelDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `frameConfidenceThreshold` | number (float) | The confidence threshold we perform filtering on the labels from frame-level detection. If not set, it is set to 0.4 by default. The valid range for this threshold is \[0.1, 0.9\]. Any value set outside of this range will be clipped. Note: For best results, follow the default threshold. We will update the default threshold everytime when we release a new model. |
| `labelDetectionMode` | string enum | What labels should be detected with LABEL_DETECTION, in addition to video-level labels or segment-level labels. If unspecified, defaults to `SHOT_MODE`. Values: `LABEL_DETECTION_MODE_UNSPECIFIED`, `SHOT_MODE`, `FRAME_MODE`, `SHOT_AND_FRAME_MODE`. |
| `model` | string | Model to use for label detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |
| `stationaryCamera` | boolean | Whether the video has been shot from a stationary (i.e., non-moving) camera. When set to true, might improve detection accuracy for moving objects. Should be used with `SHOT_AND_FRAME_MODE` enabled. |
| `videoConfidenceThreshold` | number (float) | The confidence threshold we perform filtering on the labels from video-level and shot-level detections. If not set, it's set to 0.3 by default. The valid range for this threshold is \[0.1, 0.9\]. Any value set outside of this range will be clipped. Note: For best results, follow the default threshold. We will update the default threshold everytime when we release a new model. |

### `GoogleCloudVideointelligenceV1p1beta1_LabelFrame` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence that the label is accurate. Range: \[0, 1\]. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1p1beta1_LabelSegment` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence that the label is accurate. Range: \[0, 1\]. |
| `segment` | GoogleCloudVideointelligenceV1p1beta1_VideoSegment | Video segment where a label was detected. |

### `GoogleCloudVideointelligenceV1p1beta1_LogoRecognitionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `entity` | GoogleCloudVideointelligenceV1p1beta1_Entity | Entity category information to specify the logo class that all the logo tracks within this LogoRecognitionAnnotation are recognized as. |
| `segments` | `array<GoogleCloudVideointelligenceV1p1beta1_VideoSegment>` | All video segments where the recognized logo appears. There might be multiple instances of the same logo class appearing in one VideoSegment. |
| `tracks` | `array<GoogleCloudVideointelligenceV1p1beta1_Track>` | All logo tracks where the recognized logo appears. Each track corresponds to one logo instance appearing in consecutive frames. |

### `GoogleCloudVideointelligenceV1p1beta1_NormalizedBoundingBox` fields

| Field | Type | Description |
|---|---|---|
| `bottom` | number (float) | Bottom Y coordinate. |
| `left` | number (float) | Left X coordinate. |
| `right` | number (float) | Right X coordinate. |
| `top` | number (float) | Top Y coordinate. |

### `GoogleCloudVideointelligenceV1p1beta1_NormalizedBoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `vertices` | `array<GoogleCloudVideointelligenceV1p1beta1_NormalizedVertex>` | Normalized vertices of the bounding polygon. |

### `GoogleCloudVideointelligenceV1p1beta1_NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate. |

### `GoogleCloudVideointelligenceV1p1beta1_ObjectTrackingAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Object category's labeling confidence of this track. |
| `entity` | GoogleCloudVideointelligenceV1p1beta1_Entity | Entity to specify the object category that this track is labeled as. |
| `frames` | `array<GoogleCloudVideointelligenceV1p1beta1_ObjectTrackingFrame>` | Information corresponding to all frames where this object track appears. Non-streaming batch mode: it may be one or multiple ObjectTrackingFrame messages in frames. Streaming mode: it can only be one ObjectTrackingFrame message in frames. |
| `segment` | GoogleCloudVideointelligenceV1p1beta1_VideoSegment | Non-streaming batch mode ONLY. Each object track corresponds to one video segment where it appears. |
| `trackId` | string (int64) | Streaming mode ONLY. In streaming mode, we do not know the end time of a tracked object before it is completed. Hence, there is no VideoSegment info returned. Instead, we provide a unique identifiable integer track_id so that the customers can correlate the results of the ongoing ObjectTrackAnnotation of the same track_id over time. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1p1beta1_ObjectTrackingConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for object tracking. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1p1beta1_ObjectTrackingFrame` fields

| Field | Type | Description |
|---|---|---|
| `normalizedBoundingBox` | GoogleCloudVideointelligenceV1p1beta1_NormalizedBoundingBox | The normalized bounding box location of this object track for the frame. |
| `timeOffset` | string (google-duration) | The timestamp of the frame in microseconds. |

### `GoogleCloudVideointelligenceV1p1beta1_PersonDetectionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `tracks` | `array<GoogleCloudVideointelligenceV1p1beta1_Track>` | The detected tracks of a person. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1p1beta1_PersonDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `includeAttributes` | boolean | Whether to enable person attributes detection, such as cloth color (black, blue, etc), type (coat, dress, etc), pattern (plain, floral, etc), hair, etc. Ignored if 'include_bounding_boxes' is set to false. |
| `includeBoundingBoxes` | boolean | Whether bounding boxes are included in the person detection annotation output. |
| `includePoseLandmarks` | boolean | Whether to enable pose landmarks detection. Ignored if 'include_bounding_boxes' is set to false. |

### `GoogleCloudVideointelligenceV1p1beta1_ShotChangeDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for shot change detection. Supported values: "builtin/stable" (the default if unset), "builtin/latest", and "builtin/legacy". |

### `GoogleCloudVideointelligenceV1p1beta1_SpeechContext` fields

| Field | Type | Description |
|---|---|---|
| `phrases` | `array<string>` | Optional. A list of strings containing words and phrases "hints" so that the speech recognition is more likely to recognize them. This can be used to improve the accuracy for specific words and phrases, for example, if specific commands are typically spoken by the user. This can also be used to add additional words to the vocabulary of the recognizer. See usage limits (https://cloud.google.com/speech/limits#content). |

### `GoogleCloudVideointelligenceV1p1beta1_SpeechRecognitionAlternative` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. The confidence estimate between 0.0 and 1.0. A higher number indicates an estimated greater likelihood that the recognized words are correct. This field is set only for the top alternative. This field is not guaranteed to be accurate and users should not rely on it to be always provided. The default of 0.0 is a sentinel value indicating `confidence` was not set. |
| `transcript` | string | Transcript text representing the words that the user spoke. |
| `words` | `array<GoogleCloudVideointelligenceV1p1beta1_WordInfo>` | Output only. A list of word-specific information for each recognized word. Note: When `enable_speaker_diarization` is set to true, you will see all the words from the beginning of the audio. |

### `GoogleCloudVideointelligenceV1p1beta1_SpeechTranscription` fields

| Field | Type | Description |
|---|---|---|
| `alternatives` | `array<GoogleCloudVideointelligenceV1p1beta1_SpeechRecognitionAlternative>` | May contain one or more recognition hypotheses (up to the maximum specified in `max_alternatives`). These alternatives are ordered in terms of accuracy, with the top (first) alternative being the most probable, as ranked by the recognizer. |
| `languageCode` | string | Output only. The BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag of the language in this result. This language code was detected to have the most likelihood of being spoken in the audio. |

### `GoogleCloudVideointelligenceV1p1beta1_SpeechTranscriptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `audioOutputUriPrefix` | string | Optional. Legacy field. This field must be a Cloud Storage URI prefix. (e.g., `gs://bucket/path/`). |
| `audioTracks` | `array<integer (int32)>` | Optional. For file formats, such as MXF or MKV, supporting multiple audio tracks, specify up to two tracks. Default: track 0. |
| `diarizationSpeakerCount` | integer (int32) | Optional. If set, specifies the estimated number of speakers in the conversation. If not set, defaults to '2'. Ignored unless enable_speaker_diarization is set to true. |
| `enableAutomaticPunctuation` | boolean | Optional. If 'true', adds punctuation to recognition result hypotheses. This feature is only available in select languages. Setting this for requests in other languages has no effect at all. The default 'false' value does not add punctuation to result hypotheses. NOTE: "This is currently offered as an experimental service, complimentary to all users. In the future this may be exclusively available as a premium feature." |
| `enableSpeakerDiarization` | boolean | Optional. If 'true', enables speaker detection for each recognized word in the top alternative of the recognition result using a speaker_tag provided in the WordInfo. Note: When this is true, we send all the words from the beginning of the audio for the top alternative in every consecutive response. This is done in order to improve our speaker tags as our models learn to identify the speakers in the conversation over time. |
| `enableWordConfidence` | boolean | Optional. If `true`, the top result includes a list of words and the confidence for those words. If `false`, no word-level confidence information is returned. The default is `false`. |
| `filterProfanity` | boolean | Optional. If set to `true`, the server will attempt to filter out profanities, replacing all but the initial character in each filtered word with asterisks, e.g. "f\*\*\*". If set to `false` or omitted, profanities won't be filtered out. |
| `languageCode` | string | Required. \*Required\* The language of the supplied audio as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. Example: "en-US". See Language Support (https://cloud.google.com/speech/docs/languages) for a list of the currently supported language codes. |
| `maxAlternatives` | integer (int32) | Optional. Maximum number of recognition hypotheses to be returned. Specifically, the maximum number of `SpeechRecognitionAlternative` messages within each `SpeechTranscription`. The server may return fewer than `max_alternatives`. Valid values are `0`-`30`. A value of `0` or `1` will return a maximum of one. If omitted, will return a maximum of one. |
| `speechContexts` | `array<GoogleCloudVideointelligenceV1p1beta1_SpeechContext>` | Optional. A means to provide context to assist the speech recognition. |

### `GoogleCloudVideointelligenceV1p1beta1_TextAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `segments` | `array<GoogleCloudVideointelligenceV1p1beta1_TextSegment>` | All video segments where OCR detected text appears. |
| `text` | string | The detected text. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1p1beta1_TextDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `languageHints` | `array<string>` | Language hint can be specified if the language to be detected is known a priori. It can increase the accuracy of the detection. Language hint must be language code in BCP-47 format. Automatic language detection is performed if no hint is provided. |
| `model` | string | Model to use for text detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1p1beta1_TextFrame` fields

| Field | Type | Description |
|---|---|---|
| `rotatedBoundingBox` | GoogleCloudVideointelligenceV1p1beta1_NormalizedBoundingPoly | Bounding polygon of the detected text for this frame. |
| `timeOffset` | string (google-duration) | Timestamp of this frame. |

### `GoogleCloudVideointelligenceV1p1beta1_TextSegment` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence for the track of detected text. It is calculated as the highest over all frames where OCR detected text appears. |
| `frames` | `array<GoogleCloudVideointelligenceV1p1beta1_TextFrame>` | Information related to the frames where OCR detected text appears. |
| `segment` | GoogleCloudVideointelligenceV1p1beta1_VideoSegment | Video segment where a text snippet was detected. |

### `GoogleCloudVideointelligenceV1p1beta1_TimestampedObject` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `array<GoogleCloudVideointelligenceV1p1beta1_DetectedAttribute>` | Optional. The attributes of the object in the bounding box. |
| `landmarks` | `array<GoogleCloudVideointelligenceV1p1beta1_DetectedLandmark>` | Optional. The detected landmarks. |
| `normalizedBoundingBox` | GoogleCloudVideointelligenceV1p1beta1_NormalizedBoundingBox | Normalized Bounding box in a frame, where the object is located. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this object. |

### `GoogleCloudVideointelligenceV1p1beta1_Track` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `array<GoogleCloudVideointelligenceV1p1beta1_DetectedAttribute>` | Optional. Attributes in the track level. |
| `confidence` | number (float) | Optional. The confidence score of the tracked object. |
| `segment` | GoogleCloudVideointelligenceV1p1beta1_VideoSegment | Video segment of a track. |
| `timestampedObjects` | `array<GoogleCloudVideointelligenceV1p1beta1_TimestampedObject>` | The object with timestamp and attributes per frame in the track. |

### `GoogleCloudVideointelligenceV1p1beta1_VideoAnnotationProgress` fields

| Field | Type | Description |
|---|---|---|
| `exportStatus` | GoogleCloudVideointelligenceV1p1beta1_ExportToOutputUriStatus | Status of exporting annotation response to user specified `output_uri`. Only set if `output_uri` is set in the request. |
| `feature` | string enum | Specifies which feature is being tracked if the request contains more than one feature. Values: `FEATURE_UNSPECIFIED`, `LABEL_DETECTION`, `SHOT_CHANGE_DETECTION`, `EXPLICIT_CONTENT_DETECTION`, `FACE_DETECTION`, `SPEECH_TRANSCRIPTION`, `TEXT_DETECTION`, `OBJECT_TRACKING`, `LOGO_RECOGNITION`, `PERSON_DETECTION`. |
| `inputUri` | string | Video file location in Cloud Storage (https://cloud.google.com/storage/). |
| `progressPercent` | integer (int32) | Approximate percentage processed thus far. Guaranteed to be 100 when fully processed. |
| `segment` | GoogleCloudVideointelligenceV1p1beta1_VideoSegment | Specifies which segment is being tracked if the request contains more than one segment. |
| `startTime` | string (google-datetime) | Time when the request was received. |
| `updateTime` | string (google-datetime) | Time of the most recent update. |

### `GoogleCloudVideointelligenceV1p1beta1_VideoAnnotationResults` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpc_Status | If set, indicates an error. Note that for a single `AnnotateVideoRequest` some videos may succeed and some may fail. |
| `explicitAnnotation` | GoogleCloudVideointelligenceV1p1beta1_ExplicitContentAnnotation | Explicit content annotation. |
| `faceAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_FaceAnnotation>` | Deprecated. Please use `face_detection_annotations` instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `faceDetectionAnnotations` (`face_detection_annotations` in the description). |
| `faceDetectionAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_FaceDetectionAnnotation>` | Face detection annotations. |
| `frameLabelAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_LabelAnnotation>` | Label annotations on frame level. There is exactly one element for each unique label. |
| `inputUri` | string | Video file location in Cloud Storage (https://cloud.google.com/storage/). |
| `logoRecognitionAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_LogoRecognitionAnnotation>` | Annotations for list of logos detected, tracked and recognized in video. |
| `objectAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_ObjectTrackingAnnotation>` | Annotations for list of objects detected and tracked in video. |
| `personDetectionAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_PersonDetectionAnnotation>` | Person detection annotations. |
| `segment` | GoogleCloudVideointelligenceV1p1beta1_VideoSegment | Video segment on which the annotation is run. |
| `segmentLabelAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_LabelAnnotation>` | Topical label annotations on video level or user-specified segment level. There is exactly one element for each unique label. |
| `segmentPresenceLabelAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_LabelAnnotation>` | Presence label annotations on video level or user-specified segment level. There is exactly one element for each unique label. Compared to the existing topical `segment_label_annotations`, this field presents more fine-grained, segment-level labels detected in video content and is made available only when the client sets `LabelDetectionConfig.model` to "builtin/latest" in the request. |
| `shotAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_VideoSegment>` | Shot annotations. Each shot is represented as a video segment. |
| `shotLabelAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_LabelAnnotation>` | Topical label annotations on shot level. There is exactly one element for each unique label. |
| `shotPresenceLabelAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_LabelAnnotation>` | Presence label annotations on shot level. There is exactly one element for each unique label. Compared to the existing topical `shot_label_annotations`, this field presents more fine-grained, shot-level labels detected in video content and is made available only when the client sets `LabelDetectionConfig.model` to "builtin/latest" in the request. |
| `speechTranscriptions` | `array<GoogleCloudVideointelligenceV1p1beta1_SpeechTranscription>` | Speech transcription. |
| `textAnnotations` | `array<GoogleCloudVideointelligenceV1p1beta1_TextAnnotation>` | OCR text detection and tracking. Annotations for list of detected text snippets. Each will have list of frame information associated with it. |

### `GoogleCloudVideointelligenceV1p1beta1_VideoContext` fields

| Field | Type | Description |
|---|---|---|
| `explicitContentDetectionConfig` | GoogleCloudVideointelligenceV1p1beta1_ExplicitContentDetectionConfig | Config for EXPLICIT_CONTENT_DETECTION. |
| `faceDetectionConfig` | GoogleCloudVideointelligenceV1p1beta1_FaceDetectionConfig | Config for FACE_DETECTION. |
| `labelDetectionConfig` | GoogleCloudVideointelligenceV1p1beta1_LabelDetectionConfig | Config for LABEL_DETECTION. |
| `objectTrackingConfig` | GoogleCloudVideointelligenceV1p1beta1_ObjectTrackingConfig | Config for OBJECT_TRACKING. |
| `personDetectionConfig` | GoogleCloudVideointelligenceV1p1beta1_PersonDetectionConfig | Config for PERSON_DETECTION. |
| `segments` | `array<GoogleCloudVideointelligenceV1p1beta1_VideoSegment>` | Video segments to annotate. The segments may overlap and are not required to be contiguous or span the whole video. If unspecified, each video is treated as a single segment. |
| `shotChangeDetectionConfig` | GoogleCloudVideointelligenceV1p1beta1_ShotChangeDetectionConfig | Config for SHOT_CHANGE_DETECTION. |
| `speechTranscriptionConfig` | GoogleCloudVideointelligenceV1p1beta1_SpeechTranscriptionConfig | Config for SPEECH_TRANSCRIPTION. |
| `textDetectionConfig` | GoogleCloudVideointelligenceV1p1beta1_TextDetectionConfig | Config for TEXT_DETECTION. |

### `GoogleCloudVideointelligenceV1p1beta1_VideoSegment` fields

| Field | Type | Description |
|---|---|---|
| `endTimeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the end of the segment (inclusive). |
| `startTimeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the start of the segment (inclusive). |

### `GoogleCloudVideointelligenceV1p1beta1_WordInfo` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Output only. The confidence estimate between 0.0 and 1.0. A higher number indicates an estimated greater likelihood that the recognized words are correct. This field is set only for the top alternative. This field is not guaranteed to be accurate and users should not rely on it to be always provided. The default of 0.0 is a sentinel value indicating `confidence` was not set. |
| `endTime` | string (google-duration) | Time offset relative to the beginning of the audio, and corresponding to the end of the spoken word. This field is only set if `enable_word_time_offsets=true` and only in the top hypothesis. This is an experimental feature and the accuracy of the time offset can vary. |
| `speakerLabel` | string | Output only. A distinct string value is assigned for every speaker within the audio. This field specifies which one of those speakers was detected to have spoken this word. |
| `speakerTag` | integer (int32) | Output only. A distinct integer value is assigned for every speaker within the audio. This field specifies which one of those speakers was detected to have spoken this word. Value ranges from 1 up to diarization_speaker_count, and is only set if speaker diarization is enabled. |
| `startTime` | string (google-duration) | Time offset relative to the beginning of the audio, and corresponding to the start of the spoken word. This field is only set if `enable_word_time_offsets=true` and only in the top hypothesis. This is an experimental feature and the accuracy of the time offset can vary. |
| `word` | string | The word corresponding to this set of information. |

### `GoogleCloudVideointelligenceV1p2beta1_AnnotateVideoProgress` fields

| Field | Type | Description |
|---|---|---|
| `annotationProgress` | `array<GoogleCloudVideointelligenceV1p2beta1_VideoAnnotationProgress>` | Progress metadata for all videos specified in `AnnotateVideoRequest`. |

### `GoogleCloudVideointelligenceV1p2beta1_AnnotateVideoRequest` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<string enum>` | Required. Requested video annotation features. Values: `FEATURE_UNSPECIFIED`, `LABEL_DETECTION`, `SHOT_CHANGE_DETECTION`, `EXPLICIT_CONTENT_DETECTION`, `FACE_DETECTION`, `SPEECH_TRANSCRIPTION`, `TEXT_DETECTION`, `OBJECT_TRACKING`, `LOGO_RECOGNITION`, `PERSON_DETECTION`. |
| `inputContent` | string (byte) | The video data bytes. If unset, the input video(s) should be specified via the `input_uri`. If set, `input_uri` must be unset. |
| `inputUri` | string | Input video location. Currently, only Cloud Storage (https://cloud.google.com/storage/) URIs are supported. URIs must be specified in the following format: `gs://bucket-id/object-id` (other URI formats return google.rpc.Code.INVALID_ARGUMENT). For more information, see Request URIs (https://cloud.google.com/storage/docs/request-endpoints). To identify multiple videos, a video URI may include wildcards in the `object-id`. Supported wildcards: '\*' to match 0 or more characters; '?' to match 1 character. If unset, the input video should be embedded in the request as `input_content`. If set, `input_content` must be unset. |
| `locationId` | string | Optional. Cloud region where annotation should take place. Supported cloud regions are: `us-east1`, `us-west1`, `europe-west1`, `asia-east1`. If no region is specified, the region will be determined based on video file location. |
| `outputUri` | string | Optional. Location where the output (in JSON format) should be stored. Currently, only Cloud Storage (https://cloud.google.com/storage/) URIs are supported. These must be specified in the following format: `gs://bucket-id/object-id` (other URI formats return google.rpc.Code.INVALID_ARGUMENT). For more information, see Request URIs (https://cloud.google.com/storage/docs/request-endpoints). |
| `videoContext` | GoogleCloudVideointelligenceV1p2beta1_VideoContext | Additional video context and/or feature-specific parameters. |

### `GoogleCloudVideointelligenceV1p2beta1_AnnotateVideoResponse` fields

| Field | Type | Description |
|---|---|---|
| `annotationResults` | `array<GoogleCloudVideointelligenceV1p2beta1_VideoAnnotationResults>` | Annotation results for all videos specified in `AnnotateVideoRequest`. |

### `GoogleCloudVideointelligenceV1p2beta1_DetectedAttribute` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Detected attribute confidence. Range \[0, 1\]. |
| `name` | string | The name of the attribute, for example, glasses, dark_glasses, mouth_open. A full list of supported type names will be provided in the document. |
| `value` | string | Text value of the detection result. For example, the value for "HairColor" can be "black", "blonde", etc. |

### `GoogleCloudVideointelligenceV1p2beta1_DetectedLandmark` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence score of the detected landmark. Range \[0, 1\]. |
| `name` | string | The name of this landmark, for example, left_hand, right_shoulder. |
| `point` | GoogleCloudVideointelligenceV1p2beta1_NormalizedVertex | The 2D point of the detected landmark using the normalized image coordinate system. The normalized coordinates have the range from 0 to 1. |

### `GoogleCloudVideointelligenceV1p2beta1_Entity` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Textual description, e.g., `Fixed-gear bicycle`. |
| `entityId` | string | Opaque entity ID. Some IDs may be available in Google Knowledge Graph Search API (https://developers.google.com/knowledge-graph/). |
| `languageCode` | string | Language code for `description` in BCP-47 format. |

### `GoogleCloudVideointelligenceV1p2beta1_ExplicitContentAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `frames` | `array<GoogleCloudVideointelligenceV1p2beta1_ExplicitContentFrame>` | All video frames where explicit content was detected. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1p2beta1_ExplicitContentDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | Model to use for explicit content detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

### `GoogleCloudVideointelligenceV1p2beta1_ExplicitContentFrame` fields

| Field | Type | Description |
|---|---|---|
| `pornographyLikelihood` | string enum | Likelihood of the pornography content.. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `timeOffset` | string (google-duration) | Time-offset, relative to the beginning of the video, corresponding to the video frame for this location. |

### `GoogleCloudVideointelligenceV1p2beta1_ExportToOutputUriStatus` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. State of the `output_uri` export. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |
| `status` | GoogleRpc_Status | Output only. Only set if state is FAILED. |

### `GoogleCloudVideointelligenceV1p2beta1_FaceAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `frames` | `array<GoogleCloudVideointelligenceV1p2beta1_FaceFrame>` | All video frames where a face was detected. |
| `segments` | `array<GoogleCloudVideointelligenceV1p2beta1_FaceSegment>` | All video segments where a face was detected. |
| `thumbnail` | string (byte) | Thumbnail of a representative face view (in JPEG format). |

### `GoogleCloudVideointelligenceV1p2beta1_FaceDetectionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `thumbnail` | string (byte) | The thumbnail of a person's face. |
| `tracks` | `array<GoogleCloudVideointelligenceV1p2beta1_Track>` | The face tracks with attributes. |
| `version` | string | Feature version. |

### `GoogleCloudVideointelligenceV1p2beta1_FaceDetectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `includeAttributes` | boolean | Whether to enable face attributes detection, such as glasses, dark_glasses, mouth_open etc. Ignored if 'include_bounding_boxes' is set to false. |
| `includeBoundingBoxes` | boolean | Whether bounding boxes are included in the face annotation output. |
| `model` | string | Model to use for face detection. Supported values: "builtin/stable" (the default if unset) and "builtin/latest". |

## Notes

- Generated from the Discovery document(s) v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2 of `videointelligence` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/videointelligence.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1.json, v1p3beta1 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1p3beta1.json, v1p2beta1 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1p2beta1.json, v1p1beta1 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1p1beta1.json, v1beta2 (revision 20260304) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/videointelligence.v1beta2.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudVideointelligenceV1_FaceAnnotation` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (the schema; its Discovery description). Replacement or status stated in the description: "No effect."
- Deprecated: `GoogleCloudVideointelligenceV1_FaceFrame` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (the schema; its Discovery description). Replacement or status stated in the description: "No effect."
- Deprecated: `GoogleCloudVideointelligenceV1_VideoAnnotationResults.faceAnnotations` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Please use `face_detection_annotations` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `faceDetectionAnnotations` (`face_detection_annotations` in the description).
- Deprecated: `GoogleCloudVideointelligenceV1beta2_FaceAnnotation` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (the schema; its Discovery description). Replacement or status stated in the description: "No effect."
- Deprecated: `GoogleCloudVideointelligenceV1beta2_FaceFrame` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (the schema; its Discovery description). Replacement or status stated in the description: "No effect."
- Deprecated: `GoogleCloudVideointelligenceV1beta2_VideoAnnotationResults.faceAnnotations` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Please use `face_detection_annotations` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `faceDetectionAnnotations` (`face_detection_annotations` in the description).
- Deprecated: `GoogleCloudVideointelligenceV1p1beta1_FaceAnnotation` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (the schema; its Discovery description). Replacement or status stated in the description: "No effect."
- Deprecated: `GoogleCloudVideointelligenceV1p1beta1_FaceFrame` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (the schema; its Discovery description). Replacement or status stated in the description: "No effect."
- Deprecated: `GoogleCloudVideointelligenceV1p1beta1_VideoAnnotationResults.faceAnnotations` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Please use `face_detection_annotations` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `faceDetectionAnnotations` (`face_detection_annotations` in the description).
- Deprecated: `GoogleCloudVideointelligenceV1p2beta1_FaceAnnotation` (v1, v1p3beta1, v1p2beta1, v1p1beta1, v1beta2) (the schema; its Discovery description). Replacement or status stated in the description: "No effect."
- Source: https://videointelligence.googleapis.com/$discovery/rest?version=v1, https://videointelligence.googleapis.com/$discovery/rest?version=v1p3beta1, https://videointelligence.googleapis.com/$discovery/rest?version=v1p2beta1, https://videointelligence.googleapis.com/$discovery/rest?version=v1p1beta1, https://videointelligence.googleapis.com/$discovery/rest?version=v1beta2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
